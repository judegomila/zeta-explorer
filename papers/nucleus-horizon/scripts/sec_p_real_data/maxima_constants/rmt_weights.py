"""Maxima densities of weight-type observables on random-matrix spectra (unfolded, mean spacing 1).
usage: rmt_weights.py ENSEMBLE(CUE|COE|GUE|GOE) NREAL SEED OUT.json [N]
Width convention: Gamma = FWHM of the level Lorentzian = 2*eta; kappa = Gamma/spacing.
Observables (see THEORY.md): v_eq equal-weight delay; P_M position-averaged absorption (M positions);
d_M loss-dominated determinant delay with M weak ports (d_inf: equal weights); sigma: |f|^2 for one channel pair,
sum over 2 and 10 pairs; tau_g: group delay Im f'/f of one pair; Re f; v_eq with width disorder s.
"""
import sys, json, numpy as np
ens, NR, seed, outp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
N = int(sys.argv[5]) if len(sys.argv) > 5 else 400
rng = np.random.default_rng(seed)
beta = 2 if ens in ('CUE', 'GUE') else 1
circ = ens in ('CUE', 'COE')
KAP = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]
MS = [1, 2, 5, 10, 20, 50, 100]
SIG = [0.05, 0.1, 0.2, 0.3]
PTS = 24          # grid points per Gamma
NLAG = 6*PTS + 1  # autocorrelation lags up to 6 Gamma

def haar(n, b):
    A = rng.standard_normal((n, n)) + (1j*rng.standard_normal((n, n)) if b == 2 else 0)
    Q, R = np.linalg.qr(A); d = np.diagonal(R); return Q*(d/np.abs(d))
def spectrum():
    if circ:
        U = haar(N, 2)
        if beta == 1: U = U.T @ U
        th = np.sort(np.angle(np.linalg.eigvals(U)) % (2*np.pi)); x = N*th/(2*np.pi)
    else:
        A = rng.standard_normal((N, N)) + (1j*rng.standard_normal((N, N)) if beta == 2 else 0)
        H = (A + A.conj().T)/2; s2 = N if beta == 2 else N/2
        e = np.linalg.eigvalsh(H); u = np.clip(e/(2*np.sqrt(s2)), -1, 1)
        x = N*(0.5 + (u*np.sqrt(1-u*u) + np.arcsin(u))/np.pi)
    V = haar(N, beta)   # eigenvector matrix: Haar, independent of the eigenvalues (exact for these ensembles)
    return x, V
def kern(xs, x, eta):
    z = xs[:, None] - x[None, :] + 1j*np.asarray(eta)
    if circ:
        a = np.pi/N; s = np.sin(a*z); B = a*np.cos(a*z)/s; D = -(a/s)**2
    else:
        B = 1.0/z; D = -B*B
    return B, D        # B = sum-kernel 1/(x-x_n+i eta); D = dB/dx
def nmax(y):
    if circ: yl, yr = np.roll(y, 1, 0), np.roll(y, -1, 0); return ((y > yl) & (y >= yr)).sum(0)
    return ((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum(0)
def acf(y):
    y = y - y.mean()
    if circ:
        f = np.fft.rfft(y); c = np.fft.irfft(f*f.conj(), len(y))[:NLAG]/len(y)
    else:
        c = np.array([np.mean(y[:len(y)-k]*y[k:]) for k in range(NLAG)])
    return c
names = ['v_eq'] + ['P_%d' % m for m in MS] + ['d_inf'] + ['d_%d' % m for m in MS] + \
        ['sigma_1pair', 'sigma_2pairs', 'sigma_10pairs', 'tau_group', 'Re_f', 'Im_f'] + ['v_sig%.2f' % s for s in SIG]
res = {k: {'counts': [], 'len': None, 'acf': {}, 'mom': []} for k in KAP}
for r in range(NR):
    x, V = spectrum()
    P = (np.abs(V[:100, :])**2)*N                      # (100, N) port weights
    W = np.stack([np.ones(N)] + [P[:m].mean(0) for m in MS], 1)        # (N, 8)
    A = np.stack([N*V[2*k, :]*np.conj(V[2*k+1, :]) for k in range(10)], 1)   # (N, 10) amplitudes
    gam = {s: rng.gamma(1/s**2, s**2, N) for s in SIG}
    for kap in KAP:
        eta = kap/2; step = kap/PTS
        if circ: n = int(round(N/step)); xs = np.arange(n)*(N/n); L = float(N)
        else: xs = np.arange(0.3*N, 0.7*N, step); L = float(xs[-2]-xs[0])   # interior points counted
        cols = []; v = None; store = {}
        vd = {s: np.zeros(len(xs)) for s in SIG}
        for i in range(0, len(xs), 4000):
            B, D = kern(xs[i:i+4000], x, eta)
            Pm = -(B.imag @ W)                      # v_eq, P_M
            dm = -(D.real @ W)                      # d_inf, d_M
            f = B @ A; fp = D @ A
            I = np.abs(f)**2
            blk = np.concatenate([Pm, dm, I[:, :1], I[:, :2].sum(1, keepdims=True), I.sum(1, keepdims=True),
                                  (fp[:, :1]/f[:, :1]).imag, f[:, :1].real, f[:, :1].imag], 1)
            cols.append(blk)
            for s in SIG:
                Bs, _ = kern(xs[i:i+4000], x, eta*gam[s]); vd[s][i:i+4000] = -Bs.imag.sum(1)
        Y = np.concatenate(cols, 0); Y = np.concatenate([Y] + [vd[s][:, None] for s in SIG], 1)
        res[kap]['counts'].append(nmax(Y).tolist()); res[kap]['len'] = L
        for nm in ('v_eq', 'd_inf', 'd_2', 'sigma_1pair', 'P_1'):
            c = acf(Y[:, names.index(nm)]); res[kap]['acf'][nm] = res[kap]['acf'].get(nm, 0) + c
        y = Y[:, 0]/np.pi; m = y.mean(); c = y - m
        res[kap]['mom'].append([m, (c**2).mean(), (c**3).mean(), (c**4).mean()])
    if (r+1) % 20 == 0: print(ens, r+1, flush=True)
out = {'ensemble': ens, 'N': N, 'NR': NR, 'names': names, 'KAP': KAP, 'PTS': PTS, 'kappa': {}}
for kap in KAP:
    C = np.array(res[kap]['counts'], float); L = res[kap]['len']
    dens = C.mean(0)/L; sem = C.std(0, ddof=1)/np.sqrt(NR)/L
    mom = np.array(res[kap]['mom']).mean(0)
    out['kappa'][str(kap)] = {'max_per_level_times_kappa': dict(zip(names, (dens*kap).tolist())),
        'sem': dict(zip(names, (sem*kap).tolist())), 'n_maxima_total': dict(zip(names, C.sum(0).tolist())),
        'acf': {k: (v/NR).tolist() for k, v in res[kap]['acf'].items()},
        'v_moments_mean_var_m3_m4': mom.tolist()}
json.dump(out, open(outp, 'w'))
for kap in KAP:
    d = out['kappa'][str(kap)]
    print(kap, ' '.join('%s=%.4f(%.0f)' % (n, d['max_per_level_times_kappa'][n], 1e4*d['sem'][n]) for n in names))
