#!/usr/bin/env python
"""Independent check of timedelay.py: tau_a(t) by mpmath central difference of arg xi, at a few points."""
import numpy as np, os, json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, im, log, diff, digamma, re
mp.dps = 30
def xi(s): return s * (s - 1) / 2 * pi ** (-s / 2) * gamma(s / 2) * zeta(s)
def tau(a, t):
    f = lambda x: im(log(xi(mpc(mpf(1) / 2 + a, x))))
    return 2 * diff(f, t, h=mpf(10) ** -8)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's13_heavy')
res = []
for tag in ['1e2', '1e4', '1e6']:
    z = np.load(os.path.join(D, f'td_{tag}.npz'))
    for i, a in enumerate(z['a']):
        for k in (0, 1234, len(z['t']) - 1):
            t = float(z['t'][k]); v = float(z['smooth'][i, k] + z['fin'][i, k]); w = float(tau(mpf(float(a)), mpf(t)))
            res.append(dict(t=t, a=float(a), flint=v, mpmath=w, diff=abs(v - w)))
print('max |difference| over', len(res), 'points:', max(r['diff'] for r in res))
json.dump(res, open(os.path.join(D, 'crosscheck.json'), 'w'), indent=1)
