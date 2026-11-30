"""Shared definitions (python-flint, ball arithmetic).  Conventions of Section 2 of the paper:
Xi(z) = xi(1/2 + i z);  E_a(z) = Xi(z + i a) = xi(1/2 + a - i z);  E_a^#(z) = Xi(z - i a);
A_a = (E_a + E_a^#)/2, B_a = i (E_a - E_a^#)/2, m_a = B_a/A_a, S_a = E_a^#/E_a.
Mod-5 family: chi = character mod 5 with chi(2) = i (odd).  Lam(s) = (pi/5)^(-(s+1)/2) Gamma((s+1)/2) L(s,chi),
Lam(s,chi) = eps Lam(1-s, chibar);  Z(z) = eps^(-1/2) Lam(1/2 + i z, chi) is real entire;
X_omega(z) = cos(omega) Z(z) + sin(omega) Z(-z).  omega = 0: L(chi); omega = pi/2: L(chibar);
omega = pi/4: Davenport-Heilbronn (even); omega = -pi/4: the odd combination.
"""
import math
from flint import acb, arb, ctx, dirichlet_char, acb_series
ctx.prec = 128
PI = arb.pi()
HALF = arb(1)/2
def C(x):
    if isinstance(x, acb): return x
    if isinstance(x, complex): return acb(x.real, x.imag)
    return acb(x)
def xi(s):
    s = C(s)
    return s*(s-1)/2 * (-(s/2)*PI.log()).exp() * (s/2).gamma() * s.zeta()
def Xi(z):
    z = C(z); return xi(HALF + acb(0,1)*z)
def dlogxi(s):
    """xi'/xi(s) and the split (archimedean part, finite part): psi-part = -log(pi)/2 + psi(s/2)/2 ; finite = 1/s + 1/(s-1) + zeta'/zeta"""
    s = C(s); zs = acb_series([s, 1], prec=2).zeta()
    arch = -PI.log()/2 + (s/2).digamma()/2
    fin = 1/s + 1/(s-1) + zs[1]/zs[0]
    return arch + fin, arch, fin
CHI = dirichlet_char(5, 2); CHIB = dirichlet_char(5, 3)
def Lam(s, ch=CHI):
    s = C(s)
    return (-(s+1)/2*(PI/5).log()).exp() * ((s+1)/2).gamma() * ch.l(s)
_s0 = acb(0.3, 1.7)
EPS = Lam(_s0, CHI)/Lam(1-_s0, CHIB)
SQE = EPS.sqrt()
I = acb(0, 1)
def Zc(z):
    z = C(z); return Lam(HALF + I*z, CHI)/SQE
def Xom(z, om):
    z = C(z); return math.cos(om)*Zc(z) + math.sin(om)*Zc(-z)
def make_family(kind, om=None):
    """returns real entire X(z)"""
    if kind == 'zeta': return Xi
    if kind == 'mod5': return lambda z: Xom(z, om)
    raise ValueError
def EAB(X, z, a):
    z = C(z); E = X(z + I*a); Es = X(z - I*a)
    return E, Es, (E+Es)/2, I*(E-Es)/2
def cf(x): return complex(float(x.real), float(x.imag))
def dX(X, z, h=1e-10):
    z = C(z); return (X(z+h) - X(z-h))/(2*h)
