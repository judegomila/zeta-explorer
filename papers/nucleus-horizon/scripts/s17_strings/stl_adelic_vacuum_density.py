#!/usr/bin/env python
"""STRINGS_TWIN_LADDER checks, part 2: adelic amplitude against S_a; vacuum constants; level densities.
Run: python stl_adelic_vacuum_density.py -> stl_adelic_vacuum_density.json"""
import json, os, math
from fractions import Fraction
import numpy as np
from mpmath import mp, mpf, mpc, pi, exp, log, sqrt, gamma, zeta, beta, nstr, primezeta, li, diff, quad, inf, floor, bernpoly, besseli
mp.dps = 40
def moebius(n):
    r = 1; d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0: return 0
            r = -r
        d += 1
    return -r if n > 1 else r
OUT = {}
def rec(tag, **kw):
    OUT[tag] = {k: (nstr(v, 34) if not isinstance(v, (str, int, list, dict)) else v) for k, v in kw.items()}
    print(tag, OUT[tag], flush=True)
half = mpf(1) / 2
def zinf(s): return pi ** (-s / 2) * gamma(s / 2)
def xi(s): return s * (s - 1) / 2 * zinf(s) * zeta(s)
def chi(s): return zinf(1 - s) / zinf(s)
def Ginf(s): return zinf(s) / zinf(1 - s)
def Gp(p, s): return (1 - mpf(p) ** (s - 1)) / (1 - mpf(p) ** (-s))
def S(a, z): return xi(half - a - 1j * z) / xi(half + a - 1j * z)

# ---------- A1: local bridge ratios Theta^(v)_a(w) = zeta_v(1/2 + w - a)/zeta_v(1/2 + w + a); Gamma_v(s) = Theta^(v)_{1/2 - s}(0) ----------
def Th_inf(a, w): return zinf(half + w - a) / zinf(half + w + a)
def Th_p(p, a, w): return (1 - mpf(p) ** (-(half + w + a))) / (1 - mpf(p) ** (-(half + w - a)))
def Th_fin(a, w): return zeta(half + w - a) / zeta(half + w + a)
def Rat(a, w):
    sm, sp = half + w - a, half + w + a
    return sm * (sm - 1) / (sp * (sp - 1))
s = mpc('0.31', '7.7'); a_ = half - s
rec('A1_local_gamma_is_bridge_ratio_at_zero_energy',
    arch=abs(Ginf(s) - Th_inf(a_, 0)), p2=abs(Gp(2, s) - Th_p(2, a_, 0)), p101=abs(Gp(101, s) - Th_p(101, a_, 0)),
    fin_is_chi=abs(Th_fin(a_, 0) - chi(s)), rational_at_w0=abs(Rat(a_, 0) - 1),
    global_S_at_zero=abs(S(a_, 0) - 1))
# factorisation of the model S-matrix at generic (a, z): S_a(z) = Rat * Th_inf * Th_fin with w = -i z
a, z = mpf('0.3'), mpc('3.1', '0.7'); w = -1j * z
rec('A1_S_factorisation', S=S(a, z), err=abs(S(a, z) - Rat(a, w) * Th_inf(a, w) * Th_fin(a, w)))
# zero thickness on the critical line: Gamma_inf(1/2 + iE) = exp(2 i theta(E)); chi = its inverse
from mpmath import siegeltheta, expj
Ev = mpf('9.3')
rec('A1_zero_thickness_phase', err=abs(Ginf(half + 1j * Ev) - expj(2 * siegeltheta(Ev))), mod_Gp2=abs(Gp(2, half + 1j * Ev)),
    mod_Ginf=abs(Ginf(half + 1j * Ev)))

# ---------- A2: four-point amplitude in bridge variables ----------
res = {}
for (aa, bb) in [(mpf('0.3'), mpf('0.45')), (mpc('0.5', '3'), mpc('0.5', '-1')), (mpf('2.5'), mpf('-0.25'))]:
    cc = 1 - aa - bb
    Ainf_beta = beta(aa, bb) + beta(bb, cc) + beta(cc, aa)
    Ainf = Ginf(aa) * Ginf(bb) * Ginf(cc)
    thick = [half - q for q in (aa, bb, cc)]
    prod_arch = Th_inf(thick[0], 0) * Th_inf(thick[1], 0) * Th_inf(thick[2], 0)
    prod_fin = Th_fin(thick[0], 0) * Th_fin(thick[1], 0) * Th_fin(thick[2], 0)
    res[nstr(aa, 5) + ',' + nstr(bb, 5)] = {'A_inf': nstr(Ainf, 25), 'beta_sum_minus_gamma_product': nstr(abs(Ainf_beta - Ainf), 5),
        'A_inf_minus_arch_bridge_product': nstr(abs(Ainf - prod_arch), 5), 'A_inf_times_fin_bridge_product_minus_1': nstr(abs(Ainf * prod_fin - 1), 5),
        'sum_thickness_minus_half': nstr(abs(sum(thick) - half), 5)}
OUT['A2_four_point_in_bridge_variables'] = res; print('A2', res, flush=True)

# ---------- A3: S_a as an Euler product of local phases for a > 1/2 (real z): convergence check ----------
N = 2_000_000
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]
a, t = 1.5, 3.1
sp, sm = 0.5 + a + 1j * t, 0.5 + a - 1j * t           # S_a(t) = xi(sp)/xi(sm)  (using xi(1-s) = xi(s))
lp = np.log(primes.astype(np.float64))
loc = (1 - np.exp(-sm * lp)) / (1 - np.exp(-sp * lp))  # zeta_p(sp)/zeta_p(sm), modulus 1
prod_fin = complex(np.prod(loc))
arch = complex(zinf(mpc(sp)) / zinf(mpc(sm))); rat = sp * (sp - 1) / (sm * (sm - 1))
Sex = complex(xi(mpc(sp)) / xi(mpc(sm)))
rec('A3_S_euler_product_a_1p5', S_exact=str(Sex), product=str(rat * arch * prod_fin), err=abs(Sex - rat * arch * prod_fin),
    max_dev_local_modulus=float(np.max(np.abs(np.abs(loc) - 1))), primes_below=N)

# ---------- V: vacuum constants (exact rationals) ----------
B2 = lambda x: x * x - x + Fraction(1, 6)
sum_int, sum_half = -B2(Fraction(0)) / 2, -B2(Fraction(1, 2)) / 2          # zeta(-1), zeta_H(-1,1/2)
V = {'ladder_sum_integer': str(sum_int), 'ladder_sum_half_shifted': str(sum_half), 'sum_of_both': str(sum_int + sum_half),
     'check_mp_zeta(-1)': nstr(zeta(-1), 20), 'check_mp_hurwitz(-1,1/2)': nstr(zeta(-1, half), 20), 'check_2^s zeta(s) at -1': nstr(zeta(-1) / 2, 20)}
zp = {'boson_integer': sum_int / 2, 'boson_half': sum_half / 2, 'fermion_NS(half)': -sum_half / 2, 'fermion_R(integer)': -sum_int / 2}
V['zero_point_per_field'] = {k: str(v) for k, v in zp.items()}
combos = {'boson_int + boson_half (twin rails, both Bose)': zp['boson_integer'] + zp['boson_half'],
          'boson_int + fermion_NS (superstring NS, per transverse dim)': zp['boson_integer'] + zp['fermion_NS(half)'],
          'boson_int + fermion_R (superstring R)': zp['boson_integer'] + zp['fermion_R(integer)'],
          'bosonic string (24 x boson_int)': 24 * zp['boson_integer'],
          'NS superstring (8 x)': 8 * (zp['boson_integer'] + zp['fermion_NS(half)']),
          'twin Bose rails x 8': 8 * (zp['boson_integer'] + zp['boson_half']),
          'twin Bose rails x 24': 24 * (zp['boson_integer'] + zp['boson_half']),
          'twin Bose rails x 48': 48 * (zp['boson_integer'] + zp['boson_half']),
          'c=2 check: h_twist - c/24 = 1/16 - 2/24': Fraction(1, 16) - Fraction(2, 24)}
V['combinations'] = {k: str(v) for k, v in combos.items()}
# cutoff check, no zeta regularisation: sum_k (k/2) f(eps k/2) over the union ladder (step 1/2), f = exp(-x) and exp(-x^2)
def fin_part(g, C, eps):  # sum - C/eps^2
    tot = mpf(0); k = 1
    while True:
        xk = mpf(k) / 2
        term = xk * g(eps * xk); tot += term
        if k > 10 and term < mpf(10) ** (-45): break
        k += 1
    return tot - C / eps ** 2
eps = mpf('0.01')
V['cutoff_union_ladder_finite_part'] = {'exp(-x)': nstr(fin_part(lambda x: exp(-x), mpf(2), eps), 15),     # int_0^inf x e^-x dx * 2 (density 2 per unit)
                                         'exp(-x^2)': nstr(fin_part(lambda x: exp(-x * x), mpf(1), eps), 15), 'limit': '-1/24'}
OUT['V_vacuum'] = V; print('V', json.dumps(V, indent=1), flush=True)

# ---------- D: level densities ----------
D = {}
# primon gas: N(E) = #{n : log n <= E} = floor(e^E) (exact); single-particle count pi(e^E) against e^E/E and li
cs = np.cumsum(sieve)
rows = []
for Ee in [5, 8, 10, 12, 14]:
    X = math.exp(Ee); n_states = int(math.floor(X)); n_primes = int(cs[int(X)])
    rows.append({'E': Ee, 'states_floor_eE': n_states, 'states/e^E': n_states / X, 'primes_pi(e^E)': n_primes,
                 'pi * E / e^E': n_primes * Ee / X, 'pi / li(e^E)': n_primes / float(li(X))})
D['primon_counts'] = rows
# single-particle partition function P(beta) = sum_p p^-beta ~ -log(beta-1) + C,  C = sum_{k>=2} mu(k) log zeta(k)/k
C = sum(moebius(k) * log(zeta(k)) / k for k in range(2, 200))
D['prime_zeta_log_singularity'] = {'C': nstr(C, 25), 'rows': [[nstr(v, 3), nstr(primezeta(1 + v) + log(v), 20), nstr(primezeta(1 + v) + log(v) - C, 5)] for v in [mpf('1e-2'), mpf('1e-4'), mpf('1e-8')]]}
D['pole_of_zeta'] = [[nstr(v, 3), nstr(v * zeta(1 + v), 20), nstr(v * (-diff(zeta, 1 + v) / zeta(1 + v)), 20)] for v in [mpf('1e-1'), mpf('1e-2'), mpf('1e-4')]]
# bosonic string: d(N) from the recurrence N d(N) = 24 sum sigma(k) d(N-k)
NMAX = 3000
sig = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for m in range(d, NMAX + 1, d): sig[m] += d
dN = [1] + [0] * NMAX
for n in range(1, NMAX + 1):
    dN[n] = 24 * sum(sig[k] * dN[n - k] for k in range(1, n + 1)) // n
rows = []
for n in [10, 100, 1000, 3000]:
    Evar = 8 * pi * sqrt(n)                      # E = beta_H M with beta_H = 4 pi sqrt(alpha'), alpha' M^2 = 4 N
    lcl = 2 * log(mpf(dN[n]))                    # log of closed-string degeneracy d(N)^2
    asym = log(mpf(1) / 2) - mpf(27) / 2 * log(n) + Evar
    rho_ratio = (8 * pi / Evar) ** 25 / Evar     # asymptotic closed-string density per unit E divided by e^E
    rows.append({'N': n, 'E=8pi sqrt N': nstr(Evar, 12), 'log d(N)^2': nstr(lcl, 15), 'log d(N)^2 / E': nstr(lcl / Evar, 10),
                 'log d^2 - asymptotic': nstr(lcl - asym, 8), 'asymptotic rho_closed(E)/e^E': nstr(rho_ratio, 6),
                 'exact d^2 (dN/dE) / e^E': nstr(mpf(dN[n]) ** 2 * (Evar / (32 * pi ** 2)) / exp(Evar), 6)})
D['string_vs_primon'] = rows
D['d_first'] = dN[:6]
# inverse Laplace: a simple pole 1/(beta - 1) <-> rho = e^E ; -log(beta - 1) <-> rho_1 = e^E / E   (checked by forward transform)
v = mpf('0.01')
D['laplace_checks'] = {'int_1^inf e^(-vE)/E dE + log v + gamma (-> 0 as v -> 0)': nstr(quad(lambda x: exp(-v * x) / x, [1, 10, 100, 1000, inf]) + log(v) + mp.euler, 8)}
OUT['D_density'] = D; print('D', json.dumps(D, indent=1), flush=True)
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's17_strings', 'stl_adelic_vacuum_density.json'), 'w'), indent=1)
print('done')
