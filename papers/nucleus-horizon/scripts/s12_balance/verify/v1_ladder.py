"""Perfect ladder facts (i)-(iv), shifted ladder, prime sums v_a and P_a. mpmath 30 digits."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance'), ('out/', 's12_balance/verify/out'), ('', 's12_balance/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from mpmath import mp, mpf, zeta, pi, quad, primezeta, frac, nsum, inf, exp, log
mp.dps = 30
out = {}
out["zeta(-1)"] = zeta(-1); out["int saw^2"] = quad(lambda x: (mpf(1)/2 - x)**2, [0, 1]); out["zeta(2)/(2pi^2)"] = zeta(2)/(2*pi**2)
out["zeta(-1)+zeta(2)/(2pi^2)"] = zeta(-1) + zeta(2)/(2*pi**2)
# heat kernel: sum n e^{-eps n} - 1/eps^2 = e^-eps/(1-e^-eps)^2 - 1/eps^2
for e in (mpf(1)/10, mpf(1)/1000): out[f"heat eps={e}"] = exp(-e)/(1-exp(-e))**2 - 1/e**2
B2 = lambda x: x*x - x + mpf(1)/6
saw = lambda x: mpf(1)/2 - frac(x)
for al in (mpf(1)/10, mpf(1)/4, mpf(1)/2, mpf(3)/4, mpf(1)):
    hz = zeta(-1, al)
    ac = quad(lambda x: saw(x)*saw(x+al), [0, 1-al, 1]) if al < 1 else quad(lambda x: saw(x)**2, [0, 1])
    out[f"alpha={al}"] = dict(hurwitz=hz, minusB2half=-B2(al)/2, autocorr=ac, sum=hz+ac)
def v(a): return sum(primezeta(r*(1+2*a))/r**2 for r in range(1, 200))/(2*pi**2)
def Pa(a):  # (1/pi) int_{1/2+a}^inf log zeta
    return quad(lambda x: log(zeta(x)), [mpf(1)/2+a, 3, 6, 12, 24, 48, 100])/pi
for a in (mpf(1), 2, 3): out[f"v_{a}"] = v(a); out[f"1/12+v_{a}"] = v(a) + mpf(1)/12; out[f"P_{a}"] = Pa(a)
def show(d, ind=""):
    for k, x in d.items():
        if isinstance(x, dict): print(ind + k); show(x, ind + "  ")
        else: print(ind + k, mp.nstr(x, 25))
show(out)
json.dump({k: (mp.nstr(x, 28) if not isinstance(x, dict) else {kk: mp.nstr(xx, 28) for kk, xx in x.items()}) for k, x in out.items()}, open(_P("out/v1_ladder.json"), "w"), indent=1)
