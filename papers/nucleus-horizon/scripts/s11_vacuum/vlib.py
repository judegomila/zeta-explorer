"""Shared definitions (mpmath). xi(s) = (1/2)s(s-1)pi^(-s/2)Gamma(s/2)zeta(s); E_a(z) = xi(1/2+a-iz);
A_a(t) = Re xi(1/2+a+it), B_a(t) = Im xi(1/2+a+it) for real t; phi_a = arg xi(1/2+a+it) (continuous, phi_a(0)=0)."""
from mpmath import mp, mpf, mpc, zeta, gamma, loggamma, digamma, pi, log, exp, re, im, conj, arg, floor
from mpmath import euler
def xi(s):
    if s == 1 or s == 0: return mpf(1)/2
    return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def lam(s):
    """xi'/xi(s); xi'/xi(1) = 1 + gamma_E/2 - log(4 pi)/2 = -xi'/xi(0)"""
    if s == 1: return 1 + euler/2 - log(4*pi)/2
    if s == 0: return -(1 + euler/2 - log(4*pi)/2)
    return 1/s + 1/(s-1) - log(pi)/2 + digamma(s/2)/2 + zeta(s, derivative=1)/zeta(s)
def dxi(s): return xi(s)*lam(s)
def Xi(z): return xi(mpf(1)/2 + 1j*z)
def EAB(z, a):
    """E, E#, A, B at complex z"""
    E = Xi(z + 1j*a); Es = Xi(z - 1j*a)
    return E, Es, (E+Es)/2, 1j*(E-Es)/2
def dEAB(z, a):
    h = mpf(1)/2
    dE = 1j*dxi(h + 1j*(z+1j*a)); dEs = 1j*dxi(h + 1j*(z-1j*a))
    return dE, dEs, (dE+dEs)/2, 1j*(dE-dEs)/2
def Kker(w, z, a):
    """K(w,z) = [conj E(w) E(z) - conj E#(w) E#(z)] / (2 pi i (conj w - z))"""
    Ew, Esw, _, _ = EAB(w, a); Ez, Esz, _, _ = EAB(z, a)
    return (conj(Ew)*Ez - conj(Esw)*Esz)/(2j*pi*(conj(w) - z))
def theta(t, a):
    s = mpf(1)/2 + a + 1j*t
    return im(loggamma(s/2) - s/2*log(pi) + log(s) + log(s-1))
def phi(t, a):
    s = mpf(1)/2 + a + 1j*t
    return theta(t, a) + arg(zeta(s))
def dphi(t, a): return re(lam(mpf(1)/2 + a + 1j*t))
def solve_phase(target, a, t0):
    t = mpf(t0)
    for it in range(60):
        f = phi(t, a) - target
        d = dphi(t, a)
        step = f/d
        if abs(step) > 1: step = step/abs(step)
        t -= step
        if abs(step) < mpf(10)**(-mp.dps + 6): break
    assert abs(phi(t, a) - target) < mpf(10)**(-mp.dps + 8), (target, t)
    return t
def phase_zeros(a, T, offset):
    """t>0 with phi_a(t) = pi(n - offset), n = 1,2,..., t <= T.  offset=1/2: zeros of A; offset=0: positive zeros of B."""
    out = []; n = 1; t = mpf(10)
    while True:
        target = pi*(n - offset)
        t = solve_phase(target, a, t + (1 if n > 1 else 0))
        if t > T: break
        if out: assert t > out[-1]
        out.append(t); n += 1
    return out
