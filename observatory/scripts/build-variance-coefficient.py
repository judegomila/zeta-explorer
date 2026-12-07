#!/usr/bin/env python3
"""Reference values and small-a series of the finite-height variance coefficient.

Run from the observatory directory, with mpmath and numpy available:

    python3 scripts/build-variance-coefficient.py

Prints the constants that are pasted into dist/rails-model.js (C_SERIES,
C_REFERENCE). Nothing is written to disk.

    C(a) = -2 zeta(1-2a) zeta(1+2a) A(2a),
    A(eta) = prod_p [1 - (1 - p^(-eta))^2 / (p-1)^2]

is the coefficient of <(t/2pi)^(-2a)> in the mean square of 2 Re zeta'/zeta on
the line Re s = 1/2 + a (Conrey and Snaith, Theorem 2.5 of "Applications of the
L-functions ratios conjectures", with both shifts equal to a). That formula is
conjectural: it is derived from the ratios conjecture, under RH, and is stated
for a < 1/4. This script evaluates the expression; it does not test it.

Methods
  log A(eta): primes below P = 2*10^7 summed directly (numpy), plus the tail
      sum_{p>P} log(1 - (1-p^(-eta))^2/(p-1)^2) ~ -[E1(L) - 2 E1((1+eta)L) + E1((1+2 eta)L)],  L = log P,
      from the prime number theorem. The tail is below 1/(P-1) = 5e-8 in absolute value.
  Series at a = 0: with e = 2a,
      -2 e^2 zeta(1-e) zeta(1+e) = 2 (1 + sum_n (-1)^n g_n e^(n+1)/n!) (1 - sum_n g_n e^(n+1)/n!)   (g_n Stieltjes),
      log A(e) = -sum_k e^k sum_{m>=1} (1/m) c(2m,k) S(k,m),
      c(n,k) = [u^k] (1 - e^(-u))^n,   S(k,m) = sum_p (log p)^k (p-1)^(-2m),
      so C(a) = sum_j C_j a^j, j = -2, 0, 1, 2, ...  (C_{-2} = 1/2, C_{-1} = 0, C_0 = 4 V_0).
Midpoint arithmetic; not interval-certified.
"""
import math
from fractions import Fraction
import numpy as np
from mpmath import mp, mpf, zeta, e1, gammainc, stieltjes, exp, log, nstr

mp.dps = 30
P = 20_000_000
ORDER = 10          # powers of e = 2a kept in the series of e^2 C


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.float64)


PR = primes_upto(P); LP = np.log(PR); LOGP = math.log(P)


def log_A(eta):
    head = float(np.sum(np.log1p(-(-np.expm1(-eta * LP)) ** 2 / (PR - 1) ** 2)))
    tail = -(e1(LOGP) - 2 * e1((1 + eta) * LOGP) + e1((1 + 2 * eta) * LOGP)) if eta > 0 else mpf(0)
    return mpf(head) + tail, tail


def C_direct(a):
    a = mpf(a); la, tail = log_A(float(2 * a))
    return -2 * zeta(1 - 2 * a) * zeta(1 + 2 * a) * exp(la), tail


def mul(x, y):
    z = [mpf(0)] * (ORDER + 1)
    for i, xi in enumerate(x):
        for j, yj in enumerate(y):
            if i + j <= ORDER: z[i + j] += xi * yj
    return z


def series():
    # c(n,k) = [u^k](1 - e^(-u))^n = sum_i binom(n,i) (-1)^i (-i)^k / k!
    def c(n, k):
        return sum(Fraction(math.comb(n, i) * (-1) ** i * (-i) ** k, math.factorial(k)) for i in range(n + 1))
    def S(k, m):
        head = np.sum((LP.astype(np.longdouble)) ** k / (PR.astype(np.longdouble) - 1) ** (2 * m))
        tail = gammainc(k, LOGP) + 2 * gammainc(k, 2 * LOGP) / 2 ** k if m == 1 else mpf(0)   # int_P^inf log^(k-1) x (x-1)^(-2) dx
        return mpf(float(head)) + mpf(float(head - np.longdouble(float(head)))) + tail
    la = [mpf(0)] * (ORDER + 1)
    for k in range(2, ORDER + 1):
        for m in range(1, k // 2 + 1):
            ck = c(2 * m, k)
            if ck: la[k] -= mpf(ck.numerator) / ck.denominator / m * S(k, m)
    # exp of the series la
    A = [mpf(1)] + [mpf(0)] * ORDER; term = [mpf(1)] + [mpf(0)] * ORDER
    for n in range(1, ORDER // 2 + 1):
        term = [t / n for t in mul(term, la)]; A = [x + y for x, y in zip(A, term)]
    up = [mpf(1)] + [(-1) ** n * stieltjes(n) / math.factorial(n) for n in range(ORDER)]      # e zeta(1+e)
    dn = [mpf(1)] + [-stieltjes(n) / math.factorial(n) for n in range(ORDER)]                # -e zeta(1-e)
    g = [2 * x for x in mul(mul(up, dn), A)]                                                # e^2 C
    return {k - 2: g[k] * mpf(2) ** (k - 2) for k in range(ORDER + 1)}                         # powers of a


if __name__ == '__main__':
    co = series()
    print('series C(a) = sum_j C_j a^j')
    for j in sorted(co): print(f'  C_{j} = {nstr(co[j], 17)}')
    print('  4 V_0 =', 4 * -0.786575535662477614)
    ev = lambda a: sum(co[j] * mpf(a) ** j for j in co)
    print('a, C(a) direct, tail of log A, series - direct (relative)')
    for a in ['0.002', '0.005', '0.01', '0.02', '0.03', '0.04', '0.05', '0.1', '0.15', '0.25', '0.4', '0.5']:
        d, tail = C_direct(a)
        print(f'  {a}  {nstr(d, 15)}  {nstr(tail, 3)}  {nstr((ev(a) - d) / d, 3)}')
