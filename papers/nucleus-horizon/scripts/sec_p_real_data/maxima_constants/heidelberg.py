"""Determinant time delay from the poles of the effective Hamiltonian (Heidelberg model), unfolded locally.
H_eff = H - i g sum_{c<=M} |c><c|, H GUE/GOE with semicircle radius 2; T = 4g/(1+g)^2 at the band centre.
S-matrix poles z_n = E_n - i G_n/2. With uniform absorption (energy E + i gamma/2), zeros move to E_n + i(G_n - gamma)/2:
  Re tau(E) = sum_n [ L(E-E_n; (gamma+G_n)/2) - L(E-E_n; (gamma-G_n)/2) ],  L(x;h) = h/(x^2+h^2).
usage: heidelberg.py BETA NREAL SEED OUT.json
"""
import sys, json, numpy as np
beta, NR, seed, outp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
N = 400; rng = np.random.default_rng(seed)
def gT(T): return (2 - T - 2*np.sqrt(1-T))/T      # g <= 1 with 4g/(1+g)^2 = T
# cases: (label, M, T, list of absorption kappa_abs)
cases = []
for T in (1.0, 0.5, 0.1): cases.append(('M1_T%.1f' % T, 1, T, [0, 0.5, 1, 2, 3, 5, 8]))
for T in (1.0, 0.5, 0.1): cases.append(('M2_T%.1f' % T, 2, T, [0, 0.5, 1, 2, 3, 5, 8]))
for M, kap in ((13, 2), (20, 2), (50, 2), (100, 2), (20, 3), (50, 3), (100, 3), (50, 5), (100, 5)):
    cases.append(('lossless_M%d_k%d' % (M, kap), M, 2*np.pi*kap/M, [0]))
for M in (5, 10, 20, 50, 100):      # weak ports, total port width 0.3 spacings, absorption on top
    cases.append(('weak_M%d' % M, M, 2*np.pi*0.3/M, [1, 2, 3, 5]))
def nmax(y): return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum())
acc = {}
for r in range(NR):
    A = rng.standard_normal((N, N)) + (1j*rng.standard_normal((N, N)) if beta == 2 else 0)
    H = (A + A.conj().T)/2/np.sqrt(N if beta == 2 else N/2)*1.0
    H = H*(1.0 if beta == 2 else 1.0)
    # variance of off-diagonal |H_ij|^2 = 1/N -> semicircle radius 2
    if beta == 1: H = H/np.sqrt(2)*np.sqrt(2)
    for lab, M, T, kabs in cases:
        g = gT(min(T, 1.0)); He = H.astype(complex).copy(); idx = np.arange(M); He[idx, idx] -= 1j*g
        z = np.linalg.eigvals(He); E = z.real; G = -2*z.imag
        u = np.clip(E/2, -1, 1); x = N*(0.5 + (u*np.sqrt(1-u*u) + np.arcsin(u))/np.pi)
        rho = N*np.sqrt(np.maximum(4-E*E, 1e-12))/(2*np.pi); Gx = G*rho          # widths in units of local spacing
        lo, hi = 0.4*N, 0.6*N
        cen = (x > lo) & (x < hi); Gmean = Gx[cen].mean()
        for ka in kabs:
            ktot = ka + Gmean; step = max(min(ktot, 8.0), 0.2)/24; xs = np.arange(lo, hi, step)
            y = np.zeros(len(xs))
            for i in range(0, len(xs), 4000):
                X = xs[i:i+4000, None] - x[None, :]; h1 = (ka+Gx)/2; h2 = (ka-Gx)/2
                y[i:i+4000] = (h1/(X*X+h1*h1) - h2/(X*X+h2*h2)).sum(1)
            a = acc.setdefault((lab, ka), {'cnt': [], 'len': [], 'Gmean': [], 'Gvar': [], 'neg': [], 'mean': []})
            a['cnt'].append(nmax(y)); a['len'].append(xs[-2]-xs[0]); a['Gmean'].append(Gmean); a['Gvar'].append(Gx[cen].var())
            a['neg'].append((y < 0).mean()); a['mean'].append(y.mean())
    if (r+1) % 20 == 0: print(beta, r+1, flush=True)
out = {'beta': beta, 'N': N, 'NR': NR, 'cases': {}}
for (lab, ka), a in acc.items():
    c = np.array(a['cnt'], float); L = np.mean(a['len']); Gm = float(np.mean(a['Gmean']))
    M, T = [(m, t) for l, m, t, _ in cases if l == lab][0]
    d = {'M': M, 'T': float(T), 'kappa_abs': ka, 'mean_pole_width_over_spacing': Gm, 'weisskopf_MT_over_2pi': float(M*T/(2*np.pi)),
         'width_rel_sd': float(np.sqrt(np.mean(a['Gvar']))/Gm), 'max_per_level': float(c.mean()/L), 'sem': float(c.std(ddof=1)/np.sqrt(NR)/L),
         'max_x_kappa_tot(abs+meanpole)': float(c.mean()/L*(ka+Gm)), 'max_x_kappa_abs': float(c.mean()/L*ka),
         'frac_negative': float(np.mean(a['neg'])), 'mean_delay_over_2pi': float(np.mean(a['mean'])/(2*np.pi))}
    out['cases']['%s|kabs=%g' % (lab, ka)] = d
    print('%-22s kabs=%-4g Gpole=%.3f (MT/2pi=%.3f, relsd %.2f)  max/level=%.4f+-%.4f  x(kabs+Gpole)=%.4f  x kabs=%.4f  neg=%.3f' % (lab, ka, Gm, d['weisskopf_MT_over_2pi'], d['width_rel_sd'], d['max_per_level'], d['sem'], d['max_x_kappa_tot(abs+meanpole)'], d['max_x_kappa_abs'], d['frac_negative']))
json.dump(out, open(outp, 'w'), indent=1)
