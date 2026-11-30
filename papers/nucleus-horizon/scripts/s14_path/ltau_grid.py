#!/usr/bin/env python
"""Time delay of the two-rail system of a Dirichlet L-function (or zeta) on a window, one thickness a.
tau_a(t) = 2 Re Lambda'/Lambda(1/2 + a + i t),  Lambda(s) = (q/pi)^((s+k)/2) Gamma((s+k)/2) L(s, chi), k = parity of chi (q = 1, k = 0: zeta
without the factor s(s-1), whose contribution 2 Re[1/s + 1/(s-1)] is added for zeta).  Re L'/L = d/dsigma log|L| by a central difference
(step 1e-7 at 96 bits; truncation error of order 1e-14 times the third derivative, rounding error below 1e-18).  Arb balls; midpoints stored.
usage: ltau_grid.py q label t0 W a h out.npz        (q = 1: zeta)
"""
import sys, time
import numpy as np
from flint import acb, acb_series, arb, ctx, dirichlet_char
q, lab = int(sys.argv[1]), int(sys.argv[2]); t0, W, a, h, outp = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
ctx.prec = 96
n = int(round(W / h)) + 1; ts = t0 + h * np.arange(n); tau = np.empty(n); sm = np.empty(n)
PI = arb.pi(); EPS = arb(10) ** -7; T0 = time.time()
if q > 1:
    ch = dirichlet_char(q, lab); assert ch.is_primitive(); par = ch.parity()
for k in range(n):
    sig = arb(0.5) + arb(a); t = arb(float(ts[k])); s = acb(sig, t)
    if q == 1:
        z = acb_series([s, 1], prec=2).zeta(); fin = (z[1] / z[0]).real
        smo = (1 / s + 1 / (s - 1) - PI.log() / 2 + (s / 2).digamma() / 2).real
    else:
        lp = abs(ch.l(acb(sig + EPS, t))).log(); lm = abs(ch.l(acb(sig - EPS, t))).log(); fin = (lp - lm) / (2 * EPS)
        smo = ((arb(q) / PI).log() / 2 + ((s + par) / 2).digamma() / 2).real
    sm[k] = 2 * float(smo.mid()); tau[k] = sm[k] + 2 * float(fin.mid())
np.savez(outp, t=ts, a=a, q=q, label=lab, tau=tau, smooth=sm, seconds=time.time() - T0)
print(outp, n, 'points, seconds', round(time.time() - T0, 1), flush=True)
