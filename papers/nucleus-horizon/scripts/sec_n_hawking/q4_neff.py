# Q4: effective number of rungs N_eff(a,T) by participation ratio.
# rung n = p^m, length log n. Weight in the time-delay variance: w_n = Lambda(n)^2 n^{-1-2a}
#   (mean-square of tau fluctuation = 2 sum w_n = 4V(a); mean value theorem => rungs add in mean square).
# N_var = (sum w)^2 / sum w^2 ;  N_ent = exp(-sum p log p), p = w/sum w
# N_amp = (sum c)^2 / sum c^2 with c_n = Lambda(n) n^{-1/2-a} (amplitudes)
# finite height T: rungs with n <= X = T/(2 pi) (rung length below the Heisenberg time log(T/2pi)).
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_n_hawking'); _os.makedirs(_DATA, exist_ok=True)
import numpy as np, json, math, sys
from mpmath import mp, mpf, zeta, diff, log
def factorint(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = 1
    return f

def seg_primes(lo, hi, base):
    m = np.ones(hi-lo, dtype=bool)
    for p in base:
        if p*p >= hi: break
        st = max(p*p, ((lo+p-1)//p)*p); m[st-lo::p] = False
    return np.nonzero(m)[0]+lo
def base_primes(n):
    s = np.ones(n+1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
A = [0.0, 0.05, 0.1, 0.25, 0.5, 1.0]
TS = [1e2, 1e3, 1e4, 1e6, 1e8, 1e10]
XS = [T/(2*math.pi) for T in TS]
Xmax = int(XS[-1])+1
base = base_primes(int(Xmax**0.5)+2)
acc = {a: dict(w=0.0, w2=0.0, c=0.0, wl=0.0) for a in A}
res = {}; count = 0; ix = 0
def add(n_arr, lam_arr):
    for a in A:
        w = lam_arr**2*n_arr**(-1-2*a); d = acc[a]
        d['w'] += w.sum(); d['w2'] += (w*w).sum(); d['c'] += (lam_arr*n_arr**(-0.5-a)).sum(); d['wl'] += (w*np.log(w)).sum()
def snap(T):
    r = {}
    for a in A:
        d = acc[a]; W = d['w']
        r[str(a)] = dict(N_var=W*W/d['w2'], N_ent=math.exp(math.log(W)-d['wl']/W), N_amp=d['c']**2/W, sumw=W)
    res['%g' % T] = dict(X=T/(2*math.pi), rungs=count, pr=r)
# breakpoints: process ranges between successive X
edges = [2]+[int(x)+1 for x in XS]
for k in range(len(XS)):
    lo, hi = edges[k], edges[k+1]
    SEG = 1 << 24
    for a0 in range(lo, hi, SEG):
        b0 = min(a0+SEG, hi)
        pr = seg_primes(a0, b0, base).astype(np.float64)
        if len(pr): add(pr, np.log(pr)); count += len(pr)
        # prime powers p^m, m>=2, in [a0,b0)
        pw_n = []; pw_l = []
        for p in base:
            if p*p >= b0: break
            q = p*p
            while q < b0:
                if q >= a0: pw_n.append(q); pw_l.append(math.log(p))
                q *= p
        if pw_n: add(np.array(pw_n, dtype=np.float64), np.array(pw_l)); count += len(pw_n)
    snap(TS[k]); print(TS[k], res['%g' % TS[k]], flush=True)
# T = infinity, a > 0: exact Dirichlet-series values
mp.dps = 30
def cK(K, e):
    r = 1
    for p in factorint(K): r *= (1-p**e)
    return r
def g2(s): return diff(lambda x: log(zeta(x)), s, 2)
def g4(s): return diff(lambda x: log(zeta(x)), s, 4)
def S2(s): return sum(cK(K, 1)*g2(K*s) for K in range(1, 120))   # sum Lambda^2 n^-s
def S4(s): return sum(cK(K, 3)*g4(K*s) for K in range(1, 120))   # sum Lambda^4 n^-s
inf = {}
for a in [0.01, 0.05, 0.1, 0.25, 0.5, 1.0]:
    s2 = S2(mpf(1)+2*mpf(a)); s4 = S4(mpf(2)+4*mpf(a))
    inf[str(a)] = dict(sumw=float(s2), V=float(s2/2), sumw2=float(s4), N_var=float(s2*s2/s4), a4N=float(16*mpf(a)**4*s2*s2/s4))
    print('T=inf a=', a, inf[str(a)], flush=True)
C4 = S4(mpf(2)); print('C4 = sum Lambda^4/n^2 =', C4, ' => N_var ~ 1/(16 C4 a^4) as a->0, N_var(0,X) ~ log^4 X/(4 C4)')
res['inf'] = inf; res['C4'] = float(C4)
# black-hole count for comparison
res['S_BH_solar_kB'] = 1.0489e77
json.dump(res, open(_os.path.join(_DATA, 'q4_neff.json'), 'w'), indent=1)
