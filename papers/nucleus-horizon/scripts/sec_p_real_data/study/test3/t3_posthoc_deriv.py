"""POST HOC diagnostic: measured <tau'^2>, <tau''^2> on the test window -> Gaussian Rice rate from measured moments.
usage: zeros6.gz a out.json"""
import sys, json, gzip, numpy as np
g = np.loadtxt(gzip.open(sys.argv[1], 'rt')); a = float(sys.argv[2]); a2 = a*a
A, B = g[1000000]+60, g[1999999]-60; W = 400*a+50; step = min(a, 1)/8; NB = 20; edges = np.linspace(A, B, NB+1)
npc = max(64, int(450000/(2*W*1.95))); bl = []
for b in range(NB):
    n = int(np.floor((edges[b+1]-edges[b])/step)); tb = edges[b]+step*(np.arange(n)+0.5); s2 = s4 = 0.0
    for i in range(0, n, npc):
        t = tb[i:i+npc]; z = g[np.searchsorted(g, t[0]-W):np.searchsorted(g, t[-1]+W)]
        D = t[:, None]-z[None, :]; D2 = D*D; Q = 1.0/(D2+a2); Q2 = Q*Q
        d1 = -4*a*(D*Q2).sum(axis=1); d2 = 4*a*((3*D2-a2)*Q2*Q).sum(axis=1)
        s2 += (d1*d1).sum(); s4 += (d2*d2).sum()
    bl.append((n, s2, s4)); print(a, b, s2/n, s4/n, flush=True)
bl = np.array(bl); m2 = bl[:, 1]/bl[:, 0]; m4 = bl[:, 2]/bl[:, 0]; r = np.sqrt(m4/m2)/(2*np.pi)
M2 = bl[:, 1].sum()/bl[:, 0].sum(); M4 = bl[:, 2].sum()/bl[:, 0].sum()
json.dump({'a': a, 'length': float(B-A), 'var_dtau': M2, 'var_dtau_err': m2.std(ddof=1)/NB**.5, 'var_ddtau': M4, 'var_ddtau_err': m4.std(ddof=1)/NB**.5,
           'rice_rate_measured_moments': float(np.sqrt(M4/M2)/(2*np.pi)), 'rice_rate_err': r.std(ddof=1)/NB**.5}, open(sys.argv[3], 'w'), indent=1)
