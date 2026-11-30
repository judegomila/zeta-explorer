"""Verification library (independent of rlib.py / vlib.py). python-flint midpoint arithmetic, not interval-certified.
Conventions of MODEL.md: Xi(z) = xi(1/2 + i z), E_a(z) = X(z + i a); for real t: E_a(t) = conj(U), U = X-analogue of
xi(1/2 + a + i t) = A_a(t) + i B_a(t)."""
from flint import acb, arb, ctx, acb_series, dirichlet_char
ctx.prec = 300
I = acb(0, 1)
_c = {}
def half(): return arb(1)/2
def xi_and_logder(s):
    """returns (xi(s), xi'(s)/xi(s)) from one zeta jet"""
    s = acb(s)
    z = acb_series([s, 1], prec=2).zeta()
    z0, z1 = z[0], z[1]
    PI = arb.pi()
    x = s*(s-1)/2 * (-(s/2)*PI.log()).exp() * (s/2).gamma() * z0
    ld = 1/s + 1/(s-1) - PI.log()/2 + (s/2).digamma()/2 + z1/z0
    return x, ld
def xi(s):
    s = acb(s); PI = arb.pi()
    return s*(s-1)/2 * (-(s/2)*PI.log()).exp() * (s/2).gamma() * s.zeta()
def Xi(z): return xi(half() + I*acb(z))
def gl(n):
    k = (n, ctx.prec)
    if k not in _c:
        _c[k] = [arb.legendre_p_root(n, j, weight=True) for j in range(n)]
    return _c[k]
def nodes(lo, hi, n=40):
    lo = arb(lo); hi = arb(hi)
    h = (hi-lo)/2; c = (hi+lo)/2
    return [((c+h*x).mid(), (h*w).mid()) for x, w in gl(n)]
def integrate(f, lo, hi, panel, n=40):
    """composite Gauss-Legendre of a function returning a list of arb/acb; returns list of sums"""
    lo = arb(lo); hi = arb(hi)
    npan = int((hi-lo)/arb(panel) + arb('0.999999')).__int__() if False else max(1, int(float((hi-lo)/arb(panel)) + 0.999999))
    step = (hi-lo)/npan
    tot = None
    for k in range(npan):
        a = lo + step*k; b = lo + step*(k+1)
        for t, w in nodes(a, b, n):
            v = f(t)
            if tot is None: tot = [w*x for x in v]
            else: tot = [T + w*x for T, x in zip(tot, v)]
    return tot
def S(x, n=40):
    if isinstance(x, acb): return (x.real.mid().str(n, radius=False), x.imag.mid().str(n, radius=False))
    return arb(x).mid().str(n, radius=False)
def fl(x): return float(arb(x).mid().str(20, radius=False))
# Davenport-Heilbronn, even real entire normalisation
CHI = dirichlet_char(5, 2); CHIB = dirichlet_char(5, 3)
def Lam(s, ch):
    s = acb(s); PI = arb.pi()
    return (-(s+1)/2*(PI/5).log()).exp() * ((s+1)/2).gamma() * ch.l(s)
def _sqe():
    k = ('sqe', ctx.prec)
    if k not in _c:
        s0 = acb(arb('0.3'), arb('1.7'))
        _c[k] = (Lam(s0, CHI)/Lam(1-s0, CHIB)).sqrt()
    return _c[k]
def Xdh(z):
    z = acb(z)
    f = lambda w: Lam(half() + I*w, CHI)/_sqe()
    return (f(z) + f(-z))/arb(2).sqrt()
def make_disp(j1, j2, b):
    """xi with zeros number j1, j2 replaced by the quadruple +-g* +- i b, g* = mean of the two ordinates"""
    g1 = acb.zeta_zero(j1).imag.mid(); g2 = acb.zeta_zero(j2).imag.mid()
    gs = (g1+g2)/2; b = arb(b)
    def X(z):
        z = acb(z); z2 = z*z
        return Xi(z) * (z2 - (acb(gs)+I*b)**2) * (z2 - (acb(gs)-I*b)**2) / ((z2-g1*g1)*(z2-g2*g2))
    return X, gs, g1, g2
def dX(X, z, hbits=120):
    h = arb(2)**(-hbits)
    return (X(acb(z)+h) - X(acb(z)-h))/(2*h)
