"""V9. Point values: R_A, R_B = (W +- A B/z)/2 at z = 10 (rails away from resonance); K_a(0,0), K_a(ia,ia)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
from vfy import *
import json
ctx.prec = 200
out = {}
for a in ['0.5', '0.75', '2']:
    aa = arb(a); z = arb(10)
    x, ld = xi_and_logder(acb(half()+aa, z)) if a != '0.5' else xi_and_logder(acb(half()+aa, z))
    A = x.real; B = x.imag; W = (x.real**2 + x.imag**2)*ld.real
    RA = (W + A*B/z)/2; RB = (W - A*B/z)/2
    out[a] = dict(RA=S(RA, 30), RB=S(RB, 30), ratio=S(RB/RA, 12))
    if a != '0.5':
        x0, l0 = xi_and_logder(acb(half()+aa))
        K00 = x0.real**2*l0.real/arb.pi()
        Kia = (xi(acb(half()+2*aa)).real**2 - xi(acb(half())).real**2)/(4*arb.pi()*aa)
        out[a].update(K00=S(K00, 30), Kiaia=S(Kia, 30), ratioK=S(Kia/K00, 12))
print(json.dumps(out, indent=1)); json.dump(out, open(_P('out/v9_point.json'), 'w'), indent=1)
