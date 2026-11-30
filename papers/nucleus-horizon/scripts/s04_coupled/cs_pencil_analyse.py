#!/usr/bin/env python
"""Pencil X_omega = cos(omega) Z(z) + sin(omega) Z(-z) of the two mod-5 L-functions (cslib.py).
From the real-axis table (cs_pencil_grid.py): number of real zeros as a function of omega and T, detector of
off-axis pairs (positive local minima / negative local maxima), and Newton location of the off-axis zeros
for selected omega.  usage: cs_pencil_analyse.py table.npy delta out.json [Tnewton]"""
import sys, os, json, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
arr = np.load(sys.argv[1]); d = float(sys.argv[2]); outp = sys.argv[3]; TN = float(sys.argv[4]) if len(sys.argv) > 4 else 1000.0
n = arr.shape[0]; t = np.arange(n)*d; Tmax = t[-1]
z1 = arr[:, 0]; z2 = arr[:, 1]
Ts = [T for T in [200, 500, 1000, 2000, 5000] if T <= Tmax + 1e-9]
idx = [int(round(T/d)) for T in Ts]
def analyse(om, stride=1):
    X = (math.cos(om)*z1 + math.sin(om)*z2)[::stride]
    sg = np.sign(X); ch = np.nonzero(sg[:-1]*sg[1:] < 0)[0]
    # bad extrema: interior grid points that are positive local minima or negative local maxima
    a, b, c = X[:-2], X[1:-1], X[2:]
    bad = np.nonzero(((b > 0) & (b < a) & (b <= c)) | ((b < 0) & (b > a) & (b >= c)))[0] + 1
    return ch*stride, bad*stride
out = dict(delta=d, Tmax=float(Tmax), Ts=Ts)
oms = np.linspace(-math.pi/2, math.pi/2, 721)
tab = []
for om in oms:
    ch, bad = analyse(om); ch2, _ = analyse(om, 2)
    tab.append([float(om)] + [int(np.searchsorted(ch, i)) for i in idx] + [int(np.searchsorted(bad, i)) for i in idx] + [int(np.searchsorted(ch2, i)) for i in idx])
tab = np.array(tab); out['columns'] = ['omega'] + ['Nreal_T%g' % T for T in Ts] + ['Nbad_T%g' % T for T in Ts] + ['Nreal_halfres_T%g' % T for T in Ts]
out['table'] = tab.tolist()
k = len(Ts)
i0 = int(np.argmin(abs(oms))); ip = len(oms)-1; im = 0
summ = {}
for j, T in enumerate(Ts):
    Nref = 0.5*(tab[i0, 1+j] + tab[ip, 1+j]); Nre = tab[:, 1+j]; Nbad = tab[:, 1+k+j]
    off = (Nref - Nre)/Nref
    passive = (Nbad == 0)
    # connected passive interval around omega = 0
    lo = i0
    while lo > 0 and passive[lo-1]: lo -= 1
    hi = i0
    while hi < len(oms)-1 and passive[hi+1]: hi += 1
    summ['T=%g' % T] = dict(N_chi=int(tab[i0, 1+j]), N_chibar=int(tab[ip, 1+j]), N_real_DH=int(tab[np.argmin(abs(oms-math.pi/4)), 1+j]),
        N_real_odd=int(tab[np.argmin(abs(oms+math.pi/4)), 1+j]),
        offline_fraction_DH=float(off[np.argmin(abs(oms-math.pi/4))]), offline_fraction_odd=float(off[np.argmin(abs(oms+math.pi/4))]),
        offline_fraction_mean_over_omega=float(off.mean()), offline_fraction_max=float(off.max()), omega_at_max=float(oms[int(np.argmax(off))]),
        fraction_of_omega_grid_with_no_bad_extremum=float(passive.mean()),
        passive_interval_around_0=[float(oms[lo]), float(oms[hi])], max_missed_by_half_resolution=int((tab[:, 1+j]-tab[:, 1+2*k+j]).max()))
out['summary'] = summ
# fine scan of the passive window around omega = 0 and omega = pi/2 (log grid)
fine = {}
for name, base in [('0', 0.0), ('pi/2', math.pi/2)]:
    for sgn in [+1, -1]:
        eps = np.logspace(-5, math.log10(0.5), 240); first = {}
        for e in eps:
            ch, bad = analyse(base + sgn*e)
            for T, i in zip(Ts, idx):
                if T not in first and np.searchsorted(bad, i) > 0: first[T] = [float(e), float(t[bad[0]])]
        fine['%s%s' % (name, '+' if sgn > 0 else '-')] = {('T=%g' % T): first.get(T) for T in Ts}
out['passivity_threshold_eps'] = fine
json.dump(out, open(outp, 'w'))
# Newton location of off-axis zeros
def newton(X, z):
    z = C(z)
    for _ in range(60):
        f = X(z); dd = dX(X, z, 1e-12); st = f/dd
        if not (abs(st) < 5): return None
        stc = cf(st); z = acb(z.real.mid() - stc.real, z.imag.mid() - stc.imag)
        if abs(stc) < 1e-18: return z
    return None
loc = {}
sel = [('DH_pi/4', math.pi/4), ('odd_-pi/4', -math.pi/4)] + [('om=%.4f' % o, o) for o in [0.01, 0.03, 0.1, 0.2, 0.4, 0.6, math.pi/8, 1.0, 1.2, 1.4, 1.5, -0.1, -0.4, -1.2]]
iN = int(round(min(TN, Tmax)/d))
for name, om in sel:
    X = lambda z, om=om: Xom(z, om)
    ch, bad = analyse(om); bad = bad[bad < iN]; Xr = math.cos(om)*z1 + math.sin(om)*z2
    found = []
    for i in bad:
        x0 = Xr[i]; x2 = (Xr[i+1] - 2*Xr[i] + Xr[i-1])/d**2
        y0 = math.sqrt(abs(2*x0/x2)) if x2 != 0 else 0.1
        for y in [y0, 0.5*y0, 2*y0, 0.1, 0.3, 0.6]:
            z = newton(X, acb(t[i], y))
            if z is not None and abs(float(z.imag)) > 1e-9 and abs(float(z.real) - t[i]) < 1.0:
                found.append((float(z.real), abs(float(z.imag)))); break
    found = sorted(set((round(g, 8), round(b, 10)) for g, b in found))
    Nre = int(np.searchsorted(ch, iN)); Nref = 0.5*(np.searchsorted(analyse(0.0)[0], iN) + np.searchsorted(analyse(math.pi/2)[0], iN))
    loc[name] = dict(omega=om, T=float(t[iN]), n_bad_extrema=int(len(bad)), n_pairs_found=len(found), N_real=Nre, N_ref=float(Nref), deficit_over_2=float((Nref-Nre)/2),
                     max_b=max([b for g, b in found], default=0.0), n_b_gt_half=int(sum(1 for g, b in found if b > 0.5)), zeros=found[:400])
    print(name, {k: v for k, v in loc[name].items() if k != 'zeros'}, loc[name]['zeros'][:4], flush=True)
    out['offaxis'] = loc; json.dump(out, open(outp, 'w'))
print(json.dumps(summ, indent=1)); print(json.dumps(fine, indent=1))
