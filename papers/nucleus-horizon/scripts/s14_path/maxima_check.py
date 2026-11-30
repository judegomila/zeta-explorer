#!/usr/bin/env python
"""Check of the grids of tau_grid2.py: 40 points per file re-evaluated at 128 bits with exact abscissae; prints the largest
difference from the stored value and the largest ball radius of the re-evaluation."""
import sys, glob, os
import numpy as np
from flint import acb, acb_series, arb, ctx
ctx.prec = 128
H = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(H, '..', '..', 'data', 's14_path', 'rev1129', 'maxima', 'tau_a*_t*.npz'))):
    d = np.load(f); n = len(d['tau']); name = os.path.basename(f)[:-4]; a_s, t0s = name.split('_')[1][1:], name.split('_')[2][1:]
    hs = {0.004: '0.004', 0.006: '0.006', 0.008: '0.008', 0.05: '0.05', 0.1: '0.1'}[round(float(d['h']), 6)]
    md = 0.0; mr = 0.0
    for k in np.linspace(0, n - 1, 40).astype(int):
        s = acb((arb(0.5) + arb(a_s)).mid(), (arb(t0s) + arb(hs) * int(k)).mid())
        z = acb_series([s, 1], prec=2).zeta(); v = 1 / s + 1 / (s - 1) - arb.pi().log() / 2 + (s / 2).digamma() / 2 + z[1] / z[0]
        md = max(md, abs(2 * float(v.real.mid()) - float(d['tau'][k]))); mr = max(mr, 2 * float(v.real.rad()))
    print(name, 'points', n, 'stored max radius %.1e' % float(d['maxrad']), 'max |difference| %.1e' % md, 'radius at 128 bits %.1e' % mr, flush=True)
