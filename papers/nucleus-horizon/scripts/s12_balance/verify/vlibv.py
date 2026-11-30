"""Independent definitions for the verification pass (not imported from the three investigations)."""
import math
from flint import acb, arb, ctx
ctx.prec = 90
LOGPI = math.log(math.pi)

def theta(a, t):
    """theta_a(t) = Im log g(sigma+it), g(s) = (s(s-1)/2) pi^(-s/2) Gamma(s/2); continuous, theta(0)=0 for a>1/2."""
    sig = 0.5 + a
    s = acb(sig, t)
    lg = (s / 2).lgamma()
    return math.atan2(t, sig) + math.atan2(t, sig - 1.0) - 0.5 * t * LOGPI + float(lg.imag)

def S(a, t):
    """(1/pi) arg zeta(sigma+it), principal value (valid for sigma >= 3/2: |arg| <= log zeta(sigma) < pi/2)."""
    z = acb(0.5 + a, t).zeta()
    return math.atan2(float(z.imag), float(z.real)) / math.pi

def Phi(a, t):
    return theta(a, t) / math.pi + S(a, t)
