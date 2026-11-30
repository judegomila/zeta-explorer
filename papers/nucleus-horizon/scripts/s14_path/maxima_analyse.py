#!/usr/bin/env python
"""Further windows for the count of maxima of tau_a per zero (t0 = 2e12, 2.9e12).  Reads ../data/rev1129/maxima/tau_a*_t*.npz
(tau_grid2.py), writes ../data/rev1129/maxima.json.  Columns as in model_path.py; c(a) from the same Rice formula (prime powers to 2e7
plus the prime-number-theorem tail)."""
import os, sys, json, math, glob
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
src = open(os.path.join(H, 'model_path.py')).read().split('rows = []')[0]
exec(src)   # V(a), rice(a) of model_path.py
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path', 'rev1129')
rows = []
for f in sorted(glob.glob(os.path.join(D, 'maxima', 'tau_a*_t*.npz'))):
    d = np.load(f); a = float(d['a']); t0 = float(d['t0']); off = d['off']; tau = d['tau']; W = off[-1] - off[0]
    L = math.log((t0 + W / 2) / (2 * math.pi)); kap = a * L / math.pi; nz = W * L / (2 * math.pi)
    mean = float(np.trapezoid(tau, off) / W); var = float(np.trapezoid((tau - mean)**2, off) / W)
    mx = int(np.count_nonzero((tau[1:-1] > tau[:-2]) & (tau[1:-1] >= tau[2:])))
    c = rice(a)['rate_times_a'] * 2 if a >= 0.05 else None   # rate_times_a = a sqrt(M4/M2)/(2 pi); c = (a/pi) sqrt(M4/M2)
    pred = 1.0 if kap <= 0.34 else (c / kap if kap > 2 else None)
    rows.append(dict(a=a, t0=t0, W=float(W), h=float(d['h']), kappa=kap, D=2 * math.pi / L, zeros=nz, maxima=mx, maxima_per_zero=mx / nz, c=c, c_over_kappa=(c / kap if c else None),
                     prediction=pred, deviation=(mx / nz / pred - 1 if pred else None), poisson_sd=1 / math.sqrt(max(mx, 1)), mean=mean, mean_over_L=mean / L, var=var, fourV=4 * V(a),
                     min_over_mean=float(tau.min()) / mean, maxrad=float(d['maxrad']), seconds=float(d['seconds'])))
rows.sort(key=lambda r: (r['t0'], r['kappa']))
json.dump(rows, open(os.path.join(D, 'maxima.json'), 'w'), indent=1)
for r in rows:
    print('a %.2f t0 %.0e W %4.0f kappa %.3f zeros %6.1f maxima %4d per zero %.4f pred %s dev %s mean/L %.4f var %.3f 4V %.3f min/mean %.3f' % (
        r['a'], r['t0'], r['W'], r['kappa'], r['zeros'], r['maxima'], r['maxima_per_zero'], ('%.4f' % r['prediction']) if r['prediction'] else '--',
        ('%+.4f' % r['deviation']) if r['deviation'] is not None else '--', r['mean_over_L'], r['var'], r['fourV'], r['min_over_mean']))
