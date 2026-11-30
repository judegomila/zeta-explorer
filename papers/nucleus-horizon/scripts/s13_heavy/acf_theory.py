#!/usr/bin/env python
"""Predicted autocorrelation of the fluctuating part of tau_a from the diagonal prime sum,
C_a(delta) = 2 Re D(1 + 2a + i delta),  D(s) = sum_n Lambda(n)^2 n^(-s) = sum_{k,m>=1} mu(m) m (zeta'/zeta)'(k m s),
(exact Dirichlet-series identity for Re s > 1). Half width at half maximum, first zero, and comparison with the
small-a form 2 Re (2a + i delta)^(-2) and the single-prime form cos(delta log 2)."""
import json, os
from mpmath import mp, mpf, mpc, zeta, findroot, log, pi, sqrt

def moebius(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    return -r if n > 1 else r

mp.dps = 20

def dlog2(u):
    z, z1, z2 = zeta(u), zeta(u, derivative=1), zeta(u, derivative=2)
    return z2 / z - (z1 / z) ** 2

def D(s, tol=mpf(10) ** -16):
    tot = mpc(0); j = 1
    while True:
        # collect all (k, m) with k m = j: coefficient sum_{m | j} mu(m) m
        c = sum(moebius(m) * m for m in range(1, j + 1) if j % m == 0)
        term = c * dlog2(j * s) if c else 0
        tot += term
        if j * s.real > 60 and abs(mpf(2) ** (-j * s.real)) * j * j < tol:
            break
        j += 1
    return tot

def C(a, d):
    return 2 * D(mpc(1 + 2 * a, d)).real

out = []
print('a      4V(a)=C(0)   1/(2a^2)   HWHM     HWHM/a   first zero  zero/(2a)   [small-a: HWHM 0.972a, zero 2a; one prime: HWHM 1.511, zero 2.266]')
for a in [mpf('0.05'), mpf('0.1'), mpf('0.25'), mpf('0.5'), mpf(1), mpf(2), mpf(4)]:
    c0 = C(a, mpf(0))
    hw = findroot(lambda d: C(a, d) / c0 - mpf('0.5'), (mpf('0.5') * a, mpf('1.2') * a + mpf('0.3')), solver='anderson', tol=1e-10)
    d0 = a / 2
    while C(a, d0 + mpf('0.05')) > 0:      # scan for the first sign change, then refine
        d0 += mpf('0.05')
    z0 = findroot(lambda d: C(a, d) / c0, (d0, d0 + mpf('0.05')), solver='anderson', tol=1e-10)
    out.append(dict(a=float(a), fourV=float(c0), V=float(c0 / 4), gue=float(1 / (2 * a * a)), hwhm=float(hw), zero=float(z0)))
    print(f'{float(a):<5g} {float(c0):11.6f} {float(1/(2*a*a)):10.4f} {float(hw):8.4f} {float(hw/a):7.4f} {float(z0):9.4f} {float(z0/(2*a)):8.4f}')
print('one prime: HWHM = (pi/3)/log 2 =', float(pi / 3 / log(2)), ' zero = (pi/2)/log 2 =', float(pi / 2 / log(2)), ' period 2pi/log 2 =', float(2 * pi / log(2)))
print('small a: HWHM/a = 2 sqrt(sqrt(5) - 2) =', float(2 * sqrt(sqrt(5) - 2)))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's13_heavy', 'acf_theory.json'), 'w'), indent=1)
