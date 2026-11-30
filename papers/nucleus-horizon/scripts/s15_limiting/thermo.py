#!/usr/bin/env python
"""Primon-gas thermodynamics at the limiting temperature beta = 1.
Bosons Z_B = zeta(beta); fermions Z_F = zeta(beta)/zeta(2 beta); Spector's supersymmetric gas Z_S = zeta(beta)^2/zeta(2 beta).
Laurent expansions in v = beta - 1 with exact coefficients from the Stieltjes constants, 30+ digits,
verified against direct evaluation; microcanonical counts; canonical fluctuations; continuation to beta < 1;
Mertens form of the constant; exactly solvable comparison spectra.
Output: data/thermo.json and a printed log.
"""
import os
import json, math, sys
import numpy as np
from mpmath import mp, mpf, zeta, log, exp, stieltjes, euler, pi, diff, findroot, nstr

mp.dps = 50
OUT = {}
ORD = 5  # coefficients up to v^ORD


def S(x, n=32):
    return nstr(x, n)


# ---------------- series helpers (lists of mpf, index = power of v) ----------------
def mul(a, b, n=ORD + 3):
    c = [mpf(0)] * n
    for i, x in enumerate(a[:n]):
        for j, y in enumerate(b[:n - i]):
            c[i + j] += x * y
    return c


def logser(a, n=ORD + 3):
    """log of series with a[0] = 1"""
    l = [mpf(0)] * n
    for k in range(1, n):
        s = k * a[k] if k < len(a) else mpf(0)
        for j in range(1, k):
            s -= j * l[j] * (a[k - j] if k - j < len(a) else 0)
        l[k] = s / k
    return l


def deriv(a):
    return [k * a[k] for k in range(1, len(a))] + [mpf(0)]


NS = ORD + 3
g = [stieltjes(k) for k in range(NS)]
OUT['stieltjes'] = {f'gamma_{k}': S(g[k]) for k in range(NS)}
# v zeta(1+v) = 1 + sum_{k>=0} (-1)^k gamma_k/k! v^(k+1)
vz = [mpf(1)] + [(-1) ** k * g[k] / math.factorial(k) for k in range(NS - 1)]
L = logser(vz)  # log(v zeta(1+v)) = sum L_k v^k ; log Z_B = -log v + that
# fermion correction: -log zeta(2 + 2v) = sum M_k v^k
Mz = [-diff(lambda x: log(zeta(2 + 2 * x)), 0, k) / math.factorial(k) if k else -log(zeta(2)) for k in range(NS)]


def thermo_coeffs(reg, npole):
    """log Z = -npole log v + sum reg_k v^k.  Returns coefficient lists for
    U = npole/v + sum u_k v^k ; VarE = npole/v^2 + sum w_k v^k ; C = beta^2 VarE ; S - (-npole log v) - npole/v ; F."""
    d1 = deriv(reg)
    u = [-x for x in d1]                      # U = npole/v - reg'
    w = deriv(d1)                             # (log Z)'' = npole/v^2 + reg''
    # C = (1+v)^2 (npole/v^2 + w) = npole/v^2 + 2 npole/v + npole + (1+v)^2 w
    cw = mul([mpf(1), mpf(2), mpf(1)], w)
    creg = [npole + cw[0]] + cw[1:]
    # S = log Z + beta U = -npole log v + reg + (1+v)(npole/v + u) = -npole log v + npole/v + npole + reg + (1+v) u
    su = mul([mpf(1), mpf(1)], u)
    sreg = [npole + reg[0] + su[0]] + [reg[k] + su[k] for k in range(1, NS)]
    return dict(logZ_reg=reg, U_reg=u, VarE_reg=w, C_reg=creg, S_reg=sreg)


gases = {
    'boson': (L, 1),
    'fermion': ([L[k] + Mz[k] for k in range(NS)], 1),
    'susy': ([2 * L[k] + Mz[k] for k in range(NS)], 2),
}
direct = {
    'boson': lambda b: log(zeta(b)),
    'fermion': lambda b: log(zeta(b)) - log(zeta(2 * b)),
    'susy': lambda b: 2 * log(zeta(b)) - log(zeta(2 * b)),
}
OUT['laurent'] = {}
for name, (reg, npole) in gases.items():
    c = thermo_coeffs(reg, npole)
    rec = {'pole_order_of_Z': npole, 'forms': {
        'logZ': f'-{npole} log v + sum_k logZ_reg[k] v^k',
        'U': f'{npole}/v + sum_k U_reg[k] v^k',
        'VarE': f'{npole}/v^2 + sum_k VarE_reg[k] v^k',
        'C': f'{npole}/v^2 + {2*npole}/v + sum_k C_reg[k] v^k',
        'S': f'-{npole} log v + {npole}/v + sum_k S_reg[k] v^k',
        'F': '-(log Z)/beta'}}
    for key, lst in c.items():
        rec[key] = [S(x) for x in lst[:ORD + 1 if key in ('logZ_reg',) else ORD]]
    # verification at v = 1e-2, 1e-3 with terms through v^(ORD-1): residual should be O(v^ORD)
    ver = {}
    for v in (mpf('0.01'), mpf('0.001')):
        b = 1 + v
        f = direct[name]
        lz = f(b); U = -diff(f, b); V2 = diff(f, b, 2)
        ser = lambda lst, n=ORD: sum(lst[k] * v ** k for k in range(n))
        r_lz = lz - (-npole * log(v) + ser(c['logZ_reg']))
        r_u = U - (npole / v + ser(c['U_reg']))
        r_c = b * b * V2 - (npole / v ** 2 + 2 * npole / v + ser(c['C_reg']))
        r_s = (lz + b * U) - (-npole * log(v) + npole / v + ser(c['S_reg']))
        ver[S(v, 4)] = {'logZ': S(r_lz, 3), 'U': S(r_u, 3), 'C': S(r_c, 3), 'S': S(r_s, 3),
                        'values': {'logZ': S(lz, 25), 'U': S(U, 25), 'S': S(lz + b * U, 25), 'C': S(b * b * V2, 25),
                                   'F': S(-lz / b, 25)}}
    rec['residual_direct_minus_series_through_v^%d' % (ORD - 1)] = ver
    OUT['laurent'][name] = rec

# closed forms of the first constants (IDENTITY checks)
g0, g1, g2 = g[0], g[1], g[2]
zl2 = diff(lambda x: log(zeta(x)), 2)      # zeta'/zeta(2)
cf = {
    'U_boson_const = -gamma': (-g0, -L[1]),
    'U_boson_lin = gamma^2 + 2 gamma_1': (g0 ** 2 + 2 * g1, -2 * L[2]),
    'U_boson_quad = -(gamma^3 + 3 gamma gamma_1 + (3/2) gamma_2)': (-(g0 ** 3 + 3 * g0 * g1 + mpf(3) / 2 * g2), -3 * L[3]),
    'C_boson_const = 1 - gamma^2 - 2 gamma_1': (1 - g0 ** 2 - 2 * g1, thermo_coeffs(L, 1)['C_reg'][0]),
    'S_boson_const = 1 - gamma': (1 - g0, thermo_coeffs(L, 1)['S_reg'][0]),
    'U_fermion_const = -gamma + 2 zeta\'(2)/zeta(2)': (-g0 + 2 * zl2, thermo_coeffs(gases['fermion'][0], 1)['U_reg'][0]),
    'U_susy_const = -2 gamma + 2 zeta\'(2)/zeta(2)': (-2 * g0 + 2 * zl2, thermo_coeffs(gases['susy'][0], 2)['U_reg'][0]),
    'logZ_fermion_const = -log zeta(2) = log(6/pi^2)': (log(6 / pi ** 2), gases['fermion'][0][0]),
}
OUT['closed_forms'] = {k: {'closed': S(a), 'series': S(b), 'diff': S(a - b, 3)} for k, (a, b) in cf.items()}
OUT['zeta_log_derivative_at_2'] = S(zl2)

# ---------------- canonical fluctuations: relative width of the energy distribution ----------------
fl = []
for v in ('1', '0.5', '0.1', '0.01', '0.001', '0.0001'):
    v = mpf(v); b = 1 + v
    U = -diff(direct['boson'], b); V2 = diff(direct['boson'], b, 2)
    fl.append({'v': S(v, 5), 'U': S(U, 20), 'sd_E': S(mp.sqrt(V2), 20), 'sd_over_U': S(mp.sqrt(V2) / U, 20),
               'P(n=1) = 1/zeta': S(1 / zeta(b), 12)})
OUT['canonical_fluctuation_boson'] = fl

# ---------------- microcanonical ----------------
mc = []
for E in (1, 2, 5, 10, 20, 40):
    N = int(mp.floor(exp(E)))
    mc.append({'E': E, 'N(E)=floor(e^E)': str(N), 'S=log N': S(log(N), 25), 'E - S': S(E - log(mpf(N)), 6),
               'bound e^-E': S(exp(-E), 6)})
OUT['microcanonical_boson'] = mc
# squarefree counts (fermion gas states): Q(x) ~ (6/pi^2) x
X = 10 ** 7
sq = np.ones(X + 1, dtype=bool); sq[0] = False
for p in range(2, int(X ** 0.5) + 1):
    sq[p * p::p * p] = False
cs = np.cumsum(sq)
OUT['microcanonical_fermion'] = [{'x': x, 'Q(x)': int(cs[x]), 'Q/x': cs[x] / x, '6/pi^2': 6 / math.pi ** 2,
                                  'S - E = log(Q/x)': math.log(cs[x] / x)} for x in (10 ** 3, 10 ** 5, 10 ** 7)]

# ---------------- continuation to beta < 1 ----------------
ct = []
for b in ('2', '1.5', '1.1', '0.9', '0.75', '0.6', '0.5', '0.4', '0.25', '0.1', '0', '-1', '-2.5'):
    b = mpf(b)
    z = zeta(b)
    lz = lambda x: log(abs(zeta(x)))
    U = -diff(lz, b); V2 = diff(lz, b, 2)
    try:
        zf = z / zeta(2 * b) if b != mpf('0.5') else mpf(0)
    except ZeroDivisionError:
        zf = mp.inf   # zeta(2 beta) = 0 at a trivial zero: pole of Z_F
    ct.append({'beta': S(b, 4), 'zeta': S(z, 20), 'U=-zeta\'/zeta': S(U, 20), '(log zeta)\'\'': S(V2, 20),
               'C=beta^2 (log zeta)\'\'': S(b * b * V2, 20), 'Z_F=zeta(b)/zeta(2b)': S(zf, 20),
               'Z_S=zeta^2/zeta(2b)': S(z * zf, 20)})
OUT['continuation'] = ct
# sign of (log|zeta|)'' on (0,1) and on (-2,0): scan
scan = {}
for lo, hi in ((mpf('0.001'), mpf('0.999')), (mpf('-1.999'), mpf('-0.001'))):
    xs = [lo + (hi - lo) * k / 400 for k in range(401)]
    vals = [diff(lambda x: log(abs(zeta(x))), x, 2) for x in xs]
    ch = [S((xs[k] + xs[k + 1]) / 2, 6) for k in range(400) if vals[k] * vals[k + 1] < 0]
    scan[f'({S(lo,4)},{S(hi,4)})'] = {'min': S(min(vals), 10), 'max': S(max(vals), 10), 'sign_changes_near': ch}
OUT['second_derivative_sign_scan'] = scan
half = mpf(1) / 2
OUT['beta_half'] = {
    'zeta(1/2)': S(zeta(half)),
    'U(1/2) = -zeta\'/zeta(1/2)': S(-diff(lambda x: log(abs(zeta(x))), half)),
    'closed form -(gamma + pi/2 + log(8 pi))/2': S(-(g0 + pi / 2 + log(8 * pi)) / 2),
    'U(0) = -log(2 pi)': S(-diff(lambda x: log(abs(zeta(x))), mpf(0))), 'minus log 2pi': S(-log(2 * pi)),
}
# U(beta) on (0,1): zero of U?  (U -> -inf at 1-, U(0) = -log 2pi < 0)
us = [(-diff(lambda x: log(abs(zeta(x))), mpf(k) / 100)) for k in range(1, 100)]
OUT['U_on_(0,1)'] = {'max': S(max(us), 15), 'at': S(mpf(us.index(max(us)) + 1) / 100, 4), 'all_negative': bool(max(us) < 0)}

# ---------------- the constant: three readings ----------------
# (i) zeta(1+v) = e^{gamma v}/v (1 + O(v^2)): a smooth gas with state density e^E on E >= -gamma
c2 = L[2]
OUT['constant'] = {
    'log(v zeta(1+v)) = gamma v + L2 v^2 + ...; L2 = -(gamma_1 + gamma^2/2)': S(c2),
    'e^-gamma (effective first state of the equivalent smooth spectrum, in units of n)': S(exp(-g0)),
    'gamma = 1 - int_1^inf {x}/x^2 dx': S(g0),
}
# (ii) Mertens: prod_{p<=x} (1-1/p)^-1 / (e^gamma log x) -> 1
Xm = 10 ** 8
sieve = np.ones(Xm + 1, dtype=bool); sieve[:2] = False
for p in range(2, int(Xm ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = False
primes = np.nonzero(sieve)[0].astype(np.float64)
lg = np.cumsum(-np.log1p(-1.0 / primes))
mer = []
for x in (10 ** 2, 10 ** 4, 10 ** 6, 10 ** 8):
    k = np.searchsorted(primes, x, side='right') - 1
    mer.append({'x': x, 'log Z_x(1) = -sum log(1-1/p)': float(lg[k]), 'log log x + gamma': math.log(math.log(x)) + float(g0),
                'difference': float(lg[k]) - math.log(math.log(x)) - float(g0)})
OUT['mertens_cutoff_at_beta_1'] = mer
# (iii) exactly solvable comparison spectra, all with Z ~ 1/(beta - beta_H): constant term of U - 1/(beta-beta_H)
bH = log(2)
toy_U = lambda b: 2 * exp(-b) / (1 - 2 * exp(-b))           # levels k = 0,1,2,.. with degeneracy 2^k
v = mpf('1e-12')
OUT['comparison_spectra'] = {
    'smooth density e^E on E>=0: Z = 1/v exactly': {'U - 1/v': '0', 'times beta_H': '0'},
    'levels k>=0, degeneracy 2^k: Z = 1/(1 - 2 e^-beta), beta_H = log 2': {
        'U - 1/v at v=1e-12': S(toy_U(bH + v) - 1 / v, 12), 'exact': '-1/2', 'times beta_H': S(-bH / 2, 20)},
    'integers n>=1 (primon gas), beta_H = 1': {'U - 1/v': S(-g0), 'times beta_H': S(-g0)},
    'squarefree integers (fermion primon gas)': {'U - 1/v': S(-g0 + 2 * zl2), 'times beta_H': S(-g0 + 2 * zl2)},
    'integers n>=1 with multiplicity d(n) (two bosonic copies), Z = zeta^2': {'U - 2/v': S(-2 * g0)},
}

json.dump(OUT, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's15_limiting'), 'thermo.json'), 'w'), indent=1)
print(json.dumps(OUT, indent=1))
