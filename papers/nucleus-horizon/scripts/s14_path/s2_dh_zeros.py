#!/usr/bin/env python
"""Test S2: zeros of the Davenport-Heilbronn function f(s) = sum c(n) n^-s, c periodic mod 5 = (1, k, -k, -1, 0),
k = (sqrt(10 - 2 sqrt 5) - 2)/(sqrt 5 - 1), with real part above sigma0 = 0.87 (displacement above 0.37), for T1 <= Im s <= T2.
Method: f on the line Re s = sigma0 by Euler-Maclaurin for the four Hurwitz zeta functions (double precision; N = max(30, t/2)
terms per residue class, 12 Bernoulli terms).  The unwrapped argument of f along the line falls by 2 pi for each zero to the right
(f -> 1 as Re s -> +infinity).  Seeds: grid points where the argument falls fastest; Newton iteration in the plane with the same
evaluator; zeros are refined with Arb (128 bits) through the functional-equation-symmetric function of cslib.
usage: s2_dh_zeros.py T1 T2 step out.json [sigma0]   (sigma0 = 0.87 by default; steps with an argument change above 2 rad are bisected)"""
import sys, os, json, math, time
import numpy as np
T1, T2, H, outp = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
SIG0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.87
KAP = (math.sqrt(10 - 2 * math.sqrt(5)) - 2) / (math.sqrt(5) - 1)
CR = np.array([1.0, KAP, -KAP, -1.0]); AL = np.array([0.2, 0.4, 0.6, 0.8])
B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330, 854513 / 138, -236364091 / 2730]
FACT = [math.factorial(2 * j) for j in range(1, 13)]
def f_vec(s, N):
    """f at complex points s (1-d array), common N."""
    s = np.asarray(s, dtype=complex)[:, None]
    tot = np.zeros(s.shape[0], dtype=complex)
    k = np.arange(N)[None, :]
    for c, al in zip(CR, AL):
        lg = np.log(k + al)
        tot += c * np.exp(-s * lg).sum(axis=1)
        x = N + al; s1 = s[:, 0]; xs = np.exp(-s1 * math.log(x))
        tail = xs * x / (s1 - 1) + xs / 2
        poch = s1.copy(); xp = xs / x
        for j in range(12):
            tail += B2[j] / FACT[j] * poch * xp
            poch = poch * (s1 + 2 * j + 1) * (s1 + 2 * j + 2); xp = xp / (x * x)
        tot += c * tail
    return tot * np.exp(-s[:, 0] * math.log(5.0))
def f_pt(s):
    N = max(30, int(abs(s.imag) / 2) + 2); return f_vec(np.array([s]), N)[0]
def newton(s):
    for _ in range(60):
        v = f_pt(s); h = 1e-6; d = (f_pt(s + h) - f_pt(s - h)) / (2 * h)
        if d == 0: return None
        st = v / d
        if abs(st) > 0.5: st = st / abs(st) * 0.5
        s = s - st
        if abs(st) < 1e-11: return s
    return None
t0 = time.time(); ts = np.arange(T1, T2 + H / 2, H); F = np.empty(len(ts), dtype=complex); CH = 64
for i in range(0, len(ts), CH):
    tt = ts[i:i + CH]; N = max(30, int(tt[-1] / 2) + 2); F[i:i + CH] = f_vec(SIG0 + 1j * tt, N)
ph = np.angle(F); dph = np.diff(ph); dph = (dph + np.pi) % (2 * np.pi) - np.pi
bad = np.nonzero(np.abs(dph) > 2.0)[0]
# refine ambiguous steps by bisection
def step_arg(ta, tb, fa, fb, depth=0):
    d = np.angle(fb / fa)
    if abs(d) < 1.5 or depth > 12: return d
    tm = 0.5 * (ta + tb); fm = f_pt(SIG0 + 1j * tm)
    return step_arg(ta, tm, fa, fm, depth + 1) + step_arg(tm, tb, fm, fb, depth + 1)
for i in bad: dph[i] = step_arg(ts[i], ts[i + 1], F[i], F[i + 1])
A = np.concatenate([[0.0], np.cumsum(dph)])
wind = -(A[-1] - A[0]) / (2 * math.pi)
# seeds: local minima of the argument rate below -0.5 per unit t, and local minima of |f| below 0.3
rate = dph / H; seeds = []
for i in range(1, len(rate) - 1):
    if rate[i] < -0.5 and rate[i] <= rate[i - 1] and rate[i] <= rate[i + 1]:
        for ds in (0.02, 0.1, 0.25, 0.5):
            seeds.append(complex(SIG0 + ds, ts[i] + H / 2))
zs = []
for s in seeds:
    z = newton(s)
    if z is None or z.real <= SIG0 - 0.05 or z.real > 3 or z.imag < T1 - 1 or z.imag > T2 + 1: continue
    if all(abs(z - w) > 1e-6 for w in zs): zs.append(z)
zs.sort(key=lambda z: z.imag)
res = dict(T1=T1, T2=T2, step=H, sigma0=SIG0, winding=wind, ambiguous_steps=int(len(bad)), seconds=time.time() - t0, min_abs_f=float(np.abs(F).min()),
           zeros=[dict(re=z.real, im=z.imag, displacement=z.real - 0.5) for z in zs if z.real > SIG0], near_line=[dict(re=z.real, im=z.imag) for z in zs if z.real <= SIG0])
json.dump(res, open(outp, 'w'), indent=1)
print(T1, T2, 'winding %.3f' % wind, 'zeros right of line', len(res['zeros']), 'seconds %.0f' % res['seconds'], flush=True)
for z in res['zeros']: print('  %.9f + %.9f i   b = %.6f' % (z['re'], z['im'], z['displacement']))
