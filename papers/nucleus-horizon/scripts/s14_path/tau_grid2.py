#!/usr/bin/env python
"""As tau_grid.py, for heights where a double cannot hold t0 + k h: the abscissa is formed in Arb as t0 + k h (t0, h given as decimal
strings), its midpoint is used as an exact number, and the offset k h is stored.  tau_a(t) = 2 Re xi'/xi(1/2 + a + i t), Arb at 80 bits.
usage: tau_grid2.py t0 W a h out.npz"""
import sys, time
import numpy as np
from flint import acb, acb_series, arb, ctx
t0s, W, a_s, hs, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
ctx.prec = 80
h = float(hs); n = int(round(W / h)) + 1; off = h * np.arange(n); tau = np.empty(n); sm = np.empty(n); maxrad = 0.0
T0a = arb(t0s); H = arb(hs); A = arb(a_s); logpi = arb.pi().log(); T0 = time.time()
for k in range(n):
    s = acb((arb(0.5) + A).mid(), (T0a + H * k).mid())   # exact midpoints: an inexact abscissa inflates the ball of zeta'/zeta
    z = acb_series([s, 1], prec=2).zeta(); ld = z[1] / z[0]
    smo = 1 / s + 1 / (s - 1) - logpi / 2 + (s / 2).digamma() / 2
    sm[k] = 2 * float(smo.real.mid()); tau[k] = sm[k] + 2 * float(ld.real.mid()); maxrad = max(maxrad, float(ld.real.rad()))
    if k % 500 == 0: print(k, n, round(time.time() - T0), flush=True)
np.savez(outp, t0=float(t0s), off=off, a=float(a_s), h=h, tau=tau, smooth=sm, maxrad=maxrad, seconds=time.time() - T0)
print(outp, n, 'points, max radius', maxrad, 'seconds', round(time.time() - T0, 1), flush=True)
