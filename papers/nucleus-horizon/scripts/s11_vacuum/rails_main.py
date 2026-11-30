"""Single-rail energies of (A_a, B_a) for X in {xi, dh, disp}. Usage: rails_main.py <func>
Writes out/rails_<func>.json.  All integrals: composite Gauss-Legendre (40 nodes/panel), 400-bit midpoint arithmetic."""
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
name = sys.argv[1]; X = FUNCS[name]
NG = 40
def panel_len(a):
    if a == 0: return arb(1)
    af = float(a)
    if name == 'xi': p = min(1.0, 2*af)
    elif name == 'disp': p = min(1.0, 2*af, 2*abs(af-0.2))
    else: p = 1.0 if af >= 1 else (0.25 if af >= 0.5 else 0.1)
    return arb(str(p))
def run(a_str, Tmax, snaps, leb_only=False):
    a = arb(a_str); P = panel_len(a); npan = int(round(Tmax/float(P)))
    acc = dict(AA=arb(0), BB=arb(0), ABp=arb(0), mApB=arb(0), ABt=arb(0), C=arb(0), J=arb(0), Tlen=arb(0))
    out = {'a': a_str, 'panel': float(P), 'Tmax': Tmax, 'snap': {}}
    t0 = time.time()
    for k in range(npan):
        lo = P*k; hi = P*(k+1)
        for t, w in panel_nodes(lo, hi, NG):
            z = acb(t, a); E = mid(X(z)); A = E.real; B = -E.imag
            acc['AA'] += w*A*A; acc['BB'] += w*B*B
            if a_str != '0':
                acc['ABt'] += w*A*B/t
                if not leb_only:
                    Ep = dX(X, z); Ap = Ep.real; Bp = -Ep.imag
                    acc['ABp'] += w*A*Bp; acc['mApB'] += -w*Ap*B
                    m2 = A*A + B*B
                    acc['C'] += w*(A*A - B*B)/m2; acc['J'] += w*B*B/(t*t*m2)
            for kk in acc: acc[kk] = acc[kk].mid()
        Tnow = float(hi)
        for s in snaps:
            if abs(Tnow - s) < 1e-9:
                out['snap'][str(s)] = {'C': s40(acc['C']), 'J': s40(acc['J'])}
    # whole line = 2 x half line (all integrands even in t)
    for kk in ('AA', 'BB', 'ABp', 'mApB', 'ABt'): out['R_' + kk] = s40(2*acc[kk])
    out['seconds'] = time.time() - t0
    # point values
    if a_str != '0':
        E0 = mid(X(acb(0, a))); dE0 = dX(X, acb(0, a))   # X(ia) real; X'(ia) imaginary
        A0 = E0.real; Bp0 = -dE0.imag
        L = Bp0/A0
        out['A0'] = s40(A0); out['L_a'] = s40(L); out['W0'] = s40(A0*Bp0)
        out['K00'] = s40(A0*Bp0/arb.pi())
        X2 = mid(X(acb(0, 2*a))).real; X0 = mid(X(acb(0, 0))).real
        out['K_ia_ia'] = s40((X2*X2 - X0*X0)/(4*arb.pi()*a))
        out['X0'] = s40(X0); out['X_2ia'] = s40(X2)
    print(name, a_str, 'done', out['seconds'], flush=True)
    return out
res = {}
res['0'] = run('0', 120, [], leb_only=True)
for a_str in ['2', '1', '0.5', '0.25', '0.1']:
    res[a_str] = run(a_str, 120, [25, 50, 100, 120])
    json.dump(res, open(_P(f'out/rails_{name}.json'), 'w'), indent=1)
for a_str in ['4', '8', '0.01']:
    res[a_str] = run(a_str, 170, [], leb_only=True)
json.dump(res, open(_P(f'out/rails_{name}.json'), 'w'), indent=1)
