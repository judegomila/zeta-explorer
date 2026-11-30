# cross-check with the first 10^6 ordinates (Odlyzko, 9 decimals), smooth cutoff + exact smooth density
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import re, json
from mpmath import mp, mpf, mpc, psi, log, pi, erfc, quad, nstr
mp.dps = 30
import sys, numpy as _np
# usage: vac_1e6.py zeros1e6.npy   (first 10^6 zeta zeros, float64 .npy; see scripts/common/make_zeros.py)
gam = [repr(float(x)) for x in _np.load(sys.argv[1]).ravel()]
assert len(gam) == 10**6, len(gam)
T0, D = mpf(300000), mpf(33000)
w = lambda t: erfc((t - T0)/D)/2
S0 = S1 = Sd = mpf(0)
for s in gam:
    g = mpf(s); wg = w(g); S0 += wg; S1 += g*wg; Sd -= log(g)*wg
thp = lambda t: psi(0, mpc(0.25, t/2)).real/2 - log(pi)/2
pts = [0, mpf(1)/4, 1, 10, 100, 1000, 10000] + [mpf(v) for v in range(20000, 600001, 10000)]
I0 = quad(lambda t: w(t)*thp(t)/pi, pts); I1 = quad(lambda t: t*w(t)*thp(t)/pi, pts); Id = quad(lambda t: -log(t)*w(t)*thp(t)/pi, pts)
R = {"N": len(gam), "T0": str(T0), "D": str(D), "sum_w": nstr(S0, 25), "sum_gamma_w": nstr(S1, 25),
     "Z_S(0)": nstr(S0 - I0, 20), "Z_S(-1)": nstr(S1 - I1, 20), "Z_S'(0)": nstr(Sd - Id, 20)}
print(json.dumps(R, indent=1)); json.dump(R, open(_P("vac_1e6.json"), "w"), indent=1)
