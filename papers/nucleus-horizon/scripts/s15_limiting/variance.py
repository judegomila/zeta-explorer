#!/usr/bin/env python
"""Second moments on the line Re s = 1/2 + a, as functions of the bridge thickness a > 0.
  M_log(a)  = sum_p sum_k p^(-k(1+2a))/k^2        mean square of |log zeta|            ~ -log(2a)
  M_zeta(a) = zeta(1+2a)                            mean square of |zeta|                ~ 1/(2a)
  D(a)      = sum_n Lambda(n)^2 n^(-1-2a)           mean square of |zeta'/zeta|          ~ 1/(4a^2)
  V(a)      = D(a)/2                                mean square of Re zeta'/zeta ; Var(tau_a) = 4 V(a)
Method 1 (exact rearrangement, absolutely convergent for s = 1+2a > 1):
  sum_n Lambda(n)^2 n^(-s) = sum_p log^2 p/(p^s-1) = sum_{K>=1} c(K) g(K s),  g = (log zeta)'',  c(K) = prod_{p|K} (1-p).
Method 2 (independent truncation): primes <= P summed directly, primes > P through the same formula for the
  P-rough zeta function zeta(s) prod_{p<=P}(1-p^(-s)).
Method 3 (a = 1 only): direct double-precision sum over primes <= 1e7.
Laurent expansion at a = 0: V(a) = 1/(8a^2) + V_0 + V_1 a + ...
Output: data/variance.json
"""
import os
import json, math, sys
import numpy as np
from mpmath import mp, mpf, zeta, log, diff, stieltjes, primezeta, nstr, pi, euler
from sympy import factorint, primerange

mp.dps = 45
S = lambda x, n=26: nstr(x, n)
OUT = {}


def g(s):                                   # (log zeta)''(s) = (zeta'/zeta)'(s)
    z = zeta(s); z1 = zeta(s, derivative=1); z2 = zeta(s, derivative=2)
    return z2 / z - (z1 / z) ** 2


def cK(K):
    c = 1
    for p in factorint(K):
        c *= (1 - p)
    return c


CK = {K: cK(K) for K in range(1, 400)}


def D1(s, tol=mpf(10) ** (-40)):
    tot = mpf(0); K = 1
    while True:
        if K * s > 60:                      # g(x) = sum Lambda(n) log n n^-x ; for large x use first terms directly
            x = K * s
            t = (log(2) ** 2) * mpf(2) ** (-x) + (log(3) ** 2) * mpf(3) ** (-x) + 2 * (log(2) ** 2) * mpf(4) ** (-x) \
                + (log(5) ** 2) * mpf(5) ** (-x) + (log(7) ** 2) * mpf(7) ** (-x) + 3 * (log(2) ** 2) * mpf(8) ** (-x)
        else:
            t = g(K * s)
        tot += CK[K] * t
        if K > 3 and abs(CK[K] * t) < tol and abs(t) * K < tol:
            break
        K += 1
        if K >= 399:
            break
    return tot, K


PR = [int(p) for p in primerange(2, 20000)]
LP = [log(mpf(p)) for p in PR]


def D2(s):
    """direct over p <= P, plus rough-zeta tail"""
    head = sum(lp * lp / (mpf(p) ** s - 1) for p, lp in zip(PR, LP))
    tail = mpf(0)
    for K in range(1, 12):
        x = K * s
        if x * math.log(PR[-1]) > 110:      # P^-x below 1e-47
            break
        sub = sum(lp * lp * (mpf(p) ** x) / (mpf(p) ** x - 1) ** 2 for p, lp in zip(PR, LP))
        tail += CK[K] * (g(x) - sub)
    return head + tail


grid = ['2', '1', '0.5', '0.25', '0.1', '0.05', '0.01']
rows = []
for a_ in grid:
    a = mpf(a_); s = 1 + 2 * a
    d1, Kmax = D1(s)
    d2 = D2(s)
    mlog = sum(primezeta(k * s) / k ** 2 for k in range(1, 200) if True)
    rows.append({'a': a_, 'beta_2 = 1+2a': S(s, 6), 'V(a)': S(d1 / 2), 'V method 2': S(d2 / 2),
                 'rel diff methods': S(abs(d1 - d2) / d1, 3), 'K terms': Kmax,
                 '4V = Var(tau_a)': S(2 * d1), '8 a^2 V': S(4 * a * a * d1, 20),
                 'V - 1/(8a^2)': S(d1 / 2 - 1 / (8 * a * a), 22),
                 'M_zeta = zeta(1+2a)': S(zeta(s)), '2a zeta(1+2a)': S(2 * a * zeta(s), 20),
                 'M_log': S(mlog), 'M_log + log(2a)': S(mlog + log(2 * a), 20)})
OUT['grid'] = rows

# method 3 at a = 1 (s = 3): double precision, primes <= 1e7
X = 10 ** 7
sv = np.ones(X + 1, dtype=bool); sv[:2] = False
for p in range(2, int(X ** 0.5) + 1):
    if sv[p]:
        sv[p * p::p] = False
pr = np.nonzero(sv)[0].astype(np.float64)
for a_ in (1.0, 0.5):
    s = 1 + 2 * a_
    val = float(np.sum(np.log(pr) ** 2 / (pr ** s - 1)))
    # tail: int_X^inf log x x^-s dx (prime number theorem density 1/log x)
    tail = X ** (1 - s) * (math.log(X) / (s - 1) + 1 / (s - 1) ** 2)
    OUT[f'method3_a={a_}'] = {'V direct primes<=1e7': val / 2, 'tail estimate added': tail / 2, 'V': (val + tail) / 2}

# Laurent expansion: D(1+u) = 1/u^2 + d0 + d1 u + d2 u^2 ...,  u = 2a
gam = [stieltjes(k) for k in range(6)]
# K = 1 term: g(1+u) - 1/u^2 = regular part = (log(u zeta(1+u)))''
h1 = lambda u: log(u * zeta(1 + u)) if u != 0 else mpf(0)
# use series from Stieltjes constants: log(u zeta(1+u)) = sum_{k>=1} L_k u^k ; L1 = gamma, L2 = -(gamma_1 + gamma^2/2), ...
vz = [mpf(1)] + [(-1) ** k * gam[k] / math.factorial(k) for k in range(5)]
L = [mpf(0)] * 6
for k in range(1, 6):
    sacc = k * vz[k]
    for j in range(1, k):
        sacc -= j * L[j] * vz[k - j]
    L[k] = sacc / k
reg1 = [(k + 2) * (k + 1) * L[k + 2] for k in range(4)]           # coefficients of u^k in g(1+u) - 1/u^2
# K >= 2 terms: c(K) g(K(1+u)) = c(K) sum_j g^(j)(K) K^j u^j / j!
dk = [mpf(0)] * 4
for K in range(2, 140):
    if K > 60:
        gj = [(log(2) ** (2 + j)) * (-1) ** j * mpf(2) ** (-K) + (log(3) ** (2 + j)) * (-1) ** j * mpf(3) ** (-K) for j in range(4)]
    else:
        gj = [diff(g, K, j) if j else g(K) for j in range(4)]
    for j in range(4):
        dk[j] += CK[K] * gj[j] * mpf(K) ** j / math.factorial(j)
dco = [reg1[j] + dk[j] for j in range(4)]
# V(a) = D(1+2a)/2 = 1/(8 a^2) + sum_j (dco[j]/2) 2^j a^j
Vco = [dco[j] * 2 ** j / 2 for j in range(4)]
OUT['laurent_V'] = {'form': 'V(a) = 1/(8 a^2) + V_0 + V_1 a + V_2 a^2 + V_3 a^3 + O(a^4)',
                    'V_j': [S(x, 30) for x in Vco],
                    'pole part of the K=1 term: -(gamma^2 + 2 gamma_1) = ': S(reg1[0], 30),
                    'K>=2 constant sum_{K>=2} c(K) g(K)': S(dk[0], 30)}
chk = []
for a_ in ('0.05', '0.01', '0.001'):
    a = mpf(a_)
    d1, _ = D1(1 + 2 * a)
    ser = 1 / (8 * a * a) + sum(Vco[j] * a ** j for j in range(4))
    chk.append({'a': a_, 'V direct': S(d1 / 2, 28), 'V series': S(ser, 28), 'diff': S(d1 / 2 - ser, 3)})
OUT['laurent_V_check'] = chk

# constants of the other two moments
Pc = sum(mpf(int(__import__('sympy').mobius(m))) / m * log(zeta(m)) for m in range(2, 200))   # P(1+u) = -log u + Pc + o(1)
Mlog0 = Pc + sum(primezeta(k) / k ** 2 for k in range(2, 200))
OUT['laurent_others'] = {
    'M_zeta(a) = 1/(2a) + gamma - 2 gamma_1 a + ...': {'gamma': S(gam[0], 30)},
    'M_log(a) = -log(2a) + m_0 + O(a)': {'prime-zeta constant sum_{m>=2} mu(m)/m log zeta(m)': S(Pc, 30), 'm_0': S(Mlog0, 30)},
}

# relative fluctuation of the time delay and the overlap parameter
tab = []
for a_ in ('1', '0.5', '0.25', '0.1', '0.05', '0.01'):
    a = mpf(a_); d1, _ = D1(1 + 2 * a); sd = mp.sqrt(2 * d1)
    row = {'a': a_, 'sd(tau) infinite-height = 2 sqrt V': S(sd, 12)}
    for t in ('1e4', '1e12', '1e22', '1e100'):
        Lg = log(mpf(t) / (2 * pi)); kap = a * Lg / pi
        sk = mp.sqrt((1 - mp.exp(-2 * a * Lg)) / (2 * a * a))        # sine-kernel comparison process (not zeta)
        row[f't={t}'] = {'kappa': S(kap, 6), '2 sqrt(V)/L': S(sd / Lg, 6), 'sine-kernel sd/L': S(sk / Lg, 6)}
    tab.append(row)
OUT['relative_fluctuation'] = tab

json.dump(OUT, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's15_limiting'), 'variance.json'), 'w'), indent=1)
print(json.dumps(OUT, indent=1))
