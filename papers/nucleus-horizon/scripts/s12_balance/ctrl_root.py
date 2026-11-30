"""Gamma-only control, B rail: complex solution t_c of theta_a(t) = 0 in the sector -0.8 < arg t < 0 and its contribution.
direct sum - ray formula = -2 Re G(t_c).  Output data/ctrl_root.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, flint, math
from flint import acb, arb
import exact
flint.ctx.prec = 200
out = {}
for a, guess in (('2', acb(4.5, -0.5)), ('1', acb(5.3, -0.5))):
    r = exact.Rail('gam', a); best = None
    for g in (guess, acb(4, -1), acb(5, -0.2), acb(6, -1), acb(3, -0.3), acb(5, -2)):
        t = g
        for _ in range(60):
            dt = r.theta(t)/r.dtheta(t); t = exact.mid(t - dt)
            if float(abs(dt)) < 1e-45: break
        if float(abs(r.theta(t))) < 1e-40 and float(t.real) > 0.1 and float(t.imag) < 0: best = t; break
    ver = json.load(open(_P(f'../data/verify_hk_gam_a{a}.json')))['rows']
    rows = []
    for row in ver:
        if row['rail'] != 'B': continue
        e = arb(row['eps']); G = (best*(-e*best).exp()).real*2
        rows.append(dict(eps=row['eps'], diff_t=row['diff_t'], minus_2ReG=float(-G), residual=float(arb(row['D_t_direct']) - arb(row['D_t_exact']) + G)))
    out[a] = dict(t_c=[best.real.str(30, radius=False), best.imag.str(30, radius=False)], two_Re_tc=(2*best.real).str(30, radius=False), checks=rows)
    print(a, out[a])
json.dump(out, open(_P('../data/ctrl_root.json'), 'w'), indent=1)
