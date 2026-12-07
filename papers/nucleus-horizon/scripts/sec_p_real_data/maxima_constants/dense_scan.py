"""Dense scan in kappa of the equal-weight delay v and of its eta-derivative d (many-port determinant delay, loss dominated)
on circular ensembles (exact sine-kernel local statistics for beta=2; periodic, no unfolding). beta=0: uncorrelated levels.
usage: dense_scan.py BETA NREAL SEED OUT.json
"""
import sys, json, numpy as np
beta, NR, seed, outp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
N = 400; rng = np.random.default_rng(seed); PTS = 48
KAP = [0.25*i for i in range(1, 17)] + [4.5, 5, 6, 7, 8, 10, 12]
DEC = [1, 2, 4, 8, 16]
def haar(n):
    A = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)); Q, R = np.linalg.qr(A); d = np.diagonal(R); return Q*(d/np.abs(d))
def levels():
    if beta == 0: return np.sort(rng.uniform(0, N, N))
    U = haar(N)
    if beta == 1: U = U.T @ U
    return N*np.sort(np.angle(np.linalg.eigvals(U)) % (2*np.pi))/(2*np.pi)
def nmax(y): return int(((y > np.roll(y, 1)) & (y >= np.roll(y, -1))).sum())
R = {k: {'v': [], 'd': [], 'mom': [], 'acf': 0, 'acfd': 0} for k in KAP}
a = np.pi/N
for r in range(NR):
    x = levels()
    for kap in KAP:
        eta = kap/2; n = int(round(N*PTS/kap/16))*16; xs = np.arange(n)*(N/n)
        ch, sh = np.cosh(2*a*eta), np.sinh(2*a*eta)
        v = np.zeros(n); d = np.zeros(n)
        for i in range(0, n, 4000):
            c = np.cos(2*a*(xs[i:i+4000, None] - x[None, :])); den = ch - c
            v[i:i+4000] = (a*sh/den).sum(1); d[i:i+4000] = (2*a*a*(1 - ch*c)/den**2).sum(1)
        R[kap]['v'].append([nmax(v[::k])/N for k in DEC]); R[kap]['d'].append([nmax(d[::k])/N for k in DEC])
        y = v/np.pi; m = y.mean(); c = y - m; R[kap]['mom'].append([m, (c**2).mean(), (c**3).mean(), (c**4).mean()])
        for key, arr in (('acf', v), ('acfd', d)):
            c = arr - arr.mean(); f = np.fft.rfft(c); R[kap][key] = R[kap][key] + np.fft.irfft(f*f.conj(), n)[:8*PTS+1]/n
    if (r+1) % 20 == 0: print(beta, r+1, flush=True)
out = {'beta': beta, 'N': N, 'NR': NR, 'PTS': PTS, 'DEC': DEC, 'kappa': {}}
for kap in KAP:
    V = np.array(R[kap]['v']); D = np.array(R[kap]['d']); mom = np.array(R[kap]['mom']).mean(0)
    out['kappa'][str(kap)] = {'v_max_x_kappa': (V.mean(0)*kap).tolist(), 'v_sem': (V.std(0, ddof=1)/np.sqrt(NR)*kap).tolist(),
        'd_max_x_kappa': (D.mean(0)*kap).tolist(), 'd_sem': (D.std(0, ddof=1)/np.sqrt(NR)*kap).tolist(),
        'mom': mom.tolist(), 'skew': float(mom[2]/mom[1]**1.5), 'exkurt': float(mom[3]/mom[1]**2 - 3),
        'acf_v': (R[kap]['acf']/NR).tolist(), 'acf_d': (R[kap]['acfd']/NR).tolist()}
    print('%5.2f v=%.4f+-%.4f d=%.4f+-%.4f skew=%.3f exkurt=%.3f  dec v: %s' % (kap, V.mean(0)[0]*kap, out['kappa'][str(kap)]['v_sem'][0], D.mean(0)[0]*kap, out['kappa'][str(kap)]['d_sem'][0], out['kappa'][str(kap)]['skew'], out['kappa'][str(kap)]['exkurt'], np.round(V.mean(0)*kap, 4)))
json.dump(out, open(outp, 'w'))
