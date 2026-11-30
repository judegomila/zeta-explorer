#!/usr/bin/env python
"""Reduced widths of m_a for the Davenport-Heilbronn rails (X = X_{pi/4} of cslib.py), where its system is passive
(a > 0.3695 for t < 1000), with the zeta rails at the same thickness and the same smooth phase derivative for comparison.
usage: cs_widths_dh.py kind a T0 T1 step out.json   (kind = dh | zeta)"""
import sys, os, json, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
kind, a, T0, T1, h, outp = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
X = (lambda z: Xom(z, math.pi/4)) if kind == 'dh' else Xi
q = 5.0 if kind == 'dh' else 1.0
def ev(t):
    z = acb(t, a); E = X(z); d = dX(X, z, 1e-12)
    Ec = cf(E/abs(E)); return Ec.real, float((-(d/E)).imag)      # cos(phi), phi'
ts = np.arange(T0, T1, h); c = []; dp = []
for t in ts:
    u, v = ev(float(t)); c.append(u); dp.append(v)
c = np.array(c); dp = np.array(dp); poles = []
for i in np.nonzero(c[:-1]*c[1:] < 0)[0]:
    lo, hi, clo = ts[i], ts[i+1], c[i]
    for _ in range(40):
        mid = 0.5*(lo+hi); cm = ev(mid)[0]
        if clo*cm <= 0: hi = mid
        else: lo, clo = mid, cm
    t = 0.5*(lo+hi); poles.append([t, ev(t)[1]])
P = np.array(poles); sm = 0.5*np.log(q*P[:, 0]/(2*math.pi)); x = sm/P[:, 1]; x /= x.mean()
sp = np.diff(P[:, 0])*0.5*(sm[1:]+sm[:-1])/math.pi
res = dict(kind=kind, a=a, T0=T0, T1=T1, n_poles=len(P), mean_smooth=float(sm.mean()), var_x=float(x.var()), min_x=float(x.min()), max_x=float(x.max()),
           grid_min_dphi=float(dp.min()), grid_var_fluct=float((dp - 0.5*np.log(q*np.maximum(ts, 1)/(2*math.pi))).var()), spacing_var=float(sp.var()), poles=poles)
json.dump(res, open(outp, 'w')); print({k: v for k, v in res.items() if k != 'poles'}, flush=True)
