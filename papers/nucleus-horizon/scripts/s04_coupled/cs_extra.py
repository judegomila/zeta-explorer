#!/usr/bin/env python
"""(E1) Poisson (Lorentzian) average of S_a on the real axis versus S_a(t+iI): zeta (equal) and Davenport-Heilbronn at a<b (not equal).
(E2) strength function: local density of reduced widths versus (1/pi)(1-|Sbar|^2)/|1+Sbar|^2, and partial fractions with the corrected tail.
(E3) counterexample: positive time delay on the real axis at fixed a without Hermite-Biehler.
Output out/extra.json"""
import sys, os, json, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
out = {}
def poisson(X, a, t0, Iw, L, d):
    n = int(2*L/d); acc = 0j
    for k in range(n+1):
        t = t0 - L + k*d
        E = X(acb(t, a)); Es = X(acb(t, -a)); S = cf(Es/E)
        acc += S*(Iw/math.pi)/((t-t0)**2 + Iw**2)*(d if 0 < k < n else d/2)
    z = acb(t0, Iw); ex = cf(X(z - I*a)/X(z + I*a))
    return dict(a=a, t0=t0, I=Iw, L=L, step=d, average=[acc.real, acc.imag], S_at_t_plus_iI=[ex.real, ex.imag], abs_diff=abs(acc-ex), tail_bound=2*Iw/(math.pi*L), abs_S_avg=abs(acc), abs_S_point=abs(ex))
# E3 first (closed form)
b, Ld, a = 0.3, 10.0, 0.1
ts = np.linspace(-6, 6, 240001)
pair = (a-b)/(ts**2 + (a-b)**2) + (a+b)/(ts**2 + (a+b)**2)
sinc = math.pi*Ld*math.sinh(2*math.pi*a*Ld)/(math.cosh(2*math.pi*a*Ld) - np.cos(2*math.pi*Ld*ts)) - a/(a*a + ts**2)
dphi = pair + sinc
# direct check of the closed form at one point with complex arithmetic
def Xc(z): return (z*z + b*b)*np.sin(math.pi*Ld*z)/(math.pi*Ld*z)
t1 = 0.37; h = 1e-6; z = complex(t1, a); num = -((Xc(z+h) - Xc(z-h))/(2*h)/Xc(z)).imag
zc = complex(0.0, (b-a)/2); Sval = Xc(zc - 1j*a)/Xc(zc + 1j*a)
out['E3_counterexample'] = dict(X='(z^2+b^2) sin(pi L z)/(pi L z)', b=b, L=Ld, a=a, min_dphi_on_real_axis=float(dphi.min()), t_at_min=float(ts[int(np.argmin(dphi))]),
    closed_form_vs_numeric_at_t=[float(pair[0]*0 + ((a-b)/(t1**2+(a-b)**2) + (a+b)/(t1**2+(a+b)**2) + math.pi*Ld*math.sinh(2*math.pi*a*Ld)/(math.cosh(2*math.pi*a*Ld) - math.cos(2*math.pi*Ld*t1)) - a/(a*a+t1*t1))), float(num)],
    abs_S_at_i_times_half_b_minus_a=abs(Sval), pole_of_S_in_upper_half_plane=[0.0, b-a])
# E2 strength function
r = {}
for a in [0.25, 0.5, 1.0, 0.1]:
    f = os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a%s_T0.json' % {0.25: '0.25', 0.5: '0.5', 1.0: '1.0', 0.1: '0.1'}[a])
    if not os.path.exists(f): continue
    d = json.load(open(f)); tn = np.array([p[0] for p in d['poles']]); g2 = 1/np.array([p[1]+p[2] for p in d['poles']]); T = d['T1']
    rows = []
    for lo, hi in [(100, 1000), (1000, 3000), (3000, 10000)]:
        k = (tn >= lo) & (tn < hi); dens = g2[k].sum()/(hi-lo)*math.pi
        # prediction: average over the window of (1-|S|^2)/|1+S|^2 at t + i I, I = 3
        tt = np.linspace(lo, hi, 400); pr = []
        for t in tt:
            z = acb(float(t), 3.0); S = Xi(z - I*a)/Xi(z + I*a); pr.append(float(((1-abs(S)**2)/abs(1+S)**2).real))
        lead = 1 - 2*math.cos(math.pi*a/2)*np.mean((tt/(2*math.pi))**(-a))
        rows.append(dict(window=[lo, hi], pi_times_sum_gamma2_over_length=float(dens), predicted_from_Sbar=float(np.mean(pr)), leading_order=float(lead)))
    c = 1 - 2*math.cos(math.pi*a/2)*(T/(2*math.pi))**(-a)/(1+a)
    pf = {}
    for zz in [complex(5, 2), complex(30, 0.5), complex(17.0, 0), complex(200.2, 1.0)]:
        ps = np.sum(g2*2*zz/(tn**2 - zz**2)); tail = 2*zz/(math.pi*T)*c
        E, Es, A, B = EAB(Xi, acb(zz.real, zz.imag), a); ex = cf(B/A)
        pf[str(zz)] = dict(abs_err_with_corrected_tail=abs(ex - ps - tail), abs_m=abs(ex))
    r[str(a)] = dict(strength=rows, partial_fraction=pf)
out['E2_strength'] = r
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'extra.json'), 'w'), indent=1)
out['E1_poisson_zeta'] = poisson(Xi, 0.5, 30.003, 1.0, 1500.0, 0.01)
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'extra.json'), 'w'), indent=1)
XD = lambda z: Xom(z, math.pi/4)
out['E1_poisson_DH_a0.2'] = poisson(XD, 0.2, 85.703, 0.5, 250.0, 0.005)
out['E1_poisson_DH_a0.4'] = poisson(XD, 0.4, 85.703, 0.5, 250.0, 0.005)
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'extra.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
