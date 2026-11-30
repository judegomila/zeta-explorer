#!/usr/bin/env python
"""Test S4: the window lambda_-(a;T) <= lambda <= lambda_+(a;T) in which arch_a(t) + lambda fin_a(t) >= 0 on 0 <= t <= T,
for T up to 1e6.  phi' = tau_a/2 = arch + fin, arch_a = Re(-log(pi)/2 + psi(s/2)/2), s = 1/2 + a + i t.
lambda_+ = min over {fin < 0} of arch/(-fin);  lambda_- = max over {fin > 0} of -arch/fin (possible only where arch < 0, t < 6.3).
t <= 1000: direct evaluation with Arb, step 0.02.  t > 1000: tau_a(t) = sum over zeros of 2a/(a^2 + (t - g)^2) (Hadamard product; all
zeros below 3e12 are on the line), with the computed zeros within 60 of the block and the smooth density (1/2pi) log(g/2pi) outside it
(both signs of g); step 0.05.  In each decade of t the 40 blocks (length 50) with the smallest value are re-evaluated with Arb on a grid of step 0.002.
usage: s4_lambda.py a zeros.npy out.json"""
import sys, os, json, math, time
import numpy as np
from scipy.special import digamma
from flint import acb, acb_series, arb, ctx
a = float(sys.argv[1]); G = np.load(sys.argv[2]); outp = sys.argv[3]; ctx.prec = 80; TMAX = 1.0e6; R = 60.0
def arb_parts(t):
    s = acb(arb(0.5) + arb(a), arb(float(t))); z = acb_series([s, 1], prec=2).zeta()
    ar = (-arb.pi().log() / 2 + (s / 2).digamma() / 2).real; fi = (1 / s + 1 / (s - 1) + z[1] / z[0]).real
    return float(ar.mid()), float(fi.mid())
def arch_np(t): return (-math.log(math.pi) / 2 + digamma((0.5 + a + 1j * t) / 2) / 2).real
XG, WG = np.polynomial.legendre.leggauss(48); XG = 0.5 * (XG + 1); WG = 0.5 * WG
def dens(g): return np.log(np.maximum(g, 2 * np.pi) / (2 * np.pi)) / (2 * np.pi)
def tail(t, lo, hi):
    """smooth-density part of sum 2a/(a^2+(t-g)^2): g in (2pi, lo), g > hi, and g < -2pi.  Substitutions u = U/y^2 (upper), u = 1/v (lower)."""
    t = t[:, None]; y = XG[None, :]; w = WG[None, :]
    U = hi - t; u = U / (y * y); up = (2 * a / (a * a + u * u) * dens(t + u) * 2 * U / y**3 * w).sum(axis=1)
    U = t + 2 * np.pi; u = U / (y * y); ng = (2 * a / (a * a + u * u) * dens(u - t) * 2 * U / y**3 * w).sum(axis=1)
    v0 = 1 / (t - 2 * np.pi); v1 = 1 / (t - lo); v = v0 + (v1 - v0) * y; u = 1 / v
    dn = (2 * a / (a * a + u * u) * dens(t - u) * u * u * (v1 - v0) * w).sum(axis=1)
    return up + ng + dn
t0 = time.time(); rec = dict(a=a)
# (1) direct, t <= 1000
ts = np.arange(0, 1000 + 1e-9, 0.02); ts[0] = 1e-6; ar = np.empty(len(ts)); fi = np.empty(len(ts))
for i, t in enumerate(ts): ar[i], fi[i] = arb_parts(t)
neg = fi < 0; pos = fi > 0
up = np.where(neg, ar / np.where(neg, -fi, 1), np.inf); lo_ = np.where(pos, -ar / np.where(pos, fi, 1), -np.inf)
i1 = int(np.argmin(up)); i2 = int(np.argmax(lo_))
rec['direct_1000'] = dict(lam_plus=float(up[i1]), lam_plus_t=float(ts[i1]), lam_minus=float(lo_[i2]), lam_minus_t=float(ts[i2]),
                          arch_negative_below_t=float(ts[np.nonzero(ar < 0)[0].max()]))
best = float(up[i1]); best_t = float(ts[i1]); records = []; decade_min = {}; cand = {}
print('direct', rec['direct_1000'], round(time.time() - t0), flush=True)
# (2) zero sum, 1000 < t <= 1e6
BL = 50.0; h = 0.05; nb = int((TMAX - 1000) / BL); chk = []
rng = np.random.default_rng(1)
for b in range(nb):
    c0 = 1000 + b * BL; c1 = c0 + BL; t = c0 + h * np.arange(int(round(BL / h)) + (1 if b == nb - 1 else 0))
    lo = c0 - R; hi = c1 + R; g = G[(G > lo) & (G < hi)]
    tau = (2 * a / (a * a + (t[:, None] - g[None, :]) ** 2)).sum(axis=1) + tail(t, lo, hi)
    arc = arch_np(t); fin = tau / 2 - arc; r = np.where(fin < 0, arc / np.where(fin < 0, -fin, 1), np.inf)
    j = int(np.argmin(r)); dec = int(math.floor(math.log10(c0)))
    if r[j] < decade_min.get(dec, (np.inf, 0))[0]: decade_min[dec] = (float(r[j]), float(t[j]))
    cand.setdefault(dec, []).append((float(r[j]), float(t[j])))
    if r[j] < best: best = float(r[j]); best_t = float(t[j]); records.append((best_t, best))
    if b % 400 == 0:
        k = int(rng.integers(len(t))); ar1, fi1 = arb_parts(t[k]); chk.append((float(t[k]), float(tau[k]), 2 * (ar1 + fi1)))
rec['zero_sum'] = dict(records=records, decade_min={str(k): v for k, v in decade_min.items()}, check_max_abs_diff=max(abs(x[1] - x[2]) for x in chk), checks=len(chk))
# (3) Arb refinement of the smallest value in each decade above 1000 and of each record
def refine(tc):
    tt = np.arange(tc - 0.3, tc + 0.3, 0.002); v = []
    for x in tt:
        ar1, fi1 = arb_parts(x); v.append(ar1 / (-fi1) if fi1 < 0 else np.inf)
    k = int(np.argmin(v)); return float(tt[k]), float(v[k])
# per decade: the 40 blocks with the smallest zero-sum value are re-evaluated with Arb; the decade minimum is the smallest refined value
dm = {}
for k, lst in cand.items():
    lst = sorted(lst)[:40]; ref = [refine(x[1]) for x in lst]; b_ = min(ref, key=lambda c: c[1])
    dm[str(k)] = dict(t=b_[0], value=b_[1], zero_sum_value_same_block=[x[0] for x, y in zip(lst, ref) if y == b_][0], candidates=len(lst),
                      max_abs_diff_zero_sum_minus_arb=max(abs(x[0] - y[1]) for x, y in zip(lst, ref)), second=sorted(ref, key=lambda c: c[1])[1])
rec['decade_min_arb'] = dm
rec['records_arb'] = [refine(x[0]) for x in records[-5:]]
lp = {}
cands = [(rec['direct_1000']['lam_plus_t'], rec['direct_1000']['lam_plus'])] + [(v['t'], v['value']) for v in dm.values()] + [tuple(x) for x in rec['records_arb']]
for T in (1e3, 1e4, 1e5, 1e6):
    ok = [c for c in cands if c[0] <= T]
    lp[str(int(T))] = min(ok, key=lambda c: c[1])
rec['lam_plus_T'] = lp; rec['lam_minus'] = rec['direct_1000']['lam_minus']; rec['seconds'] = time.time() - t0
json.dump(rec, open(outp, 'w'), indent=1); print(json.dumps(rec), flush=True)
