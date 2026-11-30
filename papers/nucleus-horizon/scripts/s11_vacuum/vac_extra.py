import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, sqrt, catalan, glaisher, findroot, nstr
mp.dps = 40
R = json.load(open(_P("vac_main.json"))); out = {}
def put(k, v): out[k] = nstr(v, 36); print(f"{k:60s} {nstr(v, 36)}")
res = -1/(48*pi)
zs = mpf(R["Z_S'(0)"]); zb = mpf(R["Zbar'(0)"]) - res          # pole term -1/(48 pi (s+1)) restored: d/ds at 0 = +1/(48 pi)
put("Z_S'(0) - (log 2 - (1/2) log|zeta(1/2)|)", zs - (log(2) - log(abs(zeta(mpf(1)/2)))/2))
put("Zbar'(0) full", zb)
put("Zbar'(0) - (1/2) log(2^(3/4) sqrt(pi)/Gamma(1/4))", zb - log(2**(mpf(3)/4)*sqrt(pi)/gamma(mpf(1)/4))/2)
put("Zbar(0) full = Zbar_FP(0) + Res", mpf(R["Zbar(0)   (smooth/archimedean part)"]) + res)
fpb = mpf(R["FP Zbar(-1)"])
put("FP Zbar(-1) - [(1+log2-12logA)/(48pi) - G/(2pi^2)]", fpb - ((1 + log(2) - 12*log(glaisher))/(48*pi) - catalan/(2*pi**2)))
put("FP Z(-1) - [I/pi + (1+log2-12logA)/(48pi) - G/(2pi^2)]", mpf(R["direct FP Z(-1)"]) - (mpf(R["I = int_{1/2}^inf log|zeta|"])/pi + (1 + log(2) - 12*log(glaisher))/(48*pi) - catalan/(2*pi**2)))
def xi(s): return (s-1)*pi**(-s/2)*gamma(s/2+1)*zeta(s)
t1 = findroot(lambda t: xi(mpc(1, t)).real, 14); put("first zero t_1 of A_1/2", t1)
tb = findroot(lambda t: xi(mpc(1, t)).imag, 21); put("first positive zero of B_1/2", tb)
json.dump(out, open(_P("vac_extra.json"), "w"), indent=1)
