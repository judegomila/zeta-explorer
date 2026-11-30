"""V1. Lebesgue rail energies. (i) direct quadrature with xi; (ii) independent route through the theta kernel
(Parseval): N_A = pi int psi^2 cosh^2(au), N_B = pi int psi^2 sinh^2(au), int A B' = (pi/2) int u psi^2 sinh(2au).
New parameters a = 0.3, 0.75, 3 (not used by RAILS/THEORY/VACUUM). Controls: DH, and xi with zeros 2,3 displaced by 0.35."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from vfy import *
ctx.prec = 420
which = sys.argv[1]
out = {}
AS = ['0.3', '0.75', '3']
def run(X, name, T, panel):
    res = {}
    f0 = lambda t: [ (X(t)*X(t)).real ]
    I0 = 2*integrate(f0, 0, T, panel)[0]
    res['I0'] = S(I0, 45)
    for a in AS:
        aa = arb(a)
        def f(t):
            z = acb(t) + I*aa
            E = X(z); dE = dX(X, z)
            A = E.real; B = -E.imag; dA = dE.real; dB = -dE.imag
            return [A*A, B*B, A*B, A*dB, -dA*B]
        NA, NB, AB, ABp, mApB = [2*v for v in integrate(f, 0, T, panel)]
        res[a] = dict(NA=S(NA, 45), NB=S(NB, 45), diff_minus_I0=S(NA-NB-I0, 6), intAB_odd_integrand_halfline=S(AB/2, 6),
                      ABp=S(ABp, 45), mApB=S(mApB, 45), halves_diff=S(ABp-mApB, 6), ratio=S(NB/NA, 15))
        print(name, a, res[a], flush=True)
    return res
if which == 'xi':
    out = run(Xi, 'xi', 130, 1)
elif which == 'dh':
    out = run(Xdh, 'dh', 130, '0.5')
elif which == 'disp':
    X, gs, g1, g2 = make_disp(2, 3, '0.35')
    out = run(X, 'disp', 130, '0.5'); out['gstar'] = S(gs, 30)
elif which == 'theta':
    import mpmath as mp
    mp.mp.dps = 60
    def psi(u):
        s = mp.mpf(0); n = 1
        while True:
            x = mp.pi*n*n*mp.exp(2*u)
            term = (2*mp.pi**2*n**4*mp.exp(mp.mpf(9)*u/2) - 3*mp.pi*n*n*mp.exp(mp.mpf(5)*u/2))*mp.exp(-x)
            s += term
            if x > 400: break
            n += 1
        return 4*s      # Xi(z) = int_0^inf psi(u) cos(zu) du
    # check normalisation: Xi(0) = xi(1/2)
    pts = [0, 0.25, 0.5, 1, 1.5, 2, 2.5, 3, 4]
    X0 = mp.quad(psi, pts)
    xihalf = mp.mpf(1)/2*(mp.mpf(1)/2-1)/2*mp.pi**(-mp.mpf(1)/4)*mp.gamma(mp.mpf(1)/4)*mp.zeta(mp.mpf(1)/2)
    out['Xi0_check'] = mp.nstr(X0 - xihalf, 5)
    I0 = mp.pi*mp.quad(lambda u: psi(u)**2, pts)
    out['I0'] = mp.nstr(I0, 45)
    out['intXiprime2'] = mp.nstr(mp.pi*mp.quad(lambda u: u*u*psi(u)**2, pts), 40)
    for a in AS:
        a_ = mp.mpf(a)
        NA = mp.pi*mp.quad(lambda u: psi(u)**2*mp.cosh(a_*u)**2, pts)
        NB = mp.pi*mp.quad(lambda u: psi(u)**2*mp.sinh(a_*u)**2, pts)
        ABp = mp.pi/2*mp.quad(lambda u: u*psi(u)**2*mp.sinh(2*a_*u), pts)
        out[a] = dict(NA=mp.nstr(NA, 45), NB=mp.nstr(NB, 45), ABp=mp.nstr(ABp, 45), diff_minus_I0=mp.nstr(NA-NB-I0, 5))
        print(a, out[a], flush=True)
json.dump(out, open(_P(f'out/v1_{which}.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
