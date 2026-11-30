# toy canonical system: check  int A^2/gam - int gam B^2 = A(0,z) B(0,z)/z  (two-rail energy difference), equality at resonances
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
c = 3.0; T = 11.0
gam = lambda t: np.exp(c*t)
def run(z):
    # y = (A, B, UA(t..T), UB(t..T)); integrate backwards from T with the L2 (Weyl) solution A->1, B->0
    def f(t, y):
        A, B = y[0], y[1]
        return [z*gam(t)*B, -(z/gam(t))*A, -A*A/gam(t), -gam(t)*B*B]
    y0 = [1.0, z/(c*gam(T)), 1/(c*gam(T)), 0.0]
    s = solve_ivp(f, [T, 0.0], y0, method="DOP853", rtol=1e-13, atol=1e-18)
    return s.y[:, -1]
out = []
for z in [0.3, 1.0, 2.5, 4.0, 7.0]:
    A, B, UA, UB = run(z)
    out.append({"z": z, "A0": A, "B0": B, "U_A": UA, "U_B": UB, "U_A-U_B": UA-UB, "A0*B0/z": A*B/z, "defect": UA-UB-A*B/z})
    print(out[-1])
# resonances: zeros of A(0,z) and of B(0,z)
zs = np.linspace(0.05, 12, 400); Av = [run(z)[0] for z in zs]; Bv = [run(z)[1] for z in zs]
res = []
for vals, name, idx in [(Av, "A", 0), (Bv, "B", 1)]:
    for i in range(len(zs)-1):
        if vals[i]*vals[i+1] < 0 and len([r for r in res if r["zero of"] == name]) < 3:
            z0 = brentq(lambda z: run(z)[idx], zs[i], zs[i+1], xtol=1e-13)
            A, B, UA, UB = run(z0)
            res.append({"zero of": name, "z": z0, "U_A": UA, "U_B": UB, "U_A/U_B - 1": UA/UB - 1}); print(res[-1])
A, B, UA, UB = run(1e-6); print("z->0:", UA, UB, "U_B/U_A", UB/UA)
json.dump({"gamma": "exp(3t)", "generic": out, "resonances": res, "z=1e-6": {"U_A": UA, "U_B": UB}}, open(_P("vac_equipartition.json"), "w"), indent=1)
