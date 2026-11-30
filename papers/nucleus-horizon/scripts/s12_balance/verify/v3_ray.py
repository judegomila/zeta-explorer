"""One-point unfolded vacuum energy of a rail by the contour (ray) formula, derived independently:
   N(t) = theta/pi + (1/pi) Im[log zeta(sigma+it) + log(1 +- q(t))] + c,  q = e^{-2 i theta(t)} zeta(sigma-it)/zeta(sigma+it)
   => sum_n G(t_n) - int_0^inf G theta'/pi dt = -(1/pi) Im int_ray G'(t)[log zeta + log(1+-q)] dt   (G(0)=0),
   G = u e^{-eps u}, u = theta/pi, int_0^inf G du = 1/eps^2.   ray: t = r e^{-i beta}.
usage: v3_ray.py a beta [gamma_only]"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance'), ('out/', 's12_balance/verify/out'), ('', 's12_balance/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from mpmath import mp, mpf, mpc, pi, log, loggamma, digamma, zeta, exp, quad, im
mp.dps = 22
a = mpf(sys.argv[1]); beta = mpf(sys.argv[2]); gam = len(sys.argv) > 3
sig = mpf(1)/2 + a
def logg(s): return log(s) + log(s-1) - log(2) - s/2*log(pi) + loggamma(s/2)
def Lg(s): return 1/s + 1/(s-1) - log(pi)/2 + digamma(s/2)/2
def u(t): return (logg(sig + 1j*t) - logg(sig - 1j*t))/(2j*pi)
def du(t): return (Lg(sig + 1j*t) + Lg(sig - 1j*t))/(2*pi)
def parts(t):
    sp = sig + 1j*t; sm = sig - 1j*t
    if gam: return mpc(0), exp(logg(sm) - logg(sp))
    # q = xi(1-sigma+it)/xi(sigma+it) (= xi(sm)/xi(sp) by the functional equation); both arguments move to the right on the ray
    sr = 1 - sm
    q = exp(logg(sr) - logg(sp))
    # zeta is replaced by 1 where |zeta - 1| < 2^-100 (also keeps mpmath's zeta away from very large arguments)
    zp = zeta(sp) if sp.real < 100 else mpc(1)
    zr = zeta(sr) if sr.real < 100 else mpc(1)
    return log(zp), q*zr/zp
ph = exp(-1j*beta)
def integrand(r, eps, which):
    t = r*ph
    uu = u(t); Gp = du(t)*(1 - eps*uu)*exp(-eps*uu) if eps else du(t)
    lz, q = parts(t)
    f = lz if which == "z" else (log(1+q) if which == "A" else log(1-q))
    return Gp*f*ph
base = [0, 0.5, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512]
res = {}
# q decays only like (t/2 pi)^(-a) on the ray, so the eps = 0 integral has an algebraic tail: integrate to infinity.
for eps in (mpf(0), mpf("0.02"), mpf("0.04")):
    if eps == 0: pts = base + [1024, 4096, mp.inf]
    else:
        R = 150/eps; pts = base + [512 + 128*k for k in range(1, int((R - 512)/128) + 2)]
    v = {w: -im(quad(lambda r: integrand(r, eps, w), pts))/pi for w in ("z", "A", "B")}
    res[str(eps)] = dict(logzeta_part=mp.nstr(v["z"], 18), casimir_A=mp.nstr(v["A"], 18), casimir_B=mp.nstr(v["B"], 18),
                         D_u_A=mp.nstr(v["z"]+v["A"], 18), D_u_B=mp.nstr(v["z"]+v["B"], 18))
    print("a", a, "beta", beta, "eps", eps, res[str(eps)], flush=True)
json.dump(res, open(_P(f"out/v3_ray_a{sys.argv[1]}_b{sys.argv[2]}{'_gam' if gam else ''}.json"), "w"), indent=1)
