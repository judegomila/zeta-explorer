"""Quadrature leg of the Parseval check: int_R |F/E_a|^2 dt against the Gram form sum c_i conj(c_j) K(w_i,w_j); same F as identities.py."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from vlib import *
from mpmath import matrix, lu_solve, quad, linspace, nstr
mp.dps = 150; astr = sys.argv[1]; a = mpf(astr)
k0 = 10; npts = 2*k0 + 1
ws = [mpc(mpf(-3) + mpf(6)*j/(npts-1) + mpf(1)/7*((j*j) % 5), mpf('0.4') + mpf('0.13')*((3*j) % 7)) for j in range(npts)]
mp.dps = 150
EW = [EAB(w, a)[:2] for w in ws]
M = matrix(2*k0, 2*k0); rhs = matrix(2*k0, 1)
for k in range(k0):
    for j in range(npts):
        v1 = conj(EW[j][0])*conj(ws[j])**k; v2 = conj(EW[j][1])*conj(ws[j])**k
        if j < npts-1: M[k, j] = v1; M[k0+k, j] = v2
        else: rhs[k] = -v1; rhs[k0+k] = -v2
sol = lu_solve(M, rhs); cs = [sol[j] for j in range(npts-1)] + [mpc(1)]
gram = re(sum(cs[i]*conj(cs[j])*Kker(ws[i], ws[j], a) for i in range(npts) for j in range(npts)))
mp.dps = int(sys.argv[2])
def g(t):
    E = Xi(t + 1j*a); Es = conj(E)
    return abs(sum(cj*(conj(e[0])*E - conj(e[1])*Es)/(2j*pi*(conj(w) - t)) for cj, e, w in zip(cs, EW, ws))/E)**2
qd = quad(g, linspace(-60, 60, 241)) + quad(lambda t: g(t) + g(-t), linspace(60, 100, 41) + [110, 120, 140, 160, 200, 250, 300, 400])
print(max(abs(c) for c in cs)); out = dict(a=astr, dps=mp.dps, gram=nstr(gram, 35), quadrature=nstr(qd, 35), rel=nstr(abs(qd - gram)/gram, 3))
print(out); json.dump(out, open(_P('out/parseval_quad_a%s.json' % astr), 'w'), indent=1)
