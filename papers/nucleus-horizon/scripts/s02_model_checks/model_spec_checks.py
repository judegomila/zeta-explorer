# Numerical checks of the identities of Section 2 (model specification) (mpmath, 30 digits).
import os
import json, random
from mpmath import mp, mpf, mpc, zeta, gamma, pi, exp, cos, sin, cosh, sinh, quad, diff, conj, re, im, sqrt, log, euler, stieltjes, inf, linspace, primepi
mp.dps = 30
out = {}
def xi(s):
    return mpf(1)/2*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
def Xi(z): return xi(mpf(1)/2 + 1j*z)
def dxi(s): return diff(xi, s)
def kappa(t):  # manuscript density, = Phi_deBruijn(t/4)
    s = mpf(0)
    for n in range(1, 8):
        s += (2*pi**2*n**4*exp(9*t/4) - 3*pi*n**2*exp(5*t/4))*exp(-pi*n**2*exp(t))
    return s
def psi(u): return 4*kappa(2*abs(u))
U = 6  # psi(6) ~ exp(-pi e^12): zero at working precision
def Aa(z, a): return quad(lambda u: psi(u)*cosh(a*u)*cos(z*u), linspace(0, U, 25))
def Ba(z, a): return quad(lambda u: psi(u)*sinh(a*u)*sin(z*u), linspace(0, U, 25))
def E(z, a): return Xi(z + 1j*a)
def Es(z, a): return conj(E(conj(z), a))
def K(w, z, a): return (conj(E(w, a))*E(z, a) - conj(Es(w, a))*Es(z, a))/(2j*pi*(conj(w) - z))

# 1 conventions: Xi(z+ia) = xi(1/2 + a - iz)
z = mpc('3.1', '0.7'); a = mpf('0.3')
out['c1_Ea_conventions'] = float(abs(Xi(z+1j*a) - xi(mpf(1)/2 + a - 1j*z))/abs(Xi(z+1j*a)))
# 2 Fourier representation Xi(z) = int_0^inf psi(u) cos(zu) du, psi(u)=4 kappa(2u)
out['c2_fourier_rep'] = float(abs(quad(lambda u: psi(u)*cos(z*u), linspace(0, U, 25)) - Xi(z))/abs(Xi(z)))
# 3 E_a = A_a - i B_a, E_a^# = A_a + i B_a
A_, B_ = Aa(z, a), Ba(z, a)
out['c3_E_eq_A_minus_iB'] = float(abs(A_ - 1j*B_ - E(z, a))/abs(E(z, a)))
out['c3_Esharp_eq_A_plus_iB'] = float(abs(A_ + 1j*B_ - Es(z, a))/abs(Es(z, a)))
# real axis: A = Re xi(1/2+a+it), B = Im xi(1/2+a+it)
t = mpf('17.3'); v = xi(mpf(1)/2 + a + 1j*t)
out['c3_A_is_Re_xi'] = float(abs(Aa(t, a) - re(v))/abs(v)); out['c3_B_is_Im_xi'] = float(abs(Ba(t, a) - im(v))/abs(v))
# 4 Wronskian form K = (A(z)B(wbar) - B(z)A(wbar))/(pi(wbar - z))
w = mpc('1.4', '0.45'); wb = conj(w)
Kd = K(w, z, a); Kw = (Aa(z, a)*Ba(wb, a) - Ba(z, a)*Aa(wb, a))/(pi*(wb - z))
out['c4_wronskian_form'] = float(abs(Kd - Kw)/abs(Kd))
# 5 P_h = (pi/h) K_h
def P(zz, ww, h): return (Xi(zz+1j*h)*Xi(conj(ww)-1j*h) - Xi(zz-1j*h)*Xi(conj(ww)+1j*h))/(2j*h*(conj(ww)-zz))
out['c5_P_eq_pi_over_h_K'] = float(abs(P(z, w, a) - pi/a*K(w, z, a))/abs(P(z, w, a)))
# 6 diagonal on the real axis: pi K_a(t,t) = |xi(s)|^2 Re xi'/xi(s), s = 1/2+a+it  (= W_a(t))
s = mpf(1)/2 + a + 1j*t
diag = (Aa(t, a)*diff(lambda x: Ba(x, a), t) - Ba(t, a)*diff(lambda x: Aa(x, a), t))/pi  # limit of Wronskian form
rhs = abs(xi(s))**2*re(dxi(s)/xi(s))/pi
out['c6_diagonal_is_Re_xi_prime_over_xi'] = float(abs(diag - rhs)/abs(rhs))
W = -im(diff(Xi, t + 1j*a)*conj(Xi(t + 1j*a)))
out['c6_W_eq_pi_K_diag'] = float(abs(W - pi*rhs)/abs(W))
# 7 packet identity
random.seed(1); worst = 0
for _ in range(20):
    x, y, g, d, aa = [mpf(random.uniform(0.1, 3)) for _ in range(5)]
    ww = mpc(x, y); Q = lambda q: (q - 1j*g)**2 - d**2
    worst = max(worst, abs(abs(Q(ww+aa))**2 - abs(Q(ww-aa))**2 - 8*aa*x*(x**2 + (y-g)**2 + aa**2 - d**2)))
out['c7_packet_identity_abs_err'] = float(worst)
# 8 shear: rank 2, eigenvalues +-mu of i*S, mu = sqrt(|p|^2|q|^2 - <p,q>^2), p = psi cosh(a u), q = psi sinh(a u)
for aa in ['0.25', '0.5']:
    aa = mpf(aa)
    pp = quad(lambda u: (psi(u)*cosh(aa*u))**2, linspace(0, U, 25)); qq = quad(lambda u: (psi(u)*sinh(aa*u))**2, linspace(0, U, 25))
    pq = quad(lambda u: psi(u)**2*cosh(aa*u)*sinh(aa*u), linspace(0, U, 25))
    out['c8_shear_mu_a=%s' % aa] = {'pp': float(pp), 'qq': float(qq), 'pq': float(pq), 'mu': float(sqrt(pp*qq - pq**2))}
# discretised check of the +-mu spectrum
import numpy as np
N = 400; us = np.linspace(0, 3, N); du = us[1]-us[0]; ps = np.array([float(psi(u)) for u in us]); aa = 0.5
S = np.outer(ps, ps)*np.sinh(aa*(us[None, :] - us[:, None]))*du
ev = np.sort(np.linalg.eigvals(1j*S).real)
out['c8_discrete_iS_eigs'] = {'min': float(ev[0]), 'max': float(ev[-1]), 'third_largest_abs': float(np.sort(np.abs(ev))[-3])}
# 9 strip-Poisson reconstruction and E_+ - E_- = W_h/h
def omega(r, a, h): return pi*r*sin(pi*h/a)*sinh(pi*r/a)/(a*h*(cosh(pi*r/a) + cos(pi*h/a))**2)
ab, h = mpf('0.5'), mpf('0.2')
for tt in ['14.134725', '20', '5']:
    tt = mpf(tt)
    Wf = lambda x, hh: -im(diff(Xi, x + 1j*hh)*conj(Xi(x + 1j*hh)))
    Pr = lambda x, y: (Wf(x, ab)/ab if x == y else re(P(mpc(x), mpc(y), ab)))
    rec = quad(lambda r: omega(r, ab, h)*Pr(tt-r, tt+r), linspace(0, 8, 33))
    Ep = quad(lambda r: omega(r, ab, h)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) + 2*Pr(tt-r, tt+r))/4, linspace(0, 8, 33)) if tt == 20 else None
    Em = quad(lambda r: omega(r, ab, h)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) - 2*Pr(tt-r, tt+r))/4, linspace(0, 8, 33)) if tt == 20 else None
    Wh = -im(diff(Xi, tt + 1j*h)*conj(Xi(tt + 1j*h)))
    out['c9_poisson_t=%s' % tt] = {'rel_err': float(abs(rec - Wh/h)/abs(Wh/h)), 'W_h_over_h': float(Wh/h)}
    if Ep is not None: out['c9_energies_t=20'] = {'E_plus': float(Ep), 'E_minus': float(Em), 'diff_minus_W_over_h_rel': float(abs(Ep-Em-Wh/h)/abs(Wh/h))}
out['c9_omega_moments'] = [float(quad(lambda r: omega(r, ab, h)*r**k, linspace(0, 20, 41))) for k in (0, 2)] + [float(ab**2-h**2)]
# 10 ladder transform: M(s) = -zeta'/(s(s-1)zeta) - 1/(s-1)^2 + (1+gamma)/(s-1); M(1) = 1+g+g^2+2g1
M = lambda s: -zeta(s, derivative=1)/(s*(s-1)*zeta(s)) - 1/(s-1)**2 + (1+euler)/(s-1)
out['c10_M_at_1'] = [str(M(1 + mpf(10)**-8))[:14], str(1 + euler + euler**2 + 2*stieltjes(1))[:14]]
from sympy import primerange
s0 = mpf(3); Nmax = 200000; acc = mpf(0)
for p in primerange(2, Nmax):
    lp = log(p); pk = p
    while pk < Nmax:
        acc += lp*mpf(pk)**(-s0); pk *= p
out['c10_rung_sum_vs_zeta'] = float(abs(acc + zeta(s0, derivative=1)/zeta(s0)))  # tail ~ N^-2
# residue of M at first zero: -1/(rho(rho-1))
from mpmath import zetazero
rho = zetazero(1); eps = mpf(10)**-10
out['c10_residue_first_zero'] = float(abs(eps*M(rho+eps) + 1/(rho*(rho-1))))
# 11 (D^2 - D) E = delta: E(tau) = (e^tau - 1)_+ : jump of E' at 0 is 1, and E''-E' = 0 for tau>0
out['c11_fundamental_solution'] = 'E\'(0+)-E\'(0-) = 1 ; (e^tau)\'\' - (e^tau)\' = 0 (exact)'
json.dump(out, open(os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's02_model_checks'), 'model_spec_checks.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
