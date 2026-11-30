"""Exact evaluation of the fluctuation part of a regularised rail sum by contour rotation.

For a test function G analytic in the sector -beta <= arg t <= 0, with G(0+) finite:
   D_G := sum_{rail zeros t_n>0} G(t_n) - int_0^inf G(t) theta_a'(t)/pi dt
        = G(0+) (u0 + c) - (1/pi) Im int_{ray} G'(t) Lam(t) dt,          ray: t = r exp(-i beta)
   Lam(t) = log zeta(1/2+a+it) + log(1 +- q(t)),   q(t) = xi(1/2-a+it)/xi(1/2+a+it)     (kind xi; + for A, - for B)
   Lam(t) = log(1 +- q_g(t)),  q_g(t) = gamma(sig-it)/gamma(sig+it)                     (kind gam, the gamma-only control)
   u0 = theta_a(0+)/pi, c = 0 (A), -1/2 (B).
Test functions: 't' : G = t exp(-eps t);  'u' : G = u exp(-eps u), u = theta_a(t)/pi;  'tz': G = t (eps = 0);  'uz': G = u (eps=0)
Usage as module.  python-flint midpoint arithmetic, prec bits set by caller."""
import math, flint, mpmath
from flint import acb, arb
I = acb(0, 1)
def mid(z): return acb(z.real.mid(), z.imag.mid())
# every function takes s = c + w with c an exact real constant, so that s and s-1 keep full relative precision near w = 0
def lg(c, w):
    """log gamma-factor of xi: log[s(s-1)/2 pi^(-s/2) Gamma(s/2)] (principal logs + lgamma)"""
    s = c + w; sm1 = (c - 1) + w
    return s.log() + sm1.log() - arb(2).log() - s/2*arb.pi().log() + (s/2).lgamma()
def psig(c, w):
    s = c + w; sm1 = (c - 1) + w
    return 1/s + 1/sm1 - arb.pi().log()/2 + (s/2).digamma()/2
def logzeta(c, w):
    s = c + w; sm1 = (c - 1) + w
    if float(s.real) > 400: return acb(0)
    if float(s.real) > 1.5: return s.zeta().log()
    return ((s - 1)*s.zeta()).log() - sm1.log()      # (s-1) zeta(s) is smooth: the rounded s is used consistently
def zeta_acc(c, w):
    s = c + w
    if abs(float(s.real) - 1) < 0.25 and abs(float(s.imag)) < 0.25: return ((s - 1)*s.zeta())/((c - 1) + w)
    return s.zeta()
def zratio(c1, c2, w):
    if float(c1 + w.real) > 400: return acb(1)
    return zeta_acc(c1, w)/zeta_acc(c2, w)
def lg5(s): return -(s + 1)/2*(arb.pi()/5).log() + ((s + 1)/2).lgamma()
def psig5(s): return -(arb.pi()/5).log()/2 + ((s + 1)/2).digamma()/2
class Rail:
    def __init__(self, kind, a):
        self.kind = kind; self.a = arb(a); self.sig = arb(a) + arb(1)/2; self.af = float(a)
        self.u0 = 0.0 if (self.af > 0.5 or kind == 'dh') else (0.5 if self.af == 0.5 else 1.0)
        self.cache = {}
    def theta(self, t):
        w = I*t
        if self.kind == 'dh': return (lg5(self.sig + w) - lg5(self.sig - w))/(2*I)
        return (lg(self.sig, w) - lg(self.sig, -w))/(2*I)
    def dtheta(self, t):
        w = I*t
        if self.kind == 'dh': return (psig5(self.sig + w) + psig5(self.sig - w))/2
        return (psig(self.sig, w) + psig(self.sig, -w))/2
    def parts(self, t):
        """returns (logzeta part, q)"""
        w = I*t
        if self.kind == 'xi':
            cm = arb(1)/2 - self.a
            q = (lg(cm, w) - lg(self.sig, w)).exp()*zratio(cm, self.sig, w)
            return logzeta(self.sig, w), q
        if self.kind == 'dh':
            import blib
            cm = arb(1)/2 - self.a; s1 = cm + w; s2 = self.sig + w
            big = float(s1.real) > 400
            D1 = acb(1) if big else blib.Dfac('dh', s1); D2 = acb(1) if big else blib.Dfac('dh', s2)
            q = (lg5(s1) - lg5(s2)).exp()*D1/D2
            return D2.log(), q
        q = (lg(self.sig, -w) - lg(self.sig, w)).exp()
        return acb(0), q
    def point(self, key, t):
        if key not in self.cache:
            lz, q = self.parts(t)
            self.cache[key] = (mid(lz), mid(q), mid(self.theta(t)), mid(self.dtheta(t)))
        return self.cache[key]
_gl = {}
def gl(n):
    if n not in _gl:
        mpmath.mp.prec = flint.ctx.prec + 20
        xs, ws = [], []
        for k in range(1, n + 1):
            x = mpmath.cos(mpmath.pi*(k - 0.25)/(n + 0.5))
            for _ in range(100):
                p0, p1 = mpmath.mpf(1), x
                for j in range(2, n + 1): p0, p1 = p1, ((2*j - 1)*x*p1 - (j - 1)*p0)/j
                dp = n*(x*p1 - p0)/(x*x - 1); dx = p1/dp; x -= dx
                if abs(dx) < mpmath.mpf(2)**(-flint.ctx.prec - 10): break
            p0, p1 = mpmath.mpf(1), x
            for j in range(2, n + 1): p0, p1 = p1, ((2*j - 1)*x*p1 - (j - 1)*p0)/j
            dp = n*(x*p1 - p0)/(x*x - 1)
            xs.append(arb(mpmath.nstr(x, 60))); ws.append(arb(mpmath.nstr(2/((1 - x*x)*dp*dp), 60)))
        _gl[n] = (xs[::-1], ws[::-1])       # ascending nodes
    return _gl[n]
def de_nodes(h=1/32., X=4.2):
    """double-exponential rule on [0,1]: x = (1+tanh(pi/2 sinh s))/2"""
    out = []; k = int(X/h); hp = arb.pi()/2
    for j in range(-k, k + 1):
        s = arb(j)*arb(h)
        e = hp*s.sinh(); x1 = 1/(1 + (2*e).exp())       # 1 - x = 1/(1+exp(2e)) ; x = 1/(1+exp(-2e))
        x = 1/(1 + (-2*e).exp()); wgt = arb(h)*hp*s.cosh()/(2*e.cosh()**2)
        out.append((x, wgt))
    return out
def breakpoints(rmax, r1=1.0, ratio=1.35):
    b = [0.0, r1]
    while b[-1] < rmax: b.append(b[-1]*ratio)
    return b
def Gprime(kind_G, eps, t, th, dth):
    if kind_G == 't': return (1 - eps*t)*(-eps*t).exp()
    if kind_G == 'tz': return acb(1)
    u = th/arb.pi(); du = dth/arb.pi()
    if kind_G == 'u': return (1 - eps*u)*(-eps*u).exp()*du
    if kind_G == 'uz': return du
    if kind_G == 'cnt': return -eps*(-eps*u).exp()*du       # G = exp(-eps u): regularised number of zeros
    raise ValueError
def ray_integral(rail, kind_G, eps, beta, rmax, ngl=48, tail=None):
    """returns dict rail-sign -> D_G   (sign '+' = A, '-' = B). eps float or arb."""
    eps = arb(eps); rot = (-I*arb(beta)).exp()
    bps = breakpoints(rmax)
    tot = {'+': acb(0), '-': acb(0)}; totlz = [acb(0)]; prev = [None, None]
    def f(key, r):
        t = rot*r
        lz, q, th, dth = rail.point(key, t)
        gp = Gprime(kind_G, eps, t, th, dth)
        totlz.append(gp*lz*rot)
        lp, lm = (1 + q).log(), (1 - q).log()
        if rail.kind == 'gam':          # |q_gamma| < 1 is not guaranteed in the sector: continue the logarithms along the ray
            for i_, l_ in ((0, lp), (1, lm)):
                im_ = float(l_.imag)
                if prev[i_] is not None:
                    kk = round((prev[i_] - im_)/(2*math.pi))
                    if kk:
                        l_ = l_ + 2*kk*arb.pi()*I; im_ += 2*kk*math.pi
                        if i_ == 0: lp = l_
                        else: lm = l_
                prev[i_] = im_
        return gp*(lz + lp)*rot, gp*(lz + lm)*rot
    for i, (x, wgt) in enumerate(de_nodes()):
        if float(x) < (1e-20 if rail.kind == 'dh' else 1e-40) or float(wgt) < 1e-45: continue      # dh: L(s,chi) is not evaluable closer to s = 1
        r = x*arb(bps[1]); fp, fm = f(('de', beta, i), r)
        tot['+'] += fp*wgt*arb(bps[1]); tot['-'] += fm*wgt*arb(bps[1]); totlz[0] += totlz.pop()*wgt*arb(bps[1])
    xs, ws = gl(ngl)
    for j in range(1, len(bps) - 1):
        lo, hi = arb(bps[j]), arb(bps[j+1]); h = (hi - lo)/2; m = (hi + lo)/2
        for k in range(ngl):
            fp, fm = f(('gl', beta, j, k), m + h*xs[k])
            tot['+'] += fp*ws[k]*h; tot['-'] += fm*ws[k]*h; totlz[0] += totlz.pop()*ws[k]*h
    res = {}
    G0 = {'t': 0.0, 'tz': 0.0, 'u': rail.u0*math.exp(-float(eps)*rail.u0), 'uz': rail.u0, 'cnt': math.exp(-float(eps)*rail.u0)}[kind_G]
    for sgn, c in (('+', 0.0), ('-', -0.5)):
        b = arb(G0)*(arb(rail.u0) + arb(c))
        if kind_G in ('u', 'uz', 'cnt') and rail.u0 != 0:
            if kind_G == 'u': b = arb(rail.u0)*(-eps*arb(rail.u0)).exp()*(arb(rail.u0) + arb(c))
            if kind_G == 'cnt': b = (-eps*arb(rail.u0)).exp()*(arb(rail.u0) + arb(c))
        res[sgn] = (b - tot[sgn].imag/arb.pi()).mid()
    res['lz'] = (-totlz[0].imag/arb.pi()).mid()      # part of D_G carried by log zeta alone (first order in the prime amplitudes)
    return res
