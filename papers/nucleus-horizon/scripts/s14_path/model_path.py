#!/usr/bin/env python
"""Observables of the two-rail system along the path in the overlap parameter kappa = (a/pi) log(t/2pi).
Reads the time-delay grids ../data/tau_a*_t*.npz (this work) and ../../heavy/data/td_*.npz (a = 0.25, 0.5, 1; Section 13),
writes ../data/model_path.json.
Per window: spacing D = 2pi/L, kappa, mean and variance of tau_a, 4V(a), the sine-kernel comparison variance,
transmission 1 - exp(-2 pi kappa), number of local maxima of tau_a per zero, min and max of tau_a.
"""
import json, math, os, glob
import numpy as np
import mpmath as mp
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path'); HV = os.path.join(H, '..', '..', 'data', 's13_heavy')
mp.mp.dps = 30

def V(a):
    """V(a) = (1/2) sum Lambda(n)^2 n^(-1-2a) = (1/2) sum_K c(K) (log zeta)''(K s), c(K) = prod_{p|K} (1-p)."""
    s = mp.mpf(1) + 2 * mp.mpf(a)
    def g(x):
        z = mp.zeta(x); z1 = mp.zeta(x, derivative=1); z2 = mp.zeta(x, derivative=2)
        return (z2 * z - z1 * z1) / (z * z)
    tot = mp.mpf(0)
    for K in range(1, 400):
        cK = 1; n = K; p = 2
        while p * p <= n:
            if n % p == 0:
                cK *= (1 - p)
                while n % p == 0: n //= p
            p += 1
        if n > 1: cK *= (1 - n)
        term = cK * g(K * s)
        tot += term
        if K > 20 and abs(term) < mp.mpf(10)**-25: break
    return float(tot / 2)

_SIEVE = None
def rice(a, X=20_000_000):
    """Rate of maxima per unit t of a stationary Gaussian process with the spectrum of the prime sum (eq. tau-fluct):
    weights Lambda(n)^2 n^(-1-2a) at frequency log n. rate = sqrt(M4/M2)/(2 pi), M_k = sum Lambda(n)^2 (log n)^k n^(-1-2a).
    Sum over prime powers n <= X plus the tail int_X^inf (log x)^(k+1) x^(-1-2a) dx (prime number theorem)."""
    global _SIEVE
    if _SIEVE is None:
        sv = np.ones(X + 1, dtype=bool); sv[:2] = False
        for p in range(2, int(X**0.5) + 1):
            if sv[p]: sv[p * p::p] = False
        _SIEVE = np.nonzero(sv)[0].astype(float)
    P = _SIEVE; s = 1 + 2 * a; M = {}
    for k in (0, 2, 4):
        tot = 0.0; r = 1
        while 2.0**r <= X:
            q = P[P <= X**(1.0 / r)]; lp = np.log(q)
            tot += float(np.sum(lp**2 * (r * lp)**k * q**(-s * r))); r += 1
        lx = math.log(X); u = 2 * a
        tail = float(mp.gammainc(k + 2, u * lx)) / u**(k + 2)
        M[k] = tot + tail
    return dict(M0=M[0], M2=M[2], M4=M[4], rate=math.sqrt(M[4] / M[2]) / (2 * math.pi), rate_times_a=a * math.sqrt(M[4] / M[2]) / (2 * math.pi))

def stats(t, tau, a, smooth=None):
    W = t[-1] - t[0]; tm = 0.5 * (t[0] + t[-1]); L = math.log(tm / (2 * math.pi))
    kap = a * L / math.pi
    mean = float(np.trapezoid(tau, t) / W); var = float(np.trapezoid((tau - mean)**2, t) / W)
    nz = W * L / (2 * math.pi)
    mx = np.nonzero((tau[1:-1] > tau[:-2]) & (tau[1:-1] >= tau[2:]))[0] + 1
    mn = np.nonzero((tau[1:-1] < tau[:-2]) & (tau[1:-1] <= tau[2:]))[0] + 1
    va = V(a)
    return dict(a=a, t0=float(t[0]), W=float(W), h=float(t[1] - t[0]), L=L, D=2 * math.pi / L, kappa=kap, mean=mean, var=var, sd_over_mean=math.sqrt(var) / mean,
                fourV=4 * va, sine=(1 - math.exp(-2 * a * L)) / (2 * a * a), a2var=a * a * var, a2_fourV=4 * a * a * va, a2_sine=(1 - math.exp(-2 * a * L)) / 2,
                T=1 - math.exp(-2 * math.pi * kap), absS=math.exp(-math.pi * kap), zeros=nz, maxima=int(len(mx)), maxima_per_zero=len(mx) / nz,
                tau_min=float(tau.min()), tau_max=float(tau.max()), min_over_mean=float(tau.min()) / mean, max_times_a_over_2=float(tau.max()) * a / 2,
                mean_max=float(tau[mx].mean()) if len(mx) else None, mean_min=float(tau[mn].mean()) if len(mn) else None,
                contrast=(float(tau[mx].mean() / tau[mn].mean()) if len(mx) and len(mn) else None),
                smooth_mean=(float(np.trapezoid(smooth, t) / W) if smooth is not None else None))

rows = []
for f in sorted(glob.glob(os.path.join(D, 'tau_a*_t*.npz'))):
    d = np.load(f); rows.append(stats(d['t'], d['tau'], float(d['a']), d['smooth']))
for name in ('td_1e2', 'td_1e4', 'td_1e6', 'td_1e8', 'td_1e10', 'td_1e12_A', 'td_1e12_B'):
    d = np.load(os.path.join(HV, name + '.npz'))
    if name == 'td_1e12_B': continue
    t = d['t']; sm = d['smooth']; fin = d['fin']
    if name == 'td_1e12_A':
        d2 = np.load(os.path.join(HV, 'td_1e12_B.npz'))
        t = np.concatenate([t, d2['t'][1:]]); sm = np.concatenate([sm, d2['smooth'][:, 1:]], axis=1); fin = np.concatenate([fin, d2['fin'][:, 1:]], axis=1)
    if name == 'td_1e4' or name == 'td_1e6' or name == 'td_1e8':     # use the first 200 units, as for the new windows? keep full window
        pass
    for i, a in enumerate(d['a']):
        rows.append(stats(t, sm[i] + fin[i], float(a), sm[i]))
rows.sort(key=lambda r: r['kappa'])
# formula rows beyond the computed heights (leading-order formulas; widths equal under RH above the verified height)
form = []
for a in (0.25, 0.5):
    for lt in (22, 50, 100, 1000):
        L = lt * math.log(10) - math.log(2 * math.pi); va = V(a)
        form.append(dict(a=a, log10t=lt, L=L, D=2 * math.pi / L, kappa=a * L / math.pi, T_deficit=math.exp(-2 * a * L), sd_over_mean=2 * math.sqrt(va) / L, fourV=4 * va))
RICE = {str(a): rice(a) for a in (0.01, 0.05, 0.1, 0.25, 0.5, 1.0)}
for r in rows:
    r['rice_per_zero'] = RICE[str(r['a'])]['rate'] * r['D']; r['maxima_per_unit_t_times_a'] = r['maxima'] / r['W'] * r['a']
out = dict(rice=RICE, rows=rows, formula_rows=form, V={str(a): V(a) for a in (0.01, 0.05, 0.1, 0.25, 0.5, 1.0)},
           tstar={str(a): 2 * math.pi * math.exp(math.pi / a) for a in (0.01, 0.05, 0.1, 0.25, 0.5, 1.0)})
json.dump(out, open(os.path.join(D, 'model_path.json'), 'w'), indent=1)
print('V', out['V']); print('rice', {a: (round(v['rate_times_a'], 4), round(2 * v['M0'], 4)) for a, v in RICE.items()})
print('%6s %8s %7s %7s %8s %9s %9s %9s %8s %8s %8s %8s %8s %9s' % ('a', 't0', 'D', 'kappa', 'mean', 'var', '4V', 'sine', 'sd/mean', 'T', 'max/zero', 'min/mean', 'a*max/2', 'rice/zero'))
for r in rows:
    print('%6.2f %8.0e %7.4f %7.4f %8.4f %9.3f %9.3f %9.3f %8.4f %8.5f %8.4f %8.4f %8.4f %9.3f' % (
        r['a'], r['t0'], r['D'], r['kappa'], r['mean'], r['var'], r['fourV'], r['sine'], r['sd_over_mean'], r['T'], r['maxima_per_zero'], r['min_over_mean'], r['max_times_a_over_2'], r['rice_per_zero']))
for r in form: print(r)
