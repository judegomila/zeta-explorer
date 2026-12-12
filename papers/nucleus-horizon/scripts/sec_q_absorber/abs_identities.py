"""Exact statements about the absorption of the two-rail system read off the real axis.
S_b(z) = Xi(z - i b)/Xi(z + i b), Xi(z) = xi(1/2 + i z).   Absorption A_{b,c}(t) = 1 - |S_b(t + i c)|^2.
All checks at 40 digits; writes data/sec_q_absorber/identities.json.   Usage: abs_identities.py"""
import os, json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, exp, quad, diff, zetazero, re, im, conj, fabs, sqrt, euler
mp.dps = 40
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True)
half = mpf(1)/2
def xi(s):
    if s == 1 or s == 0: return mpf(1)/2
    return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def Xi(z): return xi(half+1j*z)
def S(b, z): return Xi(z-1j*b)/Xi(z+1j*b)
def absS2(b, c, t): return fabs(xi(half+c-b+1j*t))**2/fabs(xi(half+c+b+1j*t))**2
def Lx(s): return diff(xi, s)/xi(s)
def tau(u, t): return 2*re(Lx(half+u+1j*t))
out = {}
pts = [(mpf('0.25'), mpf('0.25'), mpf('20')), (mpf('0.1'), mpf('0.4'), mpf('33.3')), (mpf('0.5'), mpf('0.2'), mpf('101.7')), (mpf('0.25'), mpf('1.5'), mpf('7.1'))]
# (1) modulus formula  |S_b(t+ic)|^2 = |xi(1/2+c-b+it)|^2/|xi(1/2+c+b+it)|^2 ; unitarity at c=0 ; symmetry b<->c
r = []
for b, c, t in pts:
    lhs = fabs(S(b, mpc(t, c)))**2
    r.append(dict(b=float(b), c=float(c), t=float(t), absS2=float(lhs), resid_modulus=float(fabs(lhs-absS2(b, c, t))),
                  resid_sym=float(fabs(lhs-fabs(S(c, mpc(t, b)))**2)), resid_unitary_c0=float(fabs(fabs(S(b, mpc(t, 0)))-1))))
    print('(1) b=%s c=%s t=%s |S|^2=%.12f  modulus %.1e  b<->c %.1e  |S_b(t)|-1 %.1e' % (b, c, t, lhs, r[-1]['resid_modulus'], r[-1]['resid_sym'], r[-1]['resid_unitary_c0']))
out['modulus'] = r
# (2) Beer-Lambert form: -log|S_b(t+ic)|^2 = int_{c-b}^{c+b} tau_u(t) du   (optical depth = time delay integrated over the thickness)
r = []
for b, c, t in pts:
    od = quad(lambda u: tau(u, t), [c-b, c, c+b]); lhs = -log(absS2(b, c, t))
    r.append(dict(b=float(b), c=float(c), t=float(t), optical_depth=float(lhs), resid=float(fabs(od-lhs)))); print('(2) optical depth %.12f resid %.1e' % (lhs, r[-1]['resid']))
out['beer_lambert'] = r
# (3) zeros: |S|^2 = prod over zeros ((t-g)^2+(c-b)^2)/((t-g)^2+(c+b)^2) (both signs of g), N zeros + tail estimate
N = 400; g = [im(zetazero(n)) for n in range(1, N+1)]
r = []
for b, c, t in pts[:3]:
    lp = mpf(0)
    for x in g:
        for sg in (1, -1): lp += log(((t-sg*x)**2+(c-b)**2)/((t-sg*x)**2+(c+b)**2))
    G = (g[-1]+im(zetazero(N+1)))/2
    tail = -4*b*c*quad(lambda x: log(x/(2*pi))/(2*pi)*(1/(x-t)**2+1/(x+t)**2), [G, 10*G, mp.inf])
    ex = log(absS2(b, c, t)); r.append(dict(b=float(b), c=float(c), t=float(t), log_exact=float(ex), log_400zeros=float(lp), with_tail=float(lp+tail)))
    print('(3) log|S|^2 exact %.10f  400 zeros %.10f  + smooth tail %.10f' % (ex, lp, lp+tail))
out['product_over_zeros'] = r
# (4) perfect absorption at the zeros on the diagonal c=b: S_a(g_n + i a) = Xi(g_n)/Xi(g_n+2ia) = 0
r = []
for a in [mpf('0.1'), mpf('0.25'), mpf('0.5')]:
    for n in (1, 2, 30):
        gn = im(zetazero(n)); v = fabs(S(a, mpc(gn, a))); r.append((float(a), n, float(v))); print('(4) a=%s zero %d |S_a(g+ia)| = %.2e' % (a, n, v))
out['zeros_of_S_on_diagonal'] = r
# (5) first-order (Cayley) form: U_lam = (1+i lam R)/(1-i lam R), R = -Xi'/Xi ; at t+ia: R = i conj(L), L = xi'/xi(1/2+a+it)
#     A^(lam) = 1-|U_lam(t+ia)|^2 = 4 lam Re L /|1+lam L|^2 ;  S_b(z) = U_b(z)(1+O(b^3))
r = []
a, t = mpf('0.25'), mpf('20')
z = mpc(t, a); R = -diff(Xi, z)/Xi(z); L = Lx(half+a+1j*t)
print('(5) R - i conj(L) =', float(fabs(R-1j*conj(L))))
for lam in [mpf('0.3'), mpf('1.0')]:
    U = (1+1j*lam*R)/(1-1j*lam*R); A1 = 1-fabs(U)**2; A2 = 4*lam*re(L)/fabs(1+lam*L)**2
    r.append((float(lam), float(A1), float(fabs(A1-A2)))); print('    lam=%s A=%.12f resid %.1e' % (lam, A1, fabs(A1-A2)))
sc = []
for b in [mpf('0.1'), mpf('0.05'), mpf('0.025')]:
    U = (1+1j*b*R)/(1-1j*b*R); d = fabs(S(b, z)-U); sc.append((float(b), float(d), float(d/b**3))); print('    |S_b - U_b| = %.3e   /b^3 = %.5f' % (d, d/b**3))
out['cayley'] = dict(resid_R=float(fabs(R-1j*conj(L))), A=r, cubic=sc)
# (6) gamma factor: |S_b(t+ic)|^2 = H(t) |zeta(s1)/zeta(s2)|^2, H = |G(s1)/G(s2)|^2, G(s)=s(s-1)/2 pi^(-s/2) Gamma(s/2);  H (t/2pi)^(2b) - 1 = O(t^-2)
def Gf(s): return s*(s-1)/2*pi**(-s/2)*gamma(s/2)
r = []
fst = lambda x: x**3/12+3*x**2/4-5*x/6   # Stirling: H (t/2pi)^(2b) = 1 - 2[f(s2)-f(s1)]/t^2 + O(t^-4)
for b, c in [(mpf('0.25'), mpf('0.25')), (mpf('0.25'), mpf('1.0')), (mpf('0.5'), mpf('0.5')), (mpf('0.1'), mpf('0.4')), (mpf('0.7'), mpf('0.3'))]:
    print('    predicted coefficient', float(-2*(fst(half+c+b)-fst(half+c-b))))
    for t in [mpf(10), mpf(100), mpf(1000), mpf(10000)]:
        H = fabs(Gf(half+c-b+1j*t)/Gf(half+c+b+1j*t))**2; e = H*(t/(2*pi))**(2*b)-1
        r.append((float(b), float(c), float(t), float(e), float(e*t*t))); print('(6) b=%s c=%s t=%s H(t/2pi)^(2b)-1 = %.3e   x t^2 = %.5f' % (b, c, t, e, e*t*t))
out['gamma_factor'] = r
# (7) values at t = 0 (low-frequency limit of the absorption): A(0) = 1 - xi(1/2+c-b)^2/xi(1/2+c+b)^2
r = []
for a in [mpf('0.05'), mpf('0.1'), mpf('0.25'), mpf('0.5'), mpf(1), mpf(2), mpf(5)]:
    A0 = 1-xi(half)**2/xi(half+2*a)**2; r.append((float(a), float(A0))); print('(7) a=%s A_a(0) = %.10f' % (a, A0))
out['A_at_zero'] = r; out['xi_half'] = float(xi(half))
# (8) Euler products for the mean of X = |zeta(s1)/zeta(s2)|^2 : M2 = prod_p [1+(1-p^-2b)^2/(p^(2 s1)-1)], and diagonal constants
from sympy import primerange
P = list(primerange(2, 2000000))
def M2(b, c):
    s1 = 0.5+c-b; r_ = mpf(1)
    for p in P: r_ *= 1+(1-mpf(p)**(-2*b))**2/(mpf(p)**(2*s1)-1)
    return r_
import math
def M2f(b, c):
    s1 = 0.5+c-b; return math.exp(sum(math.log1p((1-p**(-2*b))**2/(p**(2*s1)-1)) for p in P))
def M4f(b, c, K=200):
    s1 = 0.5+c-b; tot = 0.0
    for p in P:
        y = p**(-2*b); q = p**(-2*s1); sm = 1.0; qk = 1.0
        for k in range(1, K):
            qk *= q
            if qk < 1e-18: break
            ck = (k+1)-2*y*k+y*y*(k-1); sm += ck*ck*qk
        tot += math.log(sm)
    return math.exp(tot)
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from abslib import diagonal_constants as G0G1
r = {}
for b, c in [(0.25, 1.0), (0.25, 0.75), (0.1, 1.0), (0.5, 1.5), (0.25, 2.0), (0.5, 1.0), (0.1, 0.6), (0.25, 0.5), (0.25, 0.35)]:
    m2 = M2f(b, c); m4 = M4f(b, c) if (c-b) > 0.26 else float('nan'); r['%g,%g' % (b, c)] = dict(M2=m2, M4=m4, rms=math.sqrt(m4-m2*m2) if m4 == m4 else None)
    print('(8) b=%g c=%g  M2=%.8f  M4=%.8f  rms of X = %s' % (b, c, m2, m4, r['%g,%g' % (b, c)]['rms']))
out['euler_means'] = r
r = {}
for a in [0.05, 0.1, 0.25, 0.5, 1.0]:
    g0, g1 = G0G1(a); r['%g' % a] = dict(G0=g0, g1=g1); print('(8d) diagonal a=%g  G0=%.8f  G1/G0=%.8f' % (a, g0, g1))
out['diagonal_constants'] = r; out['euler_gamma'] = float(euler)
json.dump(out, open(os.path.join(D, 'identities.json'), 'w'), indent=1)
