"""test-3 measurement: tau_a(t) = sum_g 2a/((t-g)^2+a^2) from Odlyzko zeros6, window = zeros 1,000,001..2,000,000.
usage: t3_measure.py zeros6.gz a stepdiv out.json     (grid step = min(a,1)/stepdiv; prereg: stepdiv = 8)
Zeros within W = 400a+50 of each grid chunk are summed exactly; the rest (table remainder, zeros above the table,
negative zeros) are replaced by the smooth density (1/2pi) log(g/2pi), which gives
fluct(t) = sum_{glo<g<ghi} 2a/((t-g)^2+a^2) - (L/pi)[atan((ghi-t)/a)+atan((t-glo)/a)] - (a/(2 pi t)) ln(((ghi-t)^2+a^2)/((t-glo)^2+a^2)),
L = log(t/2pi)."""
import sys, json, gzip, time, numpy as np
zf, a, sd, outf = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
t_start = time.time()
g = np.loadtxt(gzip.open(zf, 'rt')); assert len(g) == 2001052 and np.all(np.diff(g) > 0)
g1, g2 = g[1000000], g[1999999]            # zeros number 1,000,001 and 2,000,000 (1-based)
A, B = g1 + 60.0, g2 - 60.0
W = 400*a + 50; step = min(a, 1.0)/sd; NB = 20
assert B + W + 40 < g[-1], 'table too short for the exact window'
npts_chunk = max(64, int(450000/(2*W*1.95)))
edges = np.linspace(A, B, NB+1); a2 = a*a
blocks = []
for b in range(NB):
    n = int(np.floor((edges[b+1]-edges[b])/step))
    tb = edges[b] + step*(np.arange(n) + 0.5)
    s1 = s2 = s3 = s4 = 0.0; nmax = 0; nmin = 0; prev = None; se = 0.0
    for i in range(0, n, npts_chunk):
        t = tb[i:i+npts_chunk]; glo, ghi = t[0]-W, t[-1]+W
        z = g[np.searchsorted(g, glo):np.searchsorted(g, ghi)]
        D = t[:, None] - z[None, :]
        Q = D*D; Q += a2; np.reciprocal(Q, out=Q)          # Q = 1/(D^2+a^2)
        tau = 2*a*Q.sum(axis=1)
        Q *= Q; Q *= D; dtau = -4*a*Q.sum(axis=1)
        L = np.log(t/(2*np.pi))
        sm = (L/np.pi)*(np.arctan((ghi-t)/a)+np.arctan((t-glo)/a)) + (a/(2*np.pi*t))*np.log(((ghi-t)**2+a2)/((t-glo)**2+a2))
        f = tau - sm
        s1 += f.sum(); s2 += (f*f).sum(); s3 += (f**3).sum(); s4 += (f**4).sum(); se += np.exp(-2*a*L).sum()
        d = dtau if prev is None else np.concatenate(([prev], dtau))
        nmax += int(np.sum((d[:-1] > 0) & (d[1:] <= 0))); nmin += int(np.sum((d[:-1] < 0) & (d[1:] >= 0))); prev = dtau[-1]
    nz = int(np.searchsorted(g, edges[b+1]) - np.searchsorted(g, edges[b]))
    blocks.append({'t0': float(edges[b]), 't1': float(edges[b+1]), 'n': n, 's1': s1, 's2': s2, 's3': s3, 's4': s4, 'sum_exp_m2aL': se,
                   'maxima': nmax, 'minima': nmin, 'zeros': nz})
    print(a, b, n, s2/n, nmax, round(time.time()-t_start), flush=True)
json.dump({'a': a, 'step': step, 'W': W, 'g_1000001': float(g1), 'g_2000000': float(g2), 'A': float(A), 'B': float(B), 'length': float(B-A),
           'table_last_zero': float(g[-1]), 'seconds': time.time()-t_start, 'blocks': blocks}, open(outf, 'w'), indent=1)
