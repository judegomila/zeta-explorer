#!/usr/bin/env python
"""Test S3 (no precursor).  Window statistics of tau_a at a = 0.25 for the Davenport-Heilbronn function on [20, 84] (its first off-line
zero is at 85.699, displacement 0.3085) against: L(s,chi), L(s,chibar) (chi mod 5, chi(2) = i) on [20, 84]; zeta on [228, 292] (same
number of zeros by the counting formula, same kappa at the midpoint); zeta on [100, 420] (same kappa profile under t -> 5t).
Scatter set: L(chi), L(chibar) on [20+4k, 84+4k], k = -2..8, and zeta on [168+10k, 232+10k], k = 0..12.
Statistics: mean of tau over the smooth mean; variance over the isolated-Lorentzian value L/a - L^2; maxima per zero (zeros by the
counting formula W L / 2 pi, L = log(q t_mid / 2 pi)); min/mean.  Also the number of sign changes of the real function on the line.
Output ../data/rev1129/s3.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 's04_coupled'))
from cslib import *
A = 0.25; h = 0.01
def tau_mod5(om, ts):
    X = lambda z: Xom(z, om); out = np.empty(len(ts)); re = np.empty(len(ts))
    for i, t in enumerate(ts):
        z = acb(float(t), A); out[i] = 2 * float((-(dX(X, z, 1e-12) / X(z)).imag)); re[i] = float(X(acb(float(t), 0)).real)
    return out, re
def tau_zeta(ts):
    out = np.empty(len(ts)); re = np.empty(len(ts))
    for i, t in enumerate(ts):
        tot, ar, fi = dlogxi(HALF + arb(A) + I * arb(float(t))); out[i] = 2 * float(tot.real); re[i] = float(Xi(acb(float(t), 0)).real)
    return out, re
def stats(ts, tau, re, q):
    W = ts[-1] - ts[0]; tm = 0.5 * (ts[0] + ts[-1]); L = math.log(q * tm / (2 * math.pi)); nz = W * L / (2 * math.pi)
    mean = float(np.trapezoid(tau, ts) / W); var = float(np.trapezoid((tau - mean) ** 2, ts) / W)
    mx = int(np.count_nonzero((tau[1:-1] > tau[:-2]) & (tau[1:-1] >= tau[2:])))
    sc = int(np.count_nonzero(np.sign(re[1:]) != np.sign(re[:-1])))
    return dict(t0=float(ts[0]), t1=float(ts[-1]), q=q, kappa_mid=A * L / math.pi, zeros_formula=nz, sign_changes=sc, maxima=mx, mean=mean, var=var,
                mean_over_L=mean / L, var_over_lorentz=var / (L / A - L * L), maxima_per_zero=mx / nz, maxima_per_sign_change=mx / max(sc, 1),
                min_over_mean=float(tau.min()) / mean, tau_min=float(tau.min()))
def window(ts, tau, re, q, lo, hi):
    m = (ts >= lo - 1e-9) & (ts <= hi + 1e-9); return stats(ts[m], tau[m], re[m], q)
out = {}
t5 = np.arange(12.0, 116.0 + h / 2, h); tz = np.arange(100.0, 420.0 + h / 2, h)
dh = tau_mod5(math.pi / 4, np.arange(20.0, 84.0 + h / 2, h)); print('DH done', flush=True)
l0 = tau_mod5(0.0, t5); l1 = tau_mod5(math.pi / 2, t5); print('L done', flush=True)
zz = tau_zeta(tz); print('zeta done', flush=True)
out['DH'] = stats(np.arange(20.0, 84.0 + h / 2, h), dh[0], dh[1], 5)
out['L_chi'] = window(t5, l0[0], l0[1], 5, 20, 84); out['L_chibar'] = window(t5, l1[0], l1[1], 5, 20, 84)
out['zeta_228_292'] = window(tz, zz[0], zz[1], 1, 228, 292); out['zeta_100_420'] = window(tz, zz[0], zz[1], 1, 100, 420)
sc = []
for k in range(-2, 9):
    sc.append(window(t5, l0[0], l0[1], 5, 20 + 4 * k, 84 + 4 * k)); sc.append(window(t5, l1[0], l1[1], 5, 20 + 4 * k, 84 + 4 * k))
for k in range(13): sc.append(window(tz, zz[0], zz[1], 1, 168 + 10 * k, 232 + 10 * k))
out['scatter'] = sc
keys = ('mean_over_L', 'var_over_lorentz', 'maxima_per_zero', 'min_over_mean')
summ = {}
for k in keys:
    v = np.array([r[k] for r in sc]); summ[k] = dict(DH=out['DH'][k], scatter_mean=float(v.mean()), scatter_sd=float(v.std(ddof=1)), scatter_min=float(v.min()), scatter_max=float(v.max()),
                                                    z=float((out['DH'][k] - v.mean()) / v.std(ddof=1)), L_chi=out['L_chi'][k], L_chibar=out['L_chibar'][k], zeta_228_292=out['zeta_228_292'][k], zeta_100_420=out['zeta_100_420'][k])
out['summary'] = summ
# contribution of the off-line pair at t = 84 against an on-line double zero at the same height
g, b = 85.699348485377592, 0.308517182456637; d = g - 84.0
off = 2 * (A - b) / ((A - b) ** 2 + d * d) + 2 * (A + b) / ((A + b) ** 2 + d * d); on = 4 * A / (A * A + d * d)
out['pair_at_84'] = dict(offline_pair=off, online_double=on, difference=off - on)
json.dump(out, open(os.path.join(H, '..', '..', 'data', 's14_path', 'rev1129', 's3.json'), 'w'), indent=1)
for k in ('DH', 'L_chi', 'L_chibar', 'zeta_228_292', 'zeta_100_420'): print(k, json.dumps(out[k]))
print(json.dumps(summ, indent=1)); print(out['pair_at_84'])
