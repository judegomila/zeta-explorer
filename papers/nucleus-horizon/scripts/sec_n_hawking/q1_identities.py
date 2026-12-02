# Q1: contact points between thermal/horizon formulas and zeta. All checks are identities (digits printed).
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_n_hawking'); _os.makedirs(_DATA, exist_ok=True)
from mpmath import mp, mpf, mpc, quad, gamma, zeta, pi, exp, inf, zetazero, psi, log, sqrt, altzeta, cosh, sinh, fabs
mp.dps = 30
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
# 1. Mellin transform of the Planck factor: int x^{s-1}/(e^x-1) = Gamma(s) zeta(s), Re s > 1
for s in [mpf(2), mpf(3), mpf(4), mpc(2.5, 7)]:
    I = quad(lambda x: x**(s-1)/(exp(x)-1), [0, 1, 10, 50, inf]); P('Planck Mellin s=', s, 'resid', abs(I-gamma(s)*zeta(s)))
P('Stefan-Boltzmann  Gamma(4)zeta(4) = pi^4/15:', gamma(4)*zeta(4), pi**4/15)
P('photon number     Gamma(3)zeta(3) = 2 zeta(3):', gamma(3)*zeta(3))
P('entropy per photon 2pi^4/(45 zeta(3)) =', 2*pi**4/(45*zeta(3)))
P('1+1 chiral flux/T^2 = Gamma(2)zeta(2)/(2pi) = pi/12:', gamma(2)*zeta(2)/(2*pi), pi/12)
# Fermi: int x^{s-1}/(e^x+1) = Gamma(s) eta(s)
for s in [mpf(3)]:
    I = quad(lambda x: x**(s-1)/(exp(x)+1), [0, 1, 10, 50, inf]); P('Fermi Mellin s=3 resid', abs(I-gamma(s)*altzeta(s)), ' value', I, '= (3/2) zeta(3)')
# 2. In the critical strip the Planck factor needs its Rayleigh-Jeans part removed:
#    int_0^inf x^{s-1} (1/(e^x-1) - 1/x) dx = Gamma(s) zeta(s), 0 < Re s < 1  (Titchmarsh 2.7.1)
mp.dps = 20
def sub(s):
    f = lambda x: x**(s-1)*(1/(exp(x)-1) - 1/x)
    # oscillatory x^{it}: substitute x=e^u
    def g(u):
        x = exp(u)
        k = (-mpf(1)/2 + x/12 - x**3/720 + x**5/30240) if x < mpf('1e-3') else (1/mp.expm1(x) - 1/x)
        return exp(u*s)*k
    return quad(g, mp.linspace(-80, 80, 321))
for s in [mpc(0.5, 3.0), mpc(0.5, 10.0), mpc(0.3, 5.0)]:
    I = sub(s); P('subtracted Planck Mellin s=', s, 'resid', abs(I-gamma(s)*zeta(s)), '|Gamma zeta|', abs(gamma(s)*zeta(s)))
g1 = zetazero(1); I = sub(g1)
P('at first zero s=1/2+14.1347i: |integral| =', abs(I), ' (|Gamma(s)| =', abs(gamma(g1)), ')')
mp.dps = 30
# 3. the one horizon identity: even-parity dilation S-matrix = gamma-factor ratio = 1/chi
def GR(s): return pi**(-s/2)*gamma(s/2)
def chi(s): return zeta(s)/zeta(1-s)
for E in [mpf('3.7'), mpf('14.134725'), mpf(50)]:
    s = mpc(0.5, E); P('S_even*chi-1 at E=', E, abs(GR(s)/GR(1-s)*chi(s)-1))
# 4. Bose and Fermi factors from Gamma on vertical lines (Rindler Bogoliubov coefficients)
E = mpf('1.3')
P('|Gamma(iE)|^2 E sinh(pi E)/pi -1 =', abs(gamma(mpc(0, E)))**2*E*sinh(pi*E)/pi-1, ' -> Bose 1/(e^{2piE}-1) =', 1/(exp(2*pi*E)-1))
P('|Gamma(1/2+iE)|^2 cosh(pi E)/pi -1 =', abs(gamma(mpc(0.5, E)))**2*cosh(pi*E)/pi-1, ' -> Fermi-type 1/(e^{2piE}+1) =', 1/(exp(2*pi*E)+1))
# 5. BCS / gamma-factor common constant: psi''(1/2) = -14 zeta(3)
P("psi''(1/2) + 14 zeta(3) =", psi(2, mpf(1)/2)+14*zeta(3))
P('BCS specific-heat jump 12/(7 zeta(3)) =', 12/(7*zeta(3)), '; GL coefficient 7 zeta(3)/(8 pi^2) =', 7*zeta(3)/(8*pi**2))
P('BCS gap ratio pi/e^gamma =', pi/exp(mp.euler))
# 6. Horizon numbers (CODATA 2018, solar mass 1.98841e30 kg)
hbar=mpf('1.054571817e-34'); c=mpf('299792458'); G=mpf('6.67430e-11'); kB=mpf('1.380649e-23'); M=mpf('1.98841e30')
TH = hbar*c**3/(8*pi*G*M*kB); S = 4*pi*G*M**2/(hbar*c)
P('T_H(1 Msun) =', mp.nstr(TH, 6), 'K ; S_BH/k_B =', mp.nstr(S, 6), '; photons over lifetime (ideal black body) 30 zeta(3)/pi^4 * S =', mp.nstr(30*zeta(3)/pi**4*S, 5))
P('4GM/c^3 =', mp.nstr(4*G*M/c**3*1e6, 6), 'micro-s ; kappa/c = c^3/4GM =', mp.nstr(c**3/(4*G*M), 6), '1/s')
open(_os.path.join(_DATA, 'q1_identities.out'), 'w').write('\n'.join(out)+'\n')
