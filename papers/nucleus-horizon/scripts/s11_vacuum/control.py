"""Control with zeros off the line: X_c(z) = Xi(z) (z^2 - r^2)(z^2 - conj(r)^2) / ((z^2 - g1^2)(z^2 - g2^2)),
g1, g2 = first two zeta zero ordinates, r = (g1+g2)/2 + i b, b = 0.4.  Real entire, even; zeros g1, g2 replaced by a quartet with displacement b.
Tested at thickness a = 0.2 < b (not Hermite-Biehler) and a = 0.6 > b (Hermite-Biehler)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from vlib import *
from mpmath import zetazero, quad, nstr, matrix, lu_solve, findroot, diff, linspace
mp.dps = 40
g1 = im(zetazero(1)); g2 = im(zetazero(2)); b = mpf('0.4'); r = mpc((g1+g2)/2, b)
def Xc(z): return Xi(z)*(z*z - r*r)*(z*z - conj(r)**2)/((z*z - g1*g1)*(z*z - g2*g2))
out = {}
c0 = 2*quad(lambda t: re(Xc(t))**2, [0, 2, 4, 8, 12, 14.5, 17, 19, 22, 26, 32, 40, 60, 90, 130])
for astr in ['0.2', '0.6']:
    a = mpf(astr)
    E = lambda z: Xc(z + 1j*a); Es = lambda z: Xc(z - 1j*a)
    A = lambda t: re(E(t)); B = lambda t: -im(E(t))          # E = A - iB on the real axis
    def K(w, z): return (conj(E(w))*E(z) - conj(Es(w))*Es(z))/(2j*pi*(conj(w) - z))
    def Kd(t): return (diff(B, t)*A(t) - diff(A, t)*B(t))/pi
    R = {}
    # generic identities
    brk = [0, 2, 4, 8, 12, 14.5, 17, 19, 22, 26, 32, 40, 60, 90, 130]
    NA = 2*quad(lambda t: A(t)**2, brk); NB = 2*quad(lambda t: B(t)**2, brk)
    R['NA_minus_NB_rel_err_vs_int_Xc2'] = nstr(abs(NA - NB - c0)/c0, 3)
    t = mpf('9.3'); k1 = Kd(t); k2 = re(K(t + mpf(10)**(-15)*1j, t + mpf(10)**(-15)*1j))
    R['kernel_diag_rel_err'] = nstr(abs(k1-k2)/abs(k1), 3)
    # stored energy sign
    mp.dps = 20
    mn = min(((Kd(mpf(i)/20)/abs(E(mpf(i)/20))**2*pi), mpf(i)/20) for i in range(1, 801))
    R['min_phase_derivative_on_0..40'] = (nstr(mn[0], 8), nstr(mn[1], 6))
    mnm = min((((Kd(x)*pi/4 + A(x)*B(x)/(4*x))/2/abs(E(x))**2), x) for x in [mpf(i)/20 for i in range(1, 801)])
    mne = min((((Kd(x)*pi/4 - A(x)*B(x)/(4*x))/2/abs(E(x))**2), x) for x in [mpf(i)/20 for i in range(1, 801)])
    R['min_Wm_over_absE2'] = (nstr(mnm[0], 8), nstr(mnm[1], 6)); R['min_We_over_absE2'] = (nstr(mne[0], 8), nstr(mne[1], 6))
    # Parseval on the real zeros of A: F = sum c_j K(w_j,.), 9 nodes, decay |F/E| ~ t^-5
    mp.dps = 40
    k0 = 4; npts = 2*k0 + 1
    ws = [mpc(mpf(12) + mpf(10)*j/(npts-1), mpf('0.5') + mpf('0.2')*((3*j) % 4)) for j in range(npts)]
    mp.dps = 80
    M = matrix(2*k0, 2*k0); rhs = matrix(2*k0, 1)
    for k in range(k0):
        for j in range(npts):
            v1 = conj(E(ws[j]))*conj(ws[j])**k; v2 = conj(Es(ws[j]))*conj(ws[j])**k
            if j < npts-1: M[k, j] = v1; M[k0+k, j] = v2
            else: rhs[k] = -v1; rhs[k0+k] = -v2
    sol = lu_solve(M, rhs); cs = [sol[j] for j in range(npts-1)] + [mpc(1)]
    F = lambda z: sum(c*K(w, z) for c, w in zip(cs, ws))
    gram = re(sum(cs[i]*conj(cs[j])*K(ws[i], ws[j]) for i in range(npts) for j in range(npts)))
    mp.dps = 25
    qd = quad(lambda t: abs(F(t))**2/abs(E(t))**2, linspace(-400, -40, 19) + linspace(-39, 40, 80)[0:] + linspace(60, 400, 18), method='gauss-legendre')
    # real zeros of A by sign changes on (-400, 400)
    zs = []; step = mpf(1)/20; x = -mpf(400); fa = A(x)
    while x < 400:
        y = x + step; fb = A(y)
        if fa*fb < 0: zs.append(findroot(A, (x, y), solver='anderson'))
        x = y; fa = fb
    sA = sum(abs(F(z))**2/Kd(z) for z in zs)
    R['parseval'] = dict(n_real_zeros_of_A=len(zs), gram_form=nstr(gram, 15), quadrature_int_absF2_over_absE2=nstr(qd, 15), sum_on_real_A_zeros=nstr(sA, 15),
                         rel_gap_sum_vs_quadrature=nstr((sA - qd)/qd, 6), rel_gap_gram_vs_quadrature=nstr((gram - qd)/qd, 6))
    mp.dps = 40
    out['a=' + astr] = R; print(astr, json.dumps(R, indent=1))
json.dump(out, open(_P('out/control.json'), 'w'), indent=1)
