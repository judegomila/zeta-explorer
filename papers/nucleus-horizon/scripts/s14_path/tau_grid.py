#!/usr/bin/env python
"""Time delay tau_a(t) = 2 Re xi'/xi(1/2 + a + i t) on a window [t0, t0 + W] with step h, one thickness a.
xi'/xi(s) = 1/s + 1/(s-1) - (1/2) log pi + (1/2) psi(s/2) + zeta'/zeta(s); zeta, zeta' from one Arb Taylor jet (80 bits).
usage: tau_grid.py t0 W a h out.npz
"""
import sys, time
import numpy as np
from flint import acb, acb_series, arb, ctx

t0, W, a, h, outp = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
ctx.prec = 80
n = int(round(W / h)) + 1
ts = t0 + h * np.arange(n)
tau = np.empty(n); sm = np.empty(n); maxrad = 0.0
logpi = arb.pi().log()
T0 = time.time()
for k in range(n):
    s = acb(arb(0.5) + arb(a), arb(float(ts[k])))
    z = acb_series([s, 1], prec=2).zeta()
    ld = z[1] / z[0]
    smo = 1 / s + 1 / (s - 1) - logpi / 2 + (s / 2).digamma() / 2
    sm[k] = 2 * float(smo.real.mid())
    tau[k] = sm[k] + 2 * float(ld.real.mid())
    maxrad = max(maxrad, float(ld.real.rad()))
np.savez(outp, t=ts, a=a, tau=tau, smooth=sm, maxrad=maxrad, seconds=time.time() - T0)
print(outp, n, 'points, max radius', maxrad, 'seconds', round(time.time() - T0, 1), flush=True)
