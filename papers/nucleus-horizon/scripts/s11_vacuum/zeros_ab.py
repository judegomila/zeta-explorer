import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, time
from vlib import *
mp.dps = 50
a = mpf(sys.argv[1]); T = mpf(sys.argv[2]); off = mpf(sys.argv[3])
t0 = time.time()
z = phase_zeros(a, T, off)
json.dump([str(x) for x in z], open(_P('out/zeros_a%s_off%s.json' % (sys.argv[1], sys.argv[3])), 'w'))
print(sys.argv[1:], len(z), z[:3], time.time() - t0)
