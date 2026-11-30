"""(a) Steiner identity with its boundary term, exact on a window: int F^2 = -[F^3]/3 + sum (1/12 + F_n^2).
(b) Abel sums of the rung displacements delta_n = -S_a(t_n) (weights exp(-eps u_n)), against the value implied by
    V = -B_2(alpha)/2 + A_x + v/2 with V from the contour formula (v3_ray)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance'), ('out/', 's12_balance/verify/out'), ('', 's12_balance/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import numpy as np, json
V = {2: 0.001824129739382002, 3: 0.00042044224087297940}
Vray = {(2, "A"): 0.146453389621785, (2, "B"): -0.155136097517305, (3, "A"): 0.00449171322224091, (3, "B"): -0.0472462234457151}
lat = {"A": 1/24, "B": -1/12}
out = {}
for a in (2, 3):
    z = np.load(_P(f"out/z_a{a}_lo.npz"))
    for nm in ("A", "B"):
        u, S = z[nm + "_u"], z[nm + "_S"]
        lo, hi = 1500.3, 10000.7
        p = u[(u > lo) & (u < hi)]; e = np.concatenate(([lo], p, [hi])); k = np.arange(len(e) - 1)
        A_ = k - (e[:-1] - lo); B_ = k - (e[1:] - lo)
        intF2 = np.sum((A_**3 - B_**3) / 3)
        Fn = (np.arange(1, len(p) + 1) - 0.5) - (p - lo)
        st = intF2 - (-(B_[-1]**3 - A_[0]**3) / 3 + np.sum(1/12 + Fn**2))
        Ax = {eps: float(np.sum(-S * np.exp(-eps * u))) for eps in (0.04, 0.02, 0.01, 0.005)}
        implied = Vray[(a, nm)] - lat[nm] - V[a] / 2
        print(f"a={a} rail {nm}: Steiner residual (window length {hi-lo:.0f}) {st:+.2e};  A_x(eps) {Ax};  implied limit {implied:+.9f}; linear prime part alone: {0.00540647838265771 if a == 2 else 0.00286175405107917:+.9f}")
        out[f"a{a}_{nm}"] = dict(steiner_residual=float(st), A_x=Ax, implied_limit=implied)
json.dump(out, open(_P("out/v5_steiner_disp.json"), "w"), indent=1)
