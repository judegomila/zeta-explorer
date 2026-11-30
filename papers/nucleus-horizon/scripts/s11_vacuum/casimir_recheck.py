"""Independent subdivision for the finite panels of casimir.py (Gauss-Legendre, panels refined 3x) -> stability of the finite part."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
sys.argv = [sys.argv[0]]
from vlib import *
from mpmath import quad, nstr, linspace
import importlib.util
src = open(_P('casimir.py')).read().split("out = {}")[0]
exec(src)
mp.dps = 60
ref = {}
for f in ['out/casimir_0.json', 'out/casimir_0.5_2.json']: ref.update(json.load(open(f)))
out = {}
for astr in ['0', '0.5', '2']:
    a = mpf(astr); c1, c2, extra = coeffs(a)
    rem = lambda y: Lp(y, a) - asym(y, a, c1, c2, extra)
    I0 = quad(lambda y: y*Lp(y, a), linspace(0, 1, 13), method='gauss-legendre')
    pts = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128]; fine = []
    for p, q in zip(pts[:-1], pts[1:]): fine += [mpf(p) + (q-p)*mpf(k)/3 for k in range(3)]
    fine.append(mpf(128))
    I1 = quad(lambda y: y*rem(y), fine, method='gauss-legendre')
    r = ref['a=' + astr]
    out[astr] = dict(dI0=nstr(abs(I0 - mpf(r['I0'])), 3), dI1=nstr(abs(I1 - mpf(r['I1'])), 3))
    print(astr, out[astr])
json.dump(out, open(_P('out/casimir_recheck.json'), 'w'), indent=1)
