"""Closed-form (quadrature) constants of the t-variable regularised rail sums.  mpmath, 36 digits.
For each a:
  v_a   = (1/(2 pi^2)) sum_n Lambda(n)^2 / (n^(1+2a) log^2 n) = (1/(2 pi^2)) sum_r P(r(1+2a))/r^2
  P_a   = (1/pi) int_{1/2+a}^inf log|zeta(x)| dx        ( = (1/pi) sum Lambda(n)/(n^(1/2+a) log^2 n) for a > 1/2 )
  L_pm(y) = log(1 +- q(y)),  q(y) = xi(1/2+y-a)/xi(1/2+y+a)   (real, 0<q<1 for y>0)
  Had_pm = Hadamard finite part of int_0^inf L_pm(y) dy  (powers Y^(1-ak) dropped, log Y dropped, unit of y = 1)
  c_pm   = coefficient of 1/y in L_pm  (non-zero only if a = 1/k)
  Q^HK = (Had - (gamma_E+1) c)/pi,  Q^zeta = (Had - c)/pi,  residue of the spectral zeta at s=-1 from this term: c/pi
  Smooth part: Sm^zeta = FP_{s=-1} int_0^inf t^(-s) theta_a'(t)/pi dt,  residue R_sm = E_Hur(a)/pi,  E_Hur = a^2/4+7a/4-1/48
               Sm^HK = Sm^zeta - gamma_E R_sm
Output: data/constants.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, sys
from mpmath import mp, mpf, mpc, quad, log, pi, zeta, gamma, loggamma, digamma, exp, euler, primezeta, bernpoly, re, im, inf, nstr, sqrt, sin, binomial
mp.dps = 38
def xi_reg(s):   # xi(s) = (s-1) zeta(s) Gamma(s/2+1) pi^(-s/2)
    if s == 1: return mpf(1)/2
    return (s - 1)*zeta(s)*gamma(s/2 + 1)*pi**(-s/2)
def lgam(s): return log(s) + log(s - 1) - log(2) - s/2*log(pi) + loggamma(s/2)
def q_of(a, y):
    if y > 60: return exp(lgam(mpf(1)/2 + y - a) - lgam(mpf(1)/2 + y + a))*(zeta(mpf(1)/2 + y - a)/zeta(mpf(1)/2 + y + a) if y < 140 else 1)
    return xi_reg(mpf(1)/2 + y - a)/xi_reg(mpf(1)/2 + y + a)
def pmul(p, q_, n):
    r = [mpf(0)]*(n + 1)
    for i, x in enumerate(p):
        if x == 0: continue
        for j, y in enumerate(q_):
            if i + j > n: break
            r[i + j] += x*y
    return r
def pexp(p, n):   # exp of series with p[0] = 0
    r = [mpf(1)] + [mpf(0)]*n
    for m in range(1, n + 1):
        r[m] = sum(k*p[k]*r[m - k] for k in range(1, m + 1))/m
    return r
def E_series(a, n):
    """log q_gamma(y) + a log(y/2pi) = sum_{m>=1} e_m y^-m (ζ-ratio = 1)"""
    e = [mpf(0)]*(n + 1)
    def addlog(c, sign):     # sign*log(1 + c/y)
        for m in range(1, n + 1): e[m] += sign*(-1)**(m + 1)*c**m/m
    sm, sp = mpf(1)/2 - a, mpf(1)/2 + a
    addlog(sm, 1); addlog(sm - 1, 1); addlog(sp, -1); addlog(sp - 1, -1)
    bm, bp = sm/2, sp/2
    for m in range(1, n + 1):
        e[m] += (-1)**(m + 1)*(bernpoly(m + 1, bm) - bernpoly(m + 1, bp))/(m*(m + 1))*mpf(2)**m
    return e
def tail_FP(a, Y0, sign, J=16):
    """Hadamard FP of int_{Y0}^inf log(1 + sign q) dy from the asymptotic series; returns (FP, c)"""
    e = E_series(a, J); tot = mpf(0); c = mpf(0); k = 1; tp = 2*pi
    while True:
        ck = (sign if k % 2 == 1 else -1)/mpf(k) if sign == 1 else -mpf(1)/k     # log(1+q)=sum (-1)^(k+1) q^k/k ; log(1-q) = -sum q^k/k
        if sign == 1: ck = (-1)**(k + 1)/mpf(k)
        ser = pexp([k*x for x in e], J); pref = ck*tp**(a*k); term = mpf(0)
        for j in range(J + 1):
            b = a*k + j; C = pref*ser[j]
            if abs(b - 1) < mpf(10)**(-30): c += C; term += -C*log(Y0)
            else: term += -C*Y0**(1 - b)/(1 - b)
        tot += term
        if k > 3 and abs(pref)*Y0**(1 - a*k) < mpf(10)**(-36): break
        k += 1
    return tot, c
def theta_p(a, t):
    s = mpc(mpf(1)/2 + a, t)
    v = digamma(s/2)/2 - log(pi)/2 + 1/s
    if a == mpf(1)/2: return re(v)            # Re 1/(it) = 0
    return re(v + 1/(s - 1))
out = {}
for a_s in sys.argv[1:] or ['0.25', '0.5', '1', '2']:
    a = mpf(a_s); sig = a + mpf(1)/2; d = {}
    d['v_a'] = sum(primezeta(r*(1 + 2*a))/mpf(r)**2 for r in range(1, 140))/(2*pi**2)
    pts = [sig] + [x for x in (1, 2, 4, 8, 16, 32, 64, 128) if x > sig]
    d['P_a'] = (quad(lambda x: log(abs(zeta(x))) if x != 1 else mpf(0), pts) + quad(lambda x: log(zeta(x)), [128, 256]))/pi
    if a > mpf(1)/2:
        d['log_zeta_sigma'] = log(zeta(sig))      # sum Lambda(n)/(n^sigma log n)
        d['primesum_log2'] = sum(quad(lambda x: primezeta(x), [r*sig, r*sig + 1, r*sig + 4, r*sig + 16, r*sig + 64, r*sig + 200])/mpf(r)**2 for r in range(1, 60))  # sum_{p,r} p^(-r sig)/(r^2 log p)
    if a == 0:
        EH = -mpf(1)/48
    Y0 = mpf(200)
    special = sorted(set([x for x in (a - mpf(1)/2, a + mpf(1)/2) if x > 0] + [mpf(x) for x in (0.5, 1, 2, 3, 5, 8, 12, 20, 30, 45, 60, 80, 100, 130, 165)]))
    pts = [mpf(0)] + special + [Y0]
    for nm, sgn in (('A', 1), ('B', -1)):
        head = quad(lambda y: log(1 + sgn*q_of(a, y)), pts)
        tl, c = tail_FP(a, Y0, sgn)
        tl2, c2 = tail_FP(a, mpf(300), sgn); head2 = head + quad(lambda y: log(1 + sgn*q_of(a, y)), [Y0, 250, 300])
        d[f'Had_{nm}'] = head + tl; d[f'Had_{nm}_check_Y0_300'] = head2 + tl2; d[f'c_{nm}'] = c
        d[f'Q_HK_{nm}'] = (head + tl - (euler + 1)*c)/pi; d[f'Q_zeta_{nm}'] = (head + tl - c)/pi
    EH = a*a/4 + 7*a/4 - mpf(1)/48; R = EH/pi; d['R_sm'] = R
    f = lambda t: t*(theta_p(a, t)/pi - log(t/(2*pi))/(2*pi) - R/t**2)
    # asymptotic series psi_gamma(sig+y) ~ (1/2) log(y/2pi) + sum_{m>=1} d_m y^-m ; theta_a'(t) = (1/2) log(t/2pi) + sum_{m even} d_m (-1)^(m/2) t^-m
    M = 40; g = [mpf(0)]*(M + 1); beta = sig/2
    for m in range(1, M + 1):
        g[m] = (-1)**(m + 1)*(sig**m + (sig - 1)**m)/m + (-1)**(m + 1)*bernpoly(m + 1, beta)*mpf(2)**m/(m*(m + 1))
    dm = [mpf(0), beta + mpf(3)/2] + [-(m)*g[m] for m in range(1, M)]
    d['check_d2_plus_EHur'] = dm[2] + EH          # theta' t^-2 coefficient is -d_2 = E_Hur
    T = mpf(200)
    tail = sum(dm[m]*(-1)**(m//2)/pi*T**(2 - m)/(m - 2) for m in range(4, M, 2))
    sm = quad(lambda t: t*theta_p(a, t)/pi, [0, mpf(1)/8, mpf(1)/4, mpf(1)/2, 1]) + quad(f, [1, 2, 4, 8, 16, 32, 64, 128, 200]) + tail \
         + (mpf(1)/4 + log(2*pi)/2)/(2*pi)
    d['Sm_zeta'] = sm; d['Sm_HK'] = sm - euler*R
    for nm in 'AB':
        d[f'Res_total_{nm}'] = R + d[f'c_{nm}']/pi
        d[f'D_t_HK_{nm}'] = d['P_a'] + d[f'Q_HK_{nm}']; d[f'D_t_zeta_{nm}'] = d['P_a'] + d[f'Q_zeta_{nm}']
        d[f'Vac_t_HK_{nm}'] = d['Sm_HK'] + d[f'D_t_HK_{nm}']; d[f'Vac_t_zeta_{nm}'] = d['Sm_zeta'] + d[f'D_t_zeta_{nm}']
    out[a_s] = {k: nstr(v, 34) for k, v in d.items()}
    print(a_s, json.dumps(out[a_s], indent=1), flush=True)
if len(sys.argv) == 1: json.dump(out, open(_P('../data/constants.json'), 'w'), indent=1)
