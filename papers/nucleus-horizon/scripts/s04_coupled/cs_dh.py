#!/usr/bin/env python
"""Davenport-Heilbronn control (omega = pi/4 member of the mod-5 family): where passivity is lost.
(1) refine the first off-line zero; (2) time delay phi_a'(t) = -Im X'/X(t+ia) near it as a function of a;
(3) |S_a| and K_a(z,z) at a point of C_+ for a below/above b.  Output out/dh.json"""
import sys, os, json, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
om = math.pi/4; X = lambda z: Xom(z, om); out = {}
def newton(z):
    z = C(z)
    for _ in range(40):
        f = X(z); d = dX(X, z, 1e-12); st = f/d; z = acb(z.real.mid() - st.real.mid(), z.imag.mid() - st.imag.mid())
        if float(abs(st)) < 1e-25: break
    return z
z1 = newton(acb(85.699348, 0.308517)); g = float(z1.real); b = float(z1.imag)
out['first_offline_zero'] = dict(gamma=g, b=b, s=[0.5+b, g], absX=float(abs(X(z1))), absX_nearby=float(abs(X(z1+0.01))))
def dphi(t, a):
    z = acb(t, a); return float((-(dX(X, z, 1e-12)/X(z)).imag))
rows = []
ts = np.arange(g-3, g+3, 0.004)
for a in [0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.28, 0.30, 0.305, 0.308, 0.309, 0.31, 0.32, 0.35, 0.4, 0.5]:
    v = np.array([dphi(float(t), a) for t in ts]); i = int(np.argmin(v))
    # point of C_+ : midway between the real axis and the pole of S_a at gamma + i(b-a)   (for a<b), else z = gamma + 0.05 i
    zt = acb(g + 0.03, (b-a)*0.5) if a < b else acb(g + 0.03, 0.05)
    E, Es, A, B = EAB(X, zt, a); S = Es/E; m = B/A
    K = (abs(E)**2 - abs(Es)**2)/(4*PI*zt.imag)
    rows.append(dict(a=a, min_dphi=float(v[i]), t_at_min=float(ts[i]), dphi_at_gamma=dphi(g, a), test_point=[float(zt.real), float(zt.imag)],
                     abs_S=float(abs(S)), Im_m=float(m.imag), K_over_absE2=float((K/abs(E)**2).real)))
    print(rows[-1], flush=True)
out['delay_scan'] = rows
# a-interval on which the real-axis time delay is negative somewhere near the zero: bisection for the lower edge
def mind(a): return min(dphi(float(t), a) for t in np.arange(g-0.6, g+0.6, 0.004))
lo, hi = 0.005, 0.25
if mind(lo) > 0 and mind(hi) < 0:
    for _ in range(30):
        mid = 0.5*(lo+hi)
        if mind(mid) > 0: lo = mid
        else: hi = mid
    out['a_lower_edge_of_negative_delay'] = 0.5*(lo+hi)
else: out['a_lower_edge_of_negative_delay'] = dict(mind_lo=mind(lo), mind_hi=mind(hi))
# smooth background of the delay at this height: (1/2) log(5 t / (2 pi))
out['background_half_log'] = 0.5*math.log(5*g/(2*math.pi))
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'dh.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'delay_scan'}, indent=1))
