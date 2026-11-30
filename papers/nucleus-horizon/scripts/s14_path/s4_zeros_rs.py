#!/usr/bin/env python
"""Ordinates of the zeros of zeta up to T (for test S4): Arb (acb.zeta_zeros, 64 bits) below 1000; above, sign changes of the
Riemann-Siegel function Z(t) (main sum plus the first correction term C0) on a grid of step 0.02, refined by three secant steps.
Where Z has a positive local minimum or a negative local maximum on the grid (a missed close pair), the two grid steps are searched
with step 0.0004.  Not a rigorous enumeration; the count is compared with the exact count from Arb.
usage: s4_zeros_rs.py T out.npy"""
import sys, math, time
import numpy as np
from flint import acb, arb, fmpz, ctx
T = float(sys.argv[1]); outp = sys.argv[2]; ctx.prec = 64
z = acb.zeta_zeros(fmpz(1), 649); low = np.array([float(w.imag.mid()) for w in z]); assert low[-1] < 1000 < 1001.4
def theta(t): return t / 2 * np.log(t / (2 * np.pi)) - t / 2 - np.pi / 8 + 1 / (48 * t) + 7 / (5760 * t**3)
def Z(t):
    t = np.atleast_1d(t); r = np.sqrt(t / (2 * np.pi)); N = np.floor(r).astype(int); p = r - N; Nmax = int(N.max())
    n = np.arange(1, Nmax + 1)[None, :]; th = theta(t)[:, None]
    terms = np.cos(th - t[:, None] * np.log(n)) / np.sqrt(n); terms[n > N[:, None]] = 0.0
    c0 = np.cos(2 * np.pi * (p * p - p - 1 / 16)) / np.cos(2 * np.pi * p)
    return 2 * terms.sum(axis=1) + (-1.0) ** (N - 1) * (t / (2 * np.pi)) ** -0.25 * c0
h = 0.02; extra = 0; out = [low]; t0 = time.time(); CH = 20000; a = 1000.0
while a < T:
    ts = a + h * np.arange(CH + 1); zv = Z(ts); i = np.nonzero(np.sign(zv[1:]) != np.sign(zv[:-1]))[0]
    x0 = ts[i]; x1 = ts[i + 1]; f0 = zv[i]; f1 = zv[i + 1]
    for _ in range(3):
        xm = x1 - f1 * (x1 - x0) / (f1 - f0); fm = Z(xm); same = np.sign(fm) == np.sign(f0)
        x0 = np.where(same, xm, x0); f0 = np.where(same, fm, f0); x1 = np.where(same, x1, xm); f1 = np.where(same, f1, fm)
    out.append(x1 - f1 * (x1 - x0) / (f1 - f0))
    # missed close pairs: a positive local minimum or negative local maximum of Z on the grid; search it on a grid of step h/50
    az = np.abs(zv); j = np.nonzero((az[1:-1] < az[:-2]) & (az[1:-1] <= az[2:]) & (np.sign(zv[1:-1]) == np.sign(zv[:-2])) & (np.sign(zv[1:-1]) == np.sign(zv[2:])))[0] + 1
    for jj in j:
        tf = np.linspace(ts[jj - 1], ts[jj + 1], 101); zf = Z(tf); k = np.nonzero(np.sign(zf[1:]) != np.sign(zf[:-1]))[0]
        if len(k): out.append(tf[k] - zf[k] * (tf[k + 1] - tf[k]) / (zf[k + 1] - zf[k])); extra += len(k)
    a = ts[-1]
g = np.sort(np.concatenate(out)); g = g[g <= T + 100]; np.save(outp, g)
exact = int(arb.zeta_nzeros(arb(T)).mid().floor().unique_fmpz())
print('zeros found below T:', int((g <= T).sum()), 'of which from the fine search:', extra, 'exact count:', exact, 'seconds', round(time.time() - t0, 1), flush=True)
