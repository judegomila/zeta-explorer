#!/usr/bin/env python
"""Time delay tau_a(t) = 2 Re xi'/xi(1/2 + a + it) on a window [t0, t0 + W], step h, for a = 0.25, 0.5, 1.
xi'/xi(s) = 1/s + 1/(s-1) - (1/2) log pi + (1/2) psi(s/2) + zeta'/zeta(s); zeta and zeta' from Arb (python-flint) power series.
Stores smooth part (everything except zeta'/zeta) and finite part 2 Re zeta'/zeta separately.
usage: timedelay.py t0 W h out.npz [prec_bits]
"""
import sys, time
import numpy as np
from flint import acb, acb_series, arb, ctx

t0, W, h, outp = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
ctx.prec = int(sys.argv[5]) if len(sys.argv) > 5 else 80
AS = [0.25, 0.5, 1.0]
n = int(round(W / h)) + 1
ts = t0 + h * np.arange(n)
smooth = np.zeros((len(AS), n)); fin = np.zeros((len(AS), n)); maxrad = 0.0
logpi = arb.pi().log()
T0 = time.time()
for i, a in enumerate(AS):
    for k, t in enumerate(ts):
        s = acb(arb(0.5) + arb(a), arb(float(t)))
        z = acb_series([s, 1], prec=2).zeta()
        ld = z[1] / z[0]
        sm = 1 / s + 1 / (s - 1) - logpi / 2 + (s / 2).digamma() / 2
        fin[i, k] = 2 * float(ld.real.mid())
        smooth[i, k] = 2 * float(sm.real.mid())
        maxrad = max(maxrad, float(ld.real.rad()))
np.savez(outp, t=ts, a=np.array(AS), smooth=smooth, fin=fin, maxrad=maxrad, seconds=time.time() - T0, prec=ctx.prec)
print(outp, n, 'points', 'max radius', maxrad, 'seconds', round(time.time() - T0, 1))
