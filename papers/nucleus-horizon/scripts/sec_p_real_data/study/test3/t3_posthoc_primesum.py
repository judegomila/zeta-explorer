"""POST HOC pipeline check (identity, a > 1/2... run at a=1): maxima of the prime sum on the test window itself.
tau'(t)/2 = sum Lambda(n) log(n) n^(-1/2-a) sin(t log n), n <= NT.  usage: a A B NT dt out.json"""
import sys, json, numpy as np
a, A, B, NT, dt = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
s = np.ones(NT+1, bool); s[:2] = False
for i in range(2, int(NT**.5)+1):
    if s[i]: s[i*i::i] = False
ln = []; w = []
for p in np.nonzero(s)[0]:
    q = int(p)
    while q <= NT: ln.append(np.log(q)); w.append(np.log(p)*np.log(q)*q**(-0.5-a)); q *= int(p)
ln = np.array(ln); w = np.array(w); n = int((B-A)/dt); cnt = 0; prev = None; s2 = 0.0
for i in range(0, n, 20000):
    t = A + dt*(np.arange(i, min(i+20000, n))+0.5); d = np.sin(np.outer(t, ln)) @ w; s2 += (d*d).sum()
    dd = d if prev is None else np.concatenate(([prev], d)); cnt += int(np.sum((dd[:-1] > 0) & (dd[1:] <= 0))); prev = d[-1]
json.dump({'a': a, 'A': A, 'B': B, 'NT': NT, 'terms': len(w), 'dt': dt, 'maxima': cnt, 'var_dtau': 4*s2/n}, open(sys.argv[6], 'w'), indent=1); print(cnt, 4*s2/n)
