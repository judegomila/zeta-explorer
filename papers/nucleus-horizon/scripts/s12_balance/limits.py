"""Small-eps behaviour of the fluctuation parts D_t(eps), D_u(eps), and of the regularised count C(eps) = sum exp(-eps u_n) - exp(-eps u0)/eps,
from the contour-rotation formula (exact.py); no zeros are used.  Usage: limits.py kind a -> data/limits_{kind}_a{a}.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, math, flint
from flint import arb
import exact
flint.ctx.prec = 220
kind = sys.argv[1]; a = sys.argv[2]; beta = 0.8
rail = exact.Rail(kind, a); out = dict(kind=kind, a=a, beta=beta, rows=[])
for eps in (4e-2, 2e-2, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8, 1e-12, 1e-16, 1e-20):
    row = dict(eps=eps)
    for G in ('t', 'u', 'cnt'):
        r = exact.ray_integral(rail, G, eps, beta, 130/eps/math.cos(beta))
        row[G + '_A'] = r['+'].str(30, radius=False); row[G + '_B'] = r['-'].str(30, radius=False); row[G + '_lz'] = r['lz'].str(30, radius=False)
    out['rows'].append(row); print(json.dumps(row), flush=True)
if kind == 'gam' or float(a) > 1:
    row = dict(eps=0)
    for G in ('tz', 'uz'):
        r1 = exact.ray_integral(rail, G, 0, beta, 1e36); r2 = exact.ray_integral(rail, G, 0, 1.1, 1e36)
        row[G + '_A'] = r1['+'].str(30, radius=False); row[G + '_B'] = r1['-'].str(30, radius=False); row[G + '_lz'] = r1['lz'].str(30, radius=False)
        row[G + '_A_beta1.1'] = r2['+'].str(30, radius=False); row[G + '_B_beta1.1'] = r2['-'].str(30, radius=False)
    out['rows'].append(row); print(json.dumps(row), flush=True)
json.dump(out, open(_P(f'../data/limits_{kind}_a{a}.json'), 'w'), indent=1)
