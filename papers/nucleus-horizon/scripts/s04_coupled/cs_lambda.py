#!/usr/bin/env python
"""Archimedean rail x finite rail.  xi(s) = [pi^{-s/2} Gamma(s/2)] * [s(s-1) zeta(s)/2].
Phase derivative on Re s = 1/2 + a:  phi' = arch + fin,  arch = Re(-log(pi)/2 + psi(s/2)/2), fin = Re(1/s + 1/(s-1) + zeta'/zeta).
One-parameter family phi'_lambda = arch + lambda*fin; passive (in the time-delay sense) on [0,T] iff lambda in [lam_minus, lam_plus].
usage: cs_lambda.py T step ; output data/s04_coupled/lambda.json"""
import sys, os, json, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
T = float(sys.argv[1]); h = float(sys.argv[2]); out = {}
for a in [0.05, 0.1, 0.25, 0.5, 1.0, 2.0]:
    n = int(T/h); ar = np.empty(n+1); fi = np.empty(n+1); ts = np.arange(n+1)*h; ts[0] = 1e-6
    for i, t in enumerate(ts):
        tot, arch, fin = dlogxi(HALF + arb(a) + I*arb(float(t)))
        ar[i] = float(arch.real); fi[i] = float(fin.real)
    rec = dict(a=a, T=T, step=h)
    neg = fi < 0; pos = fi > 0
    # constraint arch + lam*fin >= 0
    up = np.where(neg, ar/np.where(neg, -fi, 1), np.inf); lo = np.where(pos, -ar/np.where(pos, fi, 1), -np.inf)
    i1 = int(np.argmin(up)); i2 = int(np.argmax(lo))
    rec.update(lam_plus=float(up[i1]), lam_plus_t=float(ts[i1]), lam_minus=float(lo[i2]), lam_minus_t=float(ts[i2]),
               min_total=float((ar+fi).min()), min_total_t=float(ts[int(np.argmin(ar+fi))]),
               arch_min=float(ar.min()), arch_negative_below_t=float(ts[np.nonzero(ar < 0)[0].max()]) if (ar < 0).any() else None,
               fin_min=float(fi.min()), fin_min_t=float(ts[int(np.argmin(fi))]), frac_t_fin_negative=float(neg.mean()),
               frac_t_arch_negative=float((ar < 0).mean()))
    out[str(a)] = rec; print(json.dumps(rec), flush=True)
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'lambda.json'), 'w'), indent=1)
