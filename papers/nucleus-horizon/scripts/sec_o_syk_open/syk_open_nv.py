"""Number variance and spacing ratio from the stored spectra (file of syk_open_gen.py or rmt_open_gen.py).
Unfolding: per realisation, polynomial fit of degree p (3 and 8) to the staircase on the central 60 % of the levels.
Usage: syk_open_nv.py store.npz out.json"""
import sys, json, math
import numpy as np
d = np.load(sys.argv[1]); E = d['E']; N = int(d['N'])
label = str(d['label']) if 'label' in d else {0: 'GOE', 2: 'GUE', 6: 'GUE', 4: 'GSE'}[N % 8]
if label == 'GSE': E = 0.5*(E[:, 0::2] + E[:, 1::2])
nreal, n = E.shape; i0, i1 = int(0.2*n), int(0.8*n); m = i1 - i0
Ls = [L for L in [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000] if L <= m//4]
rng = np.random.default_rng(7); out = dict(N=N, label=label, n=n, nreal=nreal, band=m, L=Ls)
r_all = []
for p in (3, 8):
    acc = {L: [] for L in Ls}
    for r in range(nreal):
        e = E[r, i0:i1]; x0 = e.mean(); sc = e[-1] - e[0]
        c = np.polynomial.chebyshev.chebfit((e - x0)/sc*2, np.arange(m), p); x = np.polynomial.chebyshev.chebval((e - x0)/sc*2, c)
        if p == 3:
            s = np.diff(e); rr = np.minimum(s[1:], s[:-1])/np.maximum(s[1:], s[:-1]); r_all.append(rr.mean())
        for L in Ls:
            st = rng.uniform(x[0], x[-1] - L, 400); cnt = np.searchsorted(x, st + L) - np.searchsorted(x, st)
            acc[L].append(((cnt - L)**2).mean())             # second moment about L (the fit fixes the mean count)
    out['sigma2_p%d' % p] = [float(np.mean(acc[L])) for L in Ls]; out['sigma2_p%d_se' % p] = [float(np.std(acc[L])/math.sqrt(nreal)) for L in Ls]
out['r_mean'] = float(np.mean(r_all)); out['r_se'] = float(np.std(r_all)/math.sqrt(nreal))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out))
