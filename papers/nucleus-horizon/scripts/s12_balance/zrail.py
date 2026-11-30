"""Spectral zeta function of the A-rail, Z_a(s) = sum t_n^(-s) over the positive zeros of A_a(t) = Re xi(1/2+a+it):
finite part at s = -1 split as (archimedean) + (prime, linear in Lambda) + (interference of the two arms).
Z_a(s) = (sin(pi s/2)/pi) int_0^inf y^(-s) L'(y) dy,  L(y) = log A_a(iy) = log gam(h+y) + log zeta(h+y) + log(1 + R(y)) - log 2,
h = 1/2 + a, gam(s) = (s(s-1)/2) pi^(-s/2) Gamma(s/2), R(y) = xi(h-y)/xi(h+y) = xi(1-h+y)/xi(h+y).   Usage: zrail.py a [a ...]"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from mpmath import mp, mpf, zeta, gamma, digamma, pi, log, quad, primezeta, nstr, diff, inf, findroot, arg, loggamma, im, re, mpc
mp.dps = 80
def xi(s):
    if s == 1 or s == 0: return mpf(1)/2
    return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def lamxi(s):
    if s == 1: return 1 + mp.euler/2 - log(4*pi)/2
    if s == 0: return -(1 + mp.euler/2 - log(4*pi)/2)
    return 1/s + 1/(s-1) - log(pi)/2 + digamma(s/2)/2 + zeta(s, derivative=1)/zeta(s)
out = {}
for astr in sys.argv[1:]:
    a = mpf(astr); h = mpf(1)/2 + a
    c1 = (3 + h)/2; c2 = mpf(5)/6 - 3*h/2 - h*h/4
    gp = lambda y: 1/(h+y) + 1/(h+y-1) - log(pi)/2 + digamma((h+y)/2)/2          # d/dy log gam(h+y)
    asg = lambda y: log(y/(2*pi))/2 + c1/y + c2/y**2
    pts1 = [1, 2, 4, 8, 16, 32, 64, 128]; v0 = 1/mpf(128)**0.5
    tail = lambda f: quad(lambda v: 2*v**(-5)*f(v**(-2)), [0, v0/2, v0], method="gauss-legendre")      # int_128^inf y f(y) dy
    Mg = quad(lambda y: y*gp(y), [0, mpf(1)/4, mpf(1)/2, mpf(3)/4, 1], method="gauss-legendre") + quad(lambda y: y*(gp(y) - asg(y)), pts1, method="gauss-legendre") + tail(lambda y: gp(y) - asg(y)) \
         + (mpf(1)/4 + log(2*pi)/2)/2 - c1
    # prime part: -int y zeta'/zeta(h+y) dy = int log zeta(h+y) dy
    Pint = quad(lambda y: log(zeta(h + y)), [0, mpf(1)/4, 1, 2, 4, 8, 16, 32, 64, 120])
    P = Pint/pi
    # interference part
    R = lambda y: xi(1 - h + y)/xi(h + y)
    fp = lambda y: (lamxi(1 - h + y) - lamxi(h + y))*R(y)/(1 + R(y))                # d/dy log(1+R)
    c = (2*pi)**a
    if a == 2: terms = []                       # (p, d): d*y^(-p) in f'
    elif a == 1: terms = [(mpf(2), -c)]
    elif a == mpf(1)/2: terms = [(mpf(3)/2, -c/2), (mpf(2), c*c/2)]
    else: raise ValueError('asymptotic terms coded for a = 1/2, 1, 2')
    asr = lambda y: sum(d_*y**(-p) for p, d_ in terms)
    MR = quad(lambda y: y*fp(y), [0, mpf(1)/4, mpf(1)/2, mpf(3)/4, 1], method="gauss-legendre") + quad(lambda y: y*(fp(y) - asr(y)), pts1, method="gauss-legendre") + tail(lambda y: fp(y) - asr(y)) \
         + sum(d_/(p - 2) for p, d_ in terms if p != 2)
    Arch = -Mg/pi; I = -MR/pi
    res_total = -(c2 + sum(d_ for p, d_ in terms if p == 2))/pi
    v = sum(primezeta(r*(1 + 2*a))/r**2 for r in range(1, 80))/(2*pi**2)
    # linear prime sum written as a sum (check of the integral): (1/pi) sum_{p,r} 1/(r^2 p^(r h) log p) -- via primes up to 10^6 for a >= 1
    out['a=' + astr] = dict(archimedean=nstr(Arch, 25), prime_linear_P_a=nstr(P, 25), interference_I_a=nstr(I, 25), FP_Z_minus1=nstr(Arch + P + I, 25),
                            residue_at_minus1=nstr(res_total, 25), residue_arch_part=nstr(-c2/pi, 25),
                            v_a=nstr(v, 25), jitter_J_a=nstr(mpf(1)/12 + v, 25), half_v=nstr(v/2, 20),
                            check_tail_y2=[nstr(y*y*(gp(y) - asg(y)), 6) for y in (mpf(10)**3, mpf(10)**5)],
                            check_tail_R=[nstr(y**2.5*(fp(y) - asr(y)), 6) for y in (mpf(10)**3, mpf(10)**5)])
    print(json.dumps(out['a=' + astr], indent=1)); sys.stdout.flush()
json.dump(out, open(_P('out/zrail_%s.json' % '_'.join(sys.argv[1:])), 'w'), indent=1)
