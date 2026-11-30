#!/usr/bin/env python
"""Overlap parameter kappa = (a/pi) log(t/2pi) for the two windows quoted at t0 = 1e4 (heavy section: [1e4, 1.2e4];
limiting-temperature section: [1e4, 1e4+400]) and at 1e6 ([1e6, 1e6+2000]; [1e6, 1e6+200]): value at the lower end, at the midpoint,
at the upper end, and the mean over the window.  mpmath, 30 digits."""
import mpmath as mp, json, os
mp.mp.dps = 30
def kap(a, t): return mp.mpf(a) / mp.pi * mp.log(t / (2 * mp.pi))
def kmean(a, t0, t1):  # (1/W) int kappa dt, closed form
    F = lambda t: t * mp.log(t / (2 * mp.pi)) - t
    return mp.mpf(a) / mp.pi * (F(mp.mpf(t1)) - F(mp.mpf(t0))) / (t1 - t0)
out = []
for (t0, W, sec) in ((1e4, 2000, 'heavy'), (1e4, 400, 'limiting'), (1e6, 2000, 'heavy'), (1e6, 200, 'limiting')):
    for a in ('0.5', '0.25'):
        r = dict(section=sec, t0=t0, W=W, a=float(a), lower=float(kap(a, t0)), midpoint=float(kap(a, t0 + W / 2)), upper=float(kap(a, t0 + W)), window_mean=float(kmean(a, t0, t0 + W)))
        out.append(r); print(r)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's14_path', 'rev1129', 'kappa_windows.json'), 'w'), indent=1)
