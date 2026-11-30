# HORIZON_MODEL items (1),(2): dilation-variable identities, IHO S-matrix, theta, prime/zero sums.
# mpmath 30 digits + numpy (first 10^6 zeros, double). Run: python hm_identities.py zeros1e6.npy
import json, sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
from mpmath import (mp, mpf, mpc, zeta, gamma, loggamma, pi, exp, log, cos, sin, cosh, sinh, atan, sqrt, diff, quad,
                    siegeltheta, psi, re, im, arg, euler, inf, conj, tanh)
mp.dps = 30
out = {}
ZF = sys.argv[1]
zs = np.load(ZF)

# ---- 1a. conjugation identity  e^{-tau/2}(D^2-D) e^{tau/2} f = f'' - f/4 = -(H^2+1/4) f,  H = -i d/dtau
f = lambda t: exp(-t**2/3)*cos(3*t + mpf(1)/7)
t0 = mpf('0.37')
g = lambda t: exp(t/2)*f(t)
lhs = exp(-t0/2)*(diff(g, t0, 2) - diff(g, t0, 1))
rhs = diff(f, t0, 2) - f(t0)/4
out['1a_conjugation_abs_err'] = float(abs(lhs - rhs))
# x^2 d^2/dx^2 = D^2 - D on F(x) = g(log x)
x0 = exp(t0); F = lambda x: g(log(x))
out['1a_x2d2_abs_err'] = float(abs(x0**2*diff(F, x0, 2) - (diff(g, t0, 2) - diff(g, t0, 1))))
# symbol: s(s-1) at s = 1/2 + iE equals -(E^2 + 1/4)
E = mpf('7.3'); s = mpf(1)/2 + 1j*E
out['1a_symbol_abs_err'] = float(abs(s*(s-1) + (E**2 + mpf(1)/4)))

# ---- 1b. explicit formula for the centred ramp sum G(X), zero side versus prime side
def sieve(n):
    b = np.ones(n+1, dtype=bool); b[:2] = False
    for i in range(2, int(n**0.5)+1):
        if b[i]: b[i*i::i] = False
    return np.nonzero(b)[0]
PR = sieve(10**6)
def G_prime(X):
    tot = 0.0
    for p in PR[PR <= X]:
        lp = np.log(p); q = p
        while q <= X:
            tot += lp*(X/q - 1.0); q *= p
    return tot - X*np.log(X) + (1 + float(euler))*X
def G_zero(X):
    L = np.log(X)
    zsum = np.sqrt(X)*np.sum(2*np.cos(zs*L)/(0.25 + zs**2))
    triv = sum(X**(-2.0*k)/(2*k*(2*k+1)) for k in range(1, 60))
    return zsum + np.log(2*np.pi) - triv
rows = []
for X in [20.5, 100.5, 1000.5, 10000.5, 100000.5, 999999.5]:
    gp, gz = G_prime(X), G_zero(X)
    tail = np.sqrt(X)*2*(np.log(zs[-1]/(2*np.pi))+1)/(2*np.pi*zs[-1])   # bound on omitted zeros
    rows.append({'X': X, 'G_primes': gp, 'G_zeros_1e6': gz, 'diff': gp-gz, 'tail_bound': tail, 'G_over_sqrtX': gp/np.sqrt(X)})
out['1b_explicit_formula'] = rows
out['1b_sum_1_over_quarter_plus_gamma2_all_zeros_exact'] = float(2 + euler - log(4*pi))   # sum over rho of 1/(rho(1-rho))
out['1b_sum_first_1e6'] = float(np.sum(2/(0.25 + zs**2)))

# ---- 1c. theta: exact split  theta(t) = (1/2) arg Gamma(1/2+it) - (t/2) log 2pi - pi/8 + (1/2) atan(e^{-pi t})
worst = 0; worstd = 0
for t in ['0.5', '3', '14.134725', '50', '1000.25']:
    t = mpf(t)
    th = siegeltheta(t)
    alt = im(loggamma(mpf(1)/2 + 1j*t))/2 - t/2*log(2*pi) - pi/8 + atan(exp(-pi*t))/2
    worst = max(worst, abs(th - alt))
    dth = diff(siegeltheta, t)
    dalt = re(psi(0, mpf(1)/2 + 1j*t))/2 - log(2*pi)/2 - pi/(4*cosh(pi*t))
    worstd = max(worstd, abs(dth - dalt))
out['1c_theta_split_abs_err'] = float(worst); out['1c_theta_prime_split_abs_err'] = float(worstd)
out['1c_thermal_term_values'] = {str(t): float(atan(exp(-pi*mpf(t)))/2) for t in [0.5, 1, 2, 5, 14.134725]}
out['1c_density_table'] = [{'E': float(E_), 'theta_prime_over_pi': float(diff(siegeltheta, mpf(E_))/pi),
                            'weyl_(1/2pi)log(E/2pi)': float(log(mpf(E_)/(2*pi))/(2*pi)),
                            'thermal_corr_-1/(4cosh(piE))': float(-1/(4*cosh(pi*mpf(E_))))} for E_ in [1, 2, 5, 14.134725, 100, 1e3, 1e6]]

# ---- 2a. inverted-oscillator / dilation S-matrix from the Fourier transform of x_+^{-1/2+iE}
# check the half-line Fourier integral with damping eps:  int_0^inf x^{-1/2+iE} e^{-(eps+ip)x} dx = Gamma(1/2+iE)(eps+ip)^{-1/2-iE}
E = mpf('1.3'); eps = mpf('0.3'); errs = []
for p in [mpf('1.7'), mpf('-1.7')]:
    num = quad(lambda x: x**(-mpf(1)/2 + 1j*E)*exp(-(eps + 1j*p)*x), [0, 1, 10, 40, 120])
    cf = gamma(mpf(1)/2 + 1j*E)*(eps + 1j*p)**(-mpf(1)/2 - 1j*E)
    errs.append(float(abs(num - cf)/abs(cf)))
out['2a_halfline_fourier_rel_err'] = errs
def Smat(E):
    pre = gamma(mpf(1)/2 + 1j*E)/sqrt(2*pi)
    d = exp(-1j*pi/4)*exp(pi*E/2); o = exp(1j*pi/4)*exp(-pi*E/2)
    return pre*d, pre*o
worst = {'unitarity': 0, 'even_vs_theta': 0, 'odd_vs_gammaR': 0, 'T_plus_R': 0, 'bgp_even_vs_chi': 0}
GR = lambda s: pi**(-s/2)*gamma(s/2)
chi = lambda s: GR(1-s)/GR(s)
for E in ['0.2', '1.3', '4.7', '14.134725', '31.5']:
    E = mpf(E); d, o = Smat(E)
    worst['unitarity'] = max(worst['unitarity'], abs(abs(d)**2 + abs(o)**2 - 1), abs(d*conj(o) + o*conj(d)))
    Tt, Rr = abs(d)**2, abs(o)**2
    worst['T_plus_R'] = max(worst['T_plus_R'], abs(Tt - 1/(1 + exp(-2*pi*E))), abs(Rr - 1/(1 + exp(2*pi*E))))
    se = (d + o)*(2*pi)**(-1j*E)                      # even sector, kernel e^{-2 pi i x p}
    worst['even_vs_theta'] = max(worst['even_vs_theta'], abs(se - exp(2j*siegeltheta(E))))
    so = (d - o)*(2*pi)**(-1j*E)                      # odd sector
    s = mpf(1)/2 + 1j*E
    worst['odd_vs_gammaR'] = max(worst['odd_vs_gammaR'], abs(so - (-1j)*GR(s+1)/GR(2-s)))
    # Betzios-Gaddam-Papadoulaki (2.32) with k = E, lambda arbitrary: even eigenvalue = chi(1/2+ik) (2 pi lambda)^{-ik}
    lam = mpf('0.37'); k = E
    pre = gamma(mpf(1)/2 - 1j*k)/sqrt(2*pi)*exp(-1j*k*log(lam))
    db = pre*exp(-1j*pi/4)*exp(-pi*k/2); ob = pre*exp(1j*pi/4)*exp(pi*k/2)
    worst['bgp_even_vs_chi'] = max(worst['bgp_even_vs_chi'], abs(db + ob - chi(mpf(1)/2 + 1j*k)*(2*pi*lam)**(-1j*k)))
    if E > 1:
        zr = zeta(mpf(1)/2 + 1j*E)/zeta(mpf(1)/2 - 1j*E)
        worst['chi_is_zeta_ratio'] = max(worst.get('chi_is_zeta_ratio', 0), abs(zr - chi(mpf(1)/2 + 1j*E)))
out['2a_Smatrix_checks_abs_err'] = {k_: float(v) for k_, v in worst.items()}
out['2a_reflection_probability'] = {str(E_): float(1/(1 + exp(2*pi*mpf(E_)))) for E_ in [0, 0.5, 1, 2, 5, 14.134725]}
# moment of the reflection probability: int_0^inf E^2/(e^{2 pi E}+1) dE = 3 zeta(3)/(16 pi^3); Bose: zeta(3)/(4 pi^3)
m_f = quad(lambda E_: E_**2/(exp(2*pi*E_) + 1), [0, 1, 5, inf]); m_b = quad(lambda E_: E_**2/(exp(2*pi*E_) - 1), [0, 1, 5, inf])
out['2a_fermi_moment'] = {'value': float(m_f), 'minus_3zeta3_over_16pi3': float(m_f - 3*zeta(3)/(16*pi**3))}
out['2a_bose_moment'] = {'value': float(m_b), 'minus_zeta3_over_4pi3': float(m_b - zeta(3)/(4*pi**3))}

# ---- 2b. total phase: theta(E) + arg zeta(1/2+iE) = 0 mod pi  (xi real on the line), N(E) = theta/pi + 1 + S(E)
rows = []
for E in ['10', '17.5', '23', '30', '100.3']:
    E = mpf(E); z_ = zeta(mpf(1)/2 + 1j*E)
    tot = siegeltheta(E) + arg(z_)
    Ncount = int(np.sum(zs < float(E)))
    # S(E) by continuity: N - theta/pi - 1
    S_ = Ncount - siegeltheta(E)/pi - 1
    rows.append({'E': float(E), 'theta': float(siegeltheta(E)), 'arg_zeta_principal': float(arg(z_)),
                 '(theta+arg)/pi': float(tot/pi), 'N(E)': Ncount, 'S(E)=N-theta/pi-1': float(S_)})
out['2b_total_phase'] = rows

# ---- 2c. time delay of the shifted system: tau_a(E) = 2 Re xi'/xi(1/2+a+iE): smooth part + primes; and zeros
def xi_logder(s):
    return 1/s + 1/(s-1) - log(pi)/2 + psi(0, s/2)/2 + zeta(s, derivative=1)/zeta(s)
import math
lam_n = np.zeros(10**6+1)
for p in PR:
    lp = math.log(p); q = p
    while q <= 10**6:
        lam_n[q] = lp; q *= p
nn = np.nonzero(lam_n)[0]; lam_v = lam_n[nn]; logn = np.log(nn)
rows = []
for a_, E_ in [(1.5, 30.0), (1.5, 14.134725), (0.75, 30.0), (0.75, 14.134725)]:
    s = mpf(1)/2 + mpf(a_) + 1j*mpf(E_)
    exact = 2*re(xi_logder(s))
    smooth = 2*re(1/s + 1/(s-1)) + re(psi(0, s/2)) - log(pi)
    primes = -2*float(np.sum(lam_v*nn**(-(0.5+a_))*np.cos(E_*logn)))
    zsum = float(np.sum(2*a_/((E_-zs)**2 + a_**2) + 2*a_/((E_+zs)**2 + a_**2)))
    ztail = 4*a_*(math.log(zs[-1]/(2*math.pi))+1)/(2*math.pi*zs[-1])
    rows.append({'a': a_, 'E': E_, 'exact': float(exact), 'smooth_archimedean_plus_pole': float(smooth), 'prime_sum_n<=1e6': primes,
                 'smooth+primes-exact': float(smooth + primes - exact), 'zero_sum_1e6+tail': zsum + ztail, 'zero_sum-exact': float(zsum + ztail - exact)})
for a_, E_ in [(0.25, 20.0), (0.25, 14.134725), (0.5, 20.0), (0.1, 21.0)]:
    s = mpf(1)/2 + mpf(a_) + 1j*mpf(E_)
    exact = 2*re(xi_logder(s))
    zsum = float(np.sum(2*a_/((E_-zs)**2 + a_**2) + 2*a_/((E_+zs)**2 + a_**2)))
    ztail = 4*a_*(math.log(zs[-1]/(2*math.pi))+1)/(2*math.pi*zs[-1])
    xi_ = lambda s_: s_*(s_-1)/2*pi**(-s_/2)*gamma(s_/2)*zeta(s_)
    W = abs(xi_(s))**2*re(xi_logder(s))
    rows.append({'a': a_, 'E': E_, 'exact': float(exact), 'zero_sum_1e6+tail': zsum + ztail, 'zero_sum-exact': float(zsum + ztail - exact),
                 'W_a=|xi|^2 Re xi\'/xi': float(W), 'half|E_a|^2 tau': float(abs(xi_(s))**2*exact/2), 'log(E/2pi)': math.log(E_/(2*math.pi))})
out['2c_time_delay'] = rows
json.dump(out, open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'hm_identities.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
