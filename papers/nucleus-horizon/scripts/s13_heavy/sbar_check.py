#!/usr/bin/env python
"""Two checks of the averaged S-matrix. (1) Scatter of Hann-window averages of S_a over sub-windows of length 200.
(2) Direct evaluation of S_a(t + iI) = xi(1/2 - a + I - it)/xi(1/2 + a + I - it) at I = 3 against (t/2pi)^(-a)."""
import numpy as np, os, json, math
from scipy.interpolate import CubicSpline
from flint import acb, arb, ctx
ctx.prec = 120
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's13_heavy')
out = dict(subwindows=[], direct=[])
for tag in ['1e6', '1e8']:
    z = np.load(os.path.join(D, f'td_{tag}.npz')); t = z['t']; h = t[1] - t[0]
    for i, a in enumerate(z['a']):
        tau = z['smooth'][i] + z['fin'][i]
        phi = CubicSpline(t, tau / 2).antiderivative()(t); S = np.exp(2j * phi)
        n = int(200 / h); vals = []
        for k in range(0, len(t) - n, n):
            w = np.hanning(n); vals.append(abs(np.sum(w * S[k:k + n]) / w.sum()))
        r = (t.mean() / (2 * math.pi)) ** (-a)
        out['subwindows'].append(dict(t0=float(t[0]), a=float(a), r=r, ratios=[v / r for v in vals]))
        print(tag, a, 'sub-window |<S>|/r:', ' '.join(f'{v/r:.4f}' for v in vals))
def xi(s):
    return s * (s - 1) / 2 * (acb.pi() ** (-s / 2)) * (s / 2).gamma() * s.zeta()
for T in [1e4, 1e6, 1e8, 1e10, 1e12]:
    for a in [0.25, 0.5, 1.0]:
        rs = []
        for dt in [0.0, 0.37, 1.91, 7.3]:
            I = 3.0
            s1 = acb(0.5 - a + I, -(T + dt)); s2 = acb(0.5 + a + I, -(T + dt))
            v = xi(s1) / xi(s2)
            zr = s1.zeta() / s2.zeta()
            rs.append((float(abs(v).mid()), float(abs(zr).mid()), float(v.arg().mid() if hasattr(v, 'arg') else 0)))
        r = (T / (2 * math.pi)) ** (-a)
        out['direct'].append(dict(t=T, a=a, r=r, absS_over_r=[x[0] / r for x in rs], abs_zeta_ratio=[x[1] for x in rs]))
        print(f't={T:.0e} a={a}: |S(t+3i)|/r =', ' '.join(f'{x[0]/r:.5f}' for x in rs), '  |zeta ratio| =', ' '.join(f'{x[1]:.5f}' for x in rs))
json.dump(out, open(os.path.join(D, 'sbar_check.json'), 'w'), indent=1)
