"""Finite-eps check of the contour-rotation identity against direct sums over the computed rail zeros.
D_t(eps) = sum t_n exp(-eps t_n) - int_0^inf t exp(-eps t) theta_a'(t)/pi dt
D_u(eps) = sum u_n exp(-eps u_n) - int_{u0}^inf u exp(-eps u) du,   u = theta_a/pi
Usage: verify_hk.py kind a  -> data/verify_hk_{kind}_a{a}.json"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, math, flint
from flint import arb, acb
import exact
flint.ctx.prec = 150
kind = sys.argv[1]; a = sys.argv[2]
D = '../data/' if len(sys.argv) < 4 else sys.argv[3]
rail = exact.Rail(kind, a)
def load(p):
    L = [l.split() for l in open(p)]
    return [arb(x[0]) for x in L], [arb(x[1]) for x in L]
def smooth_t(eps):
    eps = arb(eps); xs, ws = exact.gl(48); tot = arb(0)
    bps = exact.breakpoints(120/float(eps), r1=0.125, ratio=1.3)
    for j in range(len(bps) - 1):
        lo, hi = arb(bps[j]), arb(bps[j+1]); h = (hi - lo)/2; m = (hi + lo)/2
        for k in range(48):
            t = m + h*xs[k]
            tot += ws[k]*h*t*(-eps*t).exp()*rail.dtheta(acb(t)).real
    return (tot/arb.pi()).mid()
out = dict(kind=kind, a=a, rows=[])
tag = sys.argv[4] if len(sys.argv) > 4 else 'lo'
EPS = [float(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else (0.01, 0.015, 0.02, 0.04)
zeros = {r: load(_P(f'{D}{kind}_a{a}_{tag}_{r}.txt')) for r in 'AB'}
for eps in EPS:
    e = arb(eps)
    sm = smooth_t(eps); u0 = arb(rail.u0)
    smu = (-e*u0).exp()*(u0/e + 1/e**2)
    ex_t = exact.ray_integral(rail, 't', eps, 0.8, 120/eps/math.cos(0.8))
    ex_u = exact.ray_integral(rail, 'u', eps, 0.8, 120/eps/math.cos(0.8))
    for r, sgn in (('A', '+'), ('B', '-')):
        ts, us = zeros[r]
        dt = sum((t*(-e*t).exp() for t in ts), arb(0)) - sm
        du = sum((u*(-e*u).exp() for u in us), arb(0)) - smu
        row = dict(eps=eps, rail=r, lz_t=ex_t['lz'].str(25, radius=False), lz_u=ex_u['lz'].str(25, radius=False), D_t_direct=dt.str(30, radius=False), D_t_exact=ex_t[sgn].str(30, radius=False), diff_t=float(dt - ex_t[sgn]),
                   D_u_direct=du.str(30, radius=False), D_u_exact=ex_u[sgn].str(30, radius=False), diff_u=float(du - ex_u[sgn]))
        out['rows'].append(row); print(json.dumps(row), flush=True)
json.dump(out, open(_P(f'{D}verify_hk_{kind}_a{a}.json'), 'w'), indent=1)
