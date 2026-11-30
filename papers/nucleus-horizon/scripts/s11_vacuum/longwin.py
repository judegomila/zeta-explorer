"""Long windows for the de Branges-weighted rail energies of xi: C(T) = int_0^T (A^2 - B^2)/|E|^2 dt = int_0^T cos 2 phi_a,
J(T) = int_0^T sin^2 phi_a / t^2 dt.  128-bit, 24-node panels.  Usage: longwin.py <a>"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, time
from rlib import *
setprec(160)
a_str = sys.argv[1]; a = arb(a_str); af = float(a_str)
P = arb(str(min(1.0, 2*af))); Tmax = 3000; npan = int(round(Tmax/float(P)))
snaps = [120, 250, 500, 1000, 1500, 2000, 2500, 3000]; out = {}
Cc = arb(0); J = arb(0)
for k in range(npan):
    for t, w in panel_nodes(P*k, P*(k+1), 24):
        E = mid(Xi(acb(t, a))); A = E.real; B = -E.imag; m2 = A*A + B*B
        Cc += w*(A*A - B*B)/m2; J += w*B*B/(t*t*m2); Cc = Cc.mid(); J = J.mid()
    T = float(P*(k+1))
    for s in snaps:
        if abs(T - s) < 1e-9:
            out[str(s)] = dict(C=s40(Cc), J=s40(J)); print(a_str, s, s40(Cc)[:25], s40(J)[:25], flush=True)
            json.dump(out, open(_P(f'out/longwin_{a_str}.json'), 'w'), indent=1)
