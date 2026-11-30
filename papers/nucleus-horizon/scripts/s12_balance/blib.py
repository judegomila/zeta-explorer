"""Shared definitions for the balance study (python-flint midpoint arithmetic).
kind = 'xi' : w(t) = xi(1/2+a+it) / |gamma factor| ; theta_a(t) = Im log[pi^(-s/2) Gamma(s/2) s(s-1)/2], s = 1/2+a+it
              (continuous for t>0; theta_a(0+) = 0 (a>1/2), pi/2 (a=1/2), pi (a<1/2))
kind = 'gam': gamma-factor control: w(t) = exp(i theta_a(t))  (perfect ladder in u = theta_a/pi)
kind = 'dh' : Davenport-Heilbronn: X(s) = g5(s) D(s), g5(s) = (pi/5)^(-(s+1)/2) Gamma((s+1)/2),
              D(s) = [eps^(-1/2) L(s,chi) + eps^(1/2) L(s,chibar)]/(2 cos(arg(eps)/2)),  D(+inf) = 1; theta = Im log g5(s).
Rail zeros: A: phi = pi(n+1/2), B: phi = pi n, phi = theta + arg(zeta or D)."""
import math, flint
from flint import acb, arb, dirichlet_char
def setprec(p): flint.ctx.prec = p
setprec(140)
def PI(): return arb.pi()
I = acb(0, 1)
CHI = dirichlet_char(5, 2); CHIB = dirichlet_char(5, 3)
_c = {}
def dh_consts():
    key = flint.ctx.prec
    if key not in _c:
        s0 = acb(0.3, 1.7)
        lam = lambda s, ch: (-(s+1)/2*(arb.pi()/5).log()).exp()*((s+1)/2).gamma()*ch.l(s)
        eps = lam(s0, CHI)/lam(1-s0, CHIB)
        sq = eps.sqrt()
        _c[key] = (sq, (sq + 1/sq).real)
    return _c[key]
def Dfac(kind, s):
    """arithmetic factor: zeta(s), 1, or D(s)"""
    if kind == 'xi': return s.zeta()
    if kind == 'gam': return acb(1)
    sq, nrm = dh_consts()
    return (CHI.l(s)/sq + CHIB.l(s)*sq)/nrm
def theta(kind, a, t):
    """theta_a(t), t arb or float > 0; returns arb"""
    t = arb(t); sg = arb(a) + arb(1)/2; s = acb(sg, t)
    if kind == 'dh':
        return ((s+1)/2).lgamma().imag - t/2*(arb.pi()/5).log()
    r = (s/2).lgamma().imag - t/2*arb.pi().log()
    r += acb(sg, t).arg() + acb(sg-1, t).arg() if a != 0.5 else acb(sg, t).arg() + arb.pi()/2
    return r
def dlog_gamma(kind, a, t):
    """theta_a'(t) = Re (log gamma-factor)'(s) ; t may be acb (analytic continuation)"""
    s = acb(arb(a) + arb(1)/2) + I*acb(t)
    if kind == 'dh':
        return ((s+1)/2).digamma()/2 - (arb.pi()/5).log()/2
    return (s/2).digamma()/2 - arb.pi().log()/2 + 1/s + 1/(s-1)
def w(kind, a, t):
    s = acb(arb(a) + arb(1)/2, arb(t))
    th = theta(kind, a, t)
    return Dfac(kind, s)*acb(th.cos(), th.sin())
def wc(kind, a, t):
    z = w(kind, a, t); return complex(float(z.real), float(z.imag))
def xi(s):
    s = acb(s)
    return s*(s-1)/2*(-(s/2)*arb.pi().log()).exp()*(s/2).gamma()*s.zeta()
def mid(x):
    return x.mid() if isinstance(x, arb) else acb(x.real.mid(), x.imag.mid())
