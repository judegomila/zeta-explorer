"""Common functions: |S_b(t+ic)|^2 through Arb (python-flint), float64 results."""
import math
import numpy as np
from flint import acb, arb, ctx
ctx.prec = 80
PI = math.pi
def _logabs_xi(sig, t):
    s = acb(sig, t)
    v = (s*(s-1)/2).abs_lower().log() - arb(sig)/2*arb.pi().log() + (s/2).lgamma().real + s.zeta().abs_lower().log()
    return float(v.mid())
def absS2(b, c, t):
    """|S_b(t+ic)|^2 = |xi(1/2+c-b+it)|^2 / |xi(1/2+c+b+it)|^2"""
    if c == b:
        z = acb(0.5, t).zeta()
        if float(z.abs_upper()) == 0.0: return 0.0
    return math.exp(2*(_logabs_xi(0.5+c-b, t)-_logabs_xi(0.5+c+b, t)))
def zeta_ratio(b, c, t):
    """zeta(s1)/zeta(s2) at s1 = 1/2+c-b+it, s2 = 1/2+c+b+it (complex)"""
    v = acb(0.5+c-b, t).zeta()/acb(0.5+c+b, t).zeta()
    return complex(float(v.real.mid()), float(v.imag.mid()))
def grid(b, c, ts): return np.array([absS2(b, c, float(t)) for t in ts])
def diagonal_constants(a, pmax=2000000):
    """G0(a) = prod_p (1 - 2 p^(-1-2a) + p^(-1-4a)) and g1(a) = sum_p 2 log p p^(-1-2a)/(1 - 2 p^(-1-2a) + p^(-1-4a)),
    accelerated with zeta(1+4a)/zeta(1+2a)^2 and -2 zeta'/zeta(1+2a); the remaining sums converge like p^(-2-4a)."""
    from sympy import primerange
    import mpmath
    l0 = 0.0; g1 = 0.0
    for p in primerange(2, pmax):
        x = p**(-1-2*a); y = p**(-1-4*a); d = 1-2*x+y
        l0 += math.log(d)-2*math.log1p(-x)+math.log1p(-y); g1 += 2*math.log(p)*(x/d-x/(1-x))
    z = lambda s: float(mpmath.zeta(s))
    return math.exp(l0)*z(1+4*a)/z(1+2*a)**2, g1-2*float(mpmath.zeta(1+2*a, derivative=1))/z(1+2*a)
