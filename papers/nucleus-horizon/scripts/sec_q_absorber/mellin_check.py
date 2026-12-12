"""Mellin transforms of Planck factor times absorption: the exact statements, checked at 30 digits.
(i)  optical (smooth) absorber A = 1-(t/2pi)^(-2b):  int t^(s-1) A n_beta dt = beta^-s Gamma(s)zeta(s) - (2pi)^(2b) beta^(2b-s) Gamma(s-2b) zeta(s-2b)
(ii) with a Dirichlet polynomial D_N(t) = sum_{n<=N} a_n n^(-s1-it), a_n = prod_{p|n}(1-p^-2b):
     int t^(s-1) (t/2pi)^(-2b) |D_N|^2 n_beta dt = (2pi)^(2b) beta^(2b-s) Gamma(s-2b) sum_{m,n} a_m a_n (mn)^-s1 zeta_H(s-2b, 1 - i log(n/m)/beta)
Usage: mellin_check.py -> data/sec_q_absorber/mellin.json"""
import os, json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, exp, quad, expm1, fabs, inf
mp.dps = 40
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True); out = {}
def nB(t, beta): return 1/expm1(beta*t)
r = []
for s, b, beta in [(mpf(4), mpf('0.25'), mpf(1)), (mpf('3.5'), mpf('0.5'), 2*pi), (mpc(3, 2), mpf('0.25'), mpf(1))]:
    lhs = quad(lambda t: t**(s-1)*(1-(t/(2*pi))**(-2*b))*nB(t, beta), [0, 1, 5, 20, 60, 200, inf])
    rhs = beta**(-s)*gamma(s)*zeta(s)-(2*pi)**(2*b)*beta**(2*b-s)*gamma(s-2*b)*zeta(s-2*b)
    r.append((str(s), float(b), float(beta), str(lhs), float(fabs(lhs-rhs)))); print('(i) s=%s b=%s beta=%s  value %s  resid %.1e' % (s, b, beta, mp.nstr(lhs, 15), fabs(lhs-rhs)))
out['optical'] = r
def a_n(n, b):
    v = mpf(1); p = 2; m = n
    while p <= m:
        if m % p == 0:
            v *= 1-mpf(p)**(-2*b)
            while m % p == 0: m //= p
        p += 1
    return v
r = []
for s, b, c, beta, N in [(mpf('3.5'), mpf('0.25'), mpf(1), mpf(1), 8), (mpf(4), mpf('0.25'), mpf('0.25'), 2*pi, 6)]:
    s1 = mpf(1)/2+c-b; an = [a_n(n, b) for n in range(1, N+1)]
    def D2(t): return fabs(sum(an[n-1]*mpf(n)**(-s1-1j*t) for n in range(1, N+1)))**2
    lhs = quad(lambda t: t**(s-1)*(t/(2*pi))**(-2*b)*D2(t)*nB(t, beta), [0, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, inf])
    w = s-2*b; rhs = 0
    for m in range(1, N+1):
        for n in range(1, N+1): rhs += an[m-1]*an[n-1]*mpf(m*n)**(-s1)*zeta(w, 1-1j*log(mpf(n)/m)/beta)
    rhs = (rhs*(2*pi)**(2*b)*beta**(2*b-s)*gamma(w)).real
    r.append((str(s), float(b), float(c), float(beta), N, str(lhs), float(fabs(lhs-rhs)))); print('(ii) s=%s b=%s c=%s beta=%s N=%d  value %s  resid %.1e' % (s, b, c, beta, N, mp.nstr(lhs, 15), fabs(lhs-rhs)))
out['dirichlet_polynomial'] = r
json.dump(out, open(os.path.join(D, 'mellin.json'), 'w'), indent=1)
