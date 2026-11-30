"""Finite-window form of the rung-averaged balance (THEORY.md 5.1):
   sum_{x_0 < x_m < x_M} E(x_m) - int_{x_0}^{x_M} E(x) dx = - int F^2 dx - [G F],   E = -G,
   E_eps(y) = sum_{x_n > y} (x_n - y) e^{-eps (x_n - y)} - 1/eps^2.   Usage: rung_balance.py a rail"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, math, numpy as np
a = sys.argv[1]; rail = sys.argv[2]; off = 0.5 if rail == 'A' else 0.0
d = np.load(_P('../data/spectra/bridge_a%s_hi.npz' % a)); x = d['x' + rail].astype(np.float64)
n = round(x[0] - off) + np.arange(len(x)); dl = x - (n + off)
M = 6000; step = 0.02
out = dict(a=float(a), rail=rail, M=M, grid_step=step)
def E(y, eps):
    K = int(40/eps); idx = np.searchsorted(x, y, side='right'); acc = np.zeros(len(y))
    for j in range(K):
        g = x[idx + j] - y; acc += g*np.exp(-eps*g)
    return acc - 1/eps**2
L = x[M] - x[0]
lo = (n[:M] + off + 0.5) - x[:M]; hi = (n[:M] + off + 0.5) - x[1:M+1]
J = ((lo**3 - hi**3)/3).sum()/L
rows = {}
for eps in (0.02, 0.01):
    Er = E(x[1:M], eps)                                   # origins at the interior rungs
    ng = int(L/step); yg = x[0] + (np.arange(ng) + 0.5)*(L/ng)   # midpoint rule (E is piecewise smooth with kinks at rungs)
    Eg = E(yg, eps)
    Eends = E(np.array([x[0], x[M]]), eps)
    GF = (-Eends[1])*(-dl[M] - 0.5) - (-Eends[0])*(-dl[0] + 0.5)
    lhs = Er.sum()/L - Eg.mean()
    rows[eps] = dict(rung_sum_over_L=float(Er.sum()/L), origin_mean=float(Eg.mean()), lhs=float(lhs), boundary_GF_over_L=float(GF/L),
                     lhs_plus_J_plus_boundary=float(lhs + J + GF/L))
out['J_window'] = float(J); out['rows'] = {str(k): v for k, v in rows.items()}
out['residual_extrapolated'] = float((4*rows[0.01]['lhs_plus_J_plus_boundary'] - rows[0.02]['lhs_plus_J_plus_boundary'])/3)
json.dump(out, open(_P('out/rung_balance_a%s_%s.json' % (a, rail)), 'w'), indent=1); print(json.dumps(out, indent=1))
