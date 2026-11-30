"""Gamma-only control (perfect ladder in u): (i) direct sums over the computed control zeros against the closed form of the ladder heat kernel;
(ii) eps -> 0 constants in t and u from the ray formula with beta = 0.2 (sector free of complex solutions of theta_a = pi n); (iii) check at finite eps.
Output data/ctrl_limits.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, flint
from flint import arb
import exact
flint.ctx.prec = 200
out = {}
for a in ('2', '1'):
    rail = exact.Rail('gam', a); d = {}
    ver = json.load(open(_P(f'../data/verify_hk_gam_a{a}.json')))['rows']
    rows = []
    for row in ver:
        e = arb(row['eps']); q = (-e).exp()
        closed = (((-e/2).exp()*(1 + q)/(2*(1 - q)**2)) if row['rail'] == 'A' else q/(1 - q)**2) - 1/e**2      # sum (n+1/2) x^(n+1/2), sum n x^n
        ex = exact.ray_integral(rail, 't', row['eps'], 0.2, 130/row['eps'])
        rows.append(dict(eps=row['eps'], rail=row['rail'], D_u_direct=row['D_u_direct'], minus_closed_form=float(arb(row['D_u_direct']) - closed),
                         D_t_direct=row['D_t_direct'], D_t_direct_minus_ray_beta0p2=float(arb(row['D_t_direct']) - ex['+' if row['rail'] == 'A' else '-'])))
    d['finite_eps'] = rows
    for G in ('tz', 'uz'):
        r = exact.ray_integral(rail, G, 0, 0.2, 2.0e4)
        d[G + '_A'] = r['+'].str(30, radius=False); d[G + '_B'] = r['-'].str(30, radius=False)
    d['uz_A_minus_1_24'] = float(arb(d['uz_A']) - arb(1)/24); d['uz_B_plus_1_12'] = float(arb(d['uz_B']) + arb(1)/12)
    out[a] = d; print(a, json.dumps(d, indent=1))
json.dump(out, open(_P('../data/ctrl_limits.json'), 'w'), indent=1)
