"""Check of the heat-kernel constant of the smooth part: int_0^inf t exp(-eps t) theta_a'(t)/pi dt
 = (1 - gamma_E - log(2 pi eps))/(2 pi eps^2) - R_sm log(eps) + Sm_HK + o(1).   Output data/smooth_check.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, flint
from flint import arb, acb
import exact
flint.ctx.prec = 200
C = json.load(open(_P('../data/constants.json'))); out = {}
for a in ('2', '1', '0.5', '0.25'):
    rail = exact.Rail('xi', a); rows = []
    for eps in (1e-3, 1e-4, 1e-5):
        e = arb(eps); xs, ws = exact.gl(48); tot = arb(0)
        bps = exact.breakpoints(150/eps, r1=0.125, ratio=1.3)
        for j in range(len(bps) - 1):
            lo, hi = arb(bps[j]), arb(bps[j+1]); h = (hi - lo)/2; m = (hi + lo)/2
            for k in range(48):
                t = m + h*xs[k]; tot += ws[k]*h*t*(-e*t).exp()*rail.dtheta(acb(t)).real
        val = tot/arb.pi() - (1 - arb.const_euler() - (2*arb.pi()*e).log())/(2*arb.pi()*e*e) + arb(C[a]['R_sm'])*e.log()
        rows.append(dict(eps=eps, remainder=val.str(20, radius=False), minus_Sm_HK=float(val - arb(C[a]['Sm_HK']))))
    out[a] = dict(Sm_HK=C[a]['Sm_HK'], rows=rows); print(a, out[a])
json.dump(out, open(_P('../data/smooth_check.json'), 'w'), indent=1)
