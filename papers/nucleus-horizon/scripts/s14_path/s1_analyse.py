#!/usr/bin/env python
"""Test S1 (degree as mass): maxima of the time delay per zero for Dirichlet L-functions and products of distinct primitive
L-functions at t0 = 1000, against 1 (kappa <= 0.3) and c/kappa (kappa > 2.5), with
kappa = (a/pi) sum_j log(q_j t/2pi)  (= (a/pi)(log N + d log(t/2pi)), N = prod q_j, d = number of factors),
c = (a/pi) sqrt(M4/M2), M_k = sum over prime powers n of Lambda(n)^2 |b(n)|^2 (log n)^k n^(-1-2a), b(n) = sum_j chi_j(n).
Reads ../data/rev1129/s1/lt_q*_l*_a*.npz, writes ../data/rev1129/s1.json."""
import os, json, math, glob
import numpy as np
import mpmath as mp
from flint import dirichlet_char
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path', 'rev1129')
FAM = {  # name: list of (q, label)
 'zeta': [(1, 0)], 'L(5,2)': [(5, 2)], 'L(5,4) real': [(5, 4)], 'L(13,3)': [(13, 3)], 'L(13,12) real': [(13, 12)], 'L(101,2)': [(101, 2)], 'L(1009,11)': [(1009, 11)],
 'Dedekind Q(sqrt5)': [(1, 0), (5, 4)], 'Dedekind Q(sqrt13)': [(1, 0), (13, 12)], 'L(5,2) L(13,3)': [(5, 2), (13, 3)],
 'Dedekind cubic field, conductor 13': [(1, 0), (13, 3), (13, 9)], 'Dedekind Q(zeta_5)': [(1, 0), (5, 2), (5, 3), (5, 4)],
 'product of six': [(1, 0), (5, 2), (5, 3), (5, 4), (13, 3), (13, 9)]}
X = 2_000_000
sv = np.ones(X + 1, dtype=bool); sv[:2] = False
for p in range(2, int(X**0.5) + 1):
    if sv[p]: sv[p * p::p] = False
PR = np.nonzero(sv)[0]
def chi_table(q, lab):
    if q == 1: return None
    ch = dirichlet_char(q, lab); tab = np.zeros(q, dtype=complex)
    for n in range(1, q):
        if math.gcd(n, q) == 1:
            v = ch(n); tab[n] = complex(float(v.real), float(v.imag))
    return tab
TABS = {}
def moments(fam, a):
    s = 1 + 2 * a; M = {0: 0.0, 2: 0.0, 4: 0.0}; r = 1
    while 2.0**r <= X:
        q_ = PR[PR <= X**(1.0 / r)]; n = q_.astype(np.int64)**r; b = np.zeros(len(q_), dtype=complex)
        for (q, lab) in fam:
            if q == 1: b += 1
            else:
                if (q, lab) not in TABS: TABS[(q, lab)] = chi_table(q, lab)
                b += TABS[(q, lab)][n % q]
        lp = np.log(q_.astype(float)); w = lp**2 * np.abs(b)**2 * q_.astype(float)**(-s * r)
        for k in M: M[k] += float(np.sum(w * (r * lp)**k))
        r += 1
    lx = math.log(X); u = 2 * a; d = len(fam)
    for k in M: M[k] += d * float(mp.gammainc(k + 2, u * lx)) / u**(k + 2)
    return M
rows = []
for name, fam in FAM.items():
    for a in (0.05, 0.1, 0.25, 0.5, 1.0):
        fs = [os.path.join(D, 's1', 'lt_q%d_l%d_a%s.npz' % (q, lab, ('%g' % a))) for (q, lab) in fam]
        if not all(os.path.exists(f) for f in fs): continue
        ds = [np.load(f) for f in fs]; n = min(len(d['t']) for d in ds); t = ds[0]['t'][:n]
        tau = sum(d['tau'][:n] for d in ds); W = t[-1] - t[0]; tm = 0.5 * (t[0] + t[-1])
        L = sum(math.log(q * tm / (2 * math.pi)) for (q, lab) in fam); kap = a * L / math.pi; nz = W * L / (2 * math.pi)
        smo = sum(d['smooth'][:n] for d in ds); fl = tau - smo   # variance of the fluctuating part (the smooth part drifts over the window)
        mean = float(np.trapezoid(tau, t) / W); var = float(np.trapezoid((fl - np.trapezoid(fl, t) / W)**2, t) / W)
        mx = int(np.count_nonzero((tau[1:-1] > tau[:-2]) & (tau[1:-1] >= tau[2:])))
        M = moments(fam, a); c = a / math.pi * math.sqrt(M[4] / M[2])
        pred = 1.0 if kap <= 0.3 else (c / kap if kap > 2.5 else None)
        rows.append(dict(family=name, d=len(fam), N=int(np.prod([q for q, _ in fam])), a=a, W=float(W), kappa=kap, zeros=nz, maxima=mx, maxima_per_zero=mx / nz,
                         c=c, c_over_kappa=c / kap, prediction=pred, deviation=(mx / nz / pred - 1 if pred else None), mean=mean, mean_over_L=mean / L,
                         var=var, var_limit=2 * M[0], min_over_mean=float(tau.min()) / mean))
rows.sort(key=lambda r: (r['d'], r['N'], r['a']))
summ = {}
for key, sel in (('degree1_isolated', lambda r: r['d'] == 1 and r['kappa'] <= 0.34), ('degree1_overlap', lambda r: r['d'] == 1 and r['kappa'] > 2.5),
                 ('products_isolated', lambda r: r['d'] > 1 and r['kappa'] <= 0.34), ('products_overlap', lambda r: r['d'] > 1 and r['kappa'] > 2.5)):
    v = [r for r in rows if sel(r)]
    x = np.array([r['maxima_per_zero'] / (1.0 if r['kappa'] <= 0.34 else r['c_over_kappa']) - 1 for r in v])
    summ[key] = dict(windows=len(v), kappa_min=min(r['kappa'] for r in v), kappa_max=max(r['kappa'] for r in v), dev_min=float(x.min()), dev_max=float(x.max()), dev_mean=float(x.mean()),
                     maxima_min=min(r['maxima'] for r in v), maxima_max=max(r['maxima'] for r in v))
json.dump(dict(rows=rows, summary=summ), open(os.path.join(D, 's1.json'), 'w'), indent=1)
print(json.dumps(summ, indent=1))
print('%-36s %2s %8s %5s %5s %7s %6s %5s %7s %7s %7s %7s %7s' % ('family', 'd', 'N', 'a', 'W', 'kappa', 'zeros', 'max', 'max/zero', 'c/kappa', 'dev', 'var', '2M0'))
for r in rows:
    print('%-36s %2d %8d %5.2f %5.0f %7.3f %6.1f %5d %7.3f %7.3f %7s %7.3f %7.3f' % (r['family'], r['d'], r['N'], r['a'], r['W'], r['kappa'], r['zeros'], r['maxima'], r['maxima_per_zero'], r['c_over_kappa'],
          ('%+.3f' % r['deviation']) if r['deviation'] is not None else '   --', r['var'], r['var_limit']))
