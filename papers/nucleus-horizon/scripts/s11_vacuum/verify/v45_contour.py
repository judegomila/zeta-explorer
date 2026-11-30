"""V4/V5. Exact contour forms (mpmath).
(V4) int_R sin^2(phi_a)/t^2 dt = pi L_a - Re[pi i sum_{poles z0 of S_a in C_+} Res S_a / z0^2].
     Evaluated as 2 int_0^T sin^2 phi/t^2 dt (real axis) + 1/T - 2 Re[ i int_0^inf S(T+iy)/(2 (T+iy)^2) dy ]
     (the tail t > T is rotated onto the vertical ray; needs S_a analytic in Re z >= T, Im z > 0).
(V5) window difference of the de Branges-weighted rails, D_a(T) = int_0^T cos 2 phi_a dt = Re int_0^T S_a dt:
     0 < a < 1:  D_a(T) = (2 pi)^a T^(1-a) cos(pi a/2)/(1-a) + Im int_0^inf (S_a - G_a)(T + iy) dy,  G_a(z) = e^(i pi a/2) (z/2 pi)^(-a);
     a > 1:      D_a(T) = Im int_0^inf S_a(T + iy) dy.
     (rectangle [0,T] x [0,Y], Y -> inf; S_a - G_a is real on the imaginary axis; needs S_a analytic in the strip.)
Usage: v45_contour.py mode fn a T    mode in {sin2, win, rem};  fn in {xi, disp}"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
import mpmath as mp
mp.mp.dps = 50
mode, fn, a_s, T_s = sys.argv[1:5]
a = mp.mpf(a_s); T = mp.mpf(T_s)
half = mp.mpf(1)/2
def xi(s):
    if mp.re(s) < half: s = 1 - s
    return s*(s-1)/2*mp.exp(-(s/2)*mp.log(mp.pi) + mp.loggamma(s/2))*mp.zeta(s)
def Xi(z): return xi(half + 1j*z)
if fn == 'xi':
    X = Xi; poles = []
else:
    g1 = mp.im(mp.zetazero(2)); g2 = mp.im(mp.zetazero(3)); gs = (g1+g2)/2; b = mp.mpf('0.35')
    def X(z):
        z2 = z*z
        return Xi(z)*(z2-(gs+1j*b)**2)*(z2-(gs-1j*b)**2)/((z2-g1*g1)*(z2-g2*g2))
    poles = [gs + 1j*(b-a), -gs + 1j*(b-a)] if a < b else []
def Sm(z): return X(z - 1j*a)/X(z + 1j*a)
def G(z): return mp.exp(1j*mp.pi*a/2)*(z/(2*mp.pi))**(-a)
def U(t): return X(t + 1j*a)            # = conj of xi(1/2+a+it)-analogue; S = conj(U)/U on the real axis
def real_axis(f, T):
    pts = [mp.mpf(k) for k in range(0, int(T)+1)]
    if pts[-1] != T: pts.append(T)
    tot = mp.mpf(0)
    for lo, hi in zip(pts[:-1], pts[1:]):
        tot += mp.quad(f, mp.linspace(lo, hi, 3))
    return tot
ray_fin = [0, a/2, a, a+half, a+1, a+2, a+4, a+8, a+20, a+60]
def ray_int(f):
    """int_0^inf f(y) dy for f of algebraic decay: finite part by tanh-sinh; tail y = Y1/u evaluated at raised working
    precision (S - G cancels to relative size 1/y, and the nodes reach u ~ 10^-dps)."""
    Y1 = a + 60
    fin = mp.quad(f, ray_fin)
    wp = 7*mp.mp.dps
    def g(u):
        if u == 0: return mp.mpc(0)
        with mp.workdps(wp):
            y = Y1/u; v = f(y)*Y1/u**2
        return +v
    return fin + mp.quad(g, [0, mp.mpf(1)/4, half, 1])
out = dict(mode=mode, fn=fn, a=a_s, T=T_s)
if mode == 'sin2':
    L = -mp.im(mp.diff(X, 1j*a)/X(1j*a))
    def f(t):
        u = U(t)
        if t == 0: return L*L
        return (mp.im(u)/abs(u))**2/t**2
    Ire = 2*real_axis(f, T)
    ray = ray_int(lambda y: Sm(T+1j*y)/(2*(T+1j*y)**2))
    lhs = Ire + 1/T - 2*mp.re(1j*ray)
    pred = mp.mpf(0)
    for z0 in poles:
        res = X(z0 - 1j*a)/mp.diff(X, z0 + 1j*a)
        pred += -mp.re(mp.pi*1j*res/z0**2)
    out.update(L=mp.nstr(L, 40), piL=mp.nstr(mp.pi*L, 40), lhs=mp.nstr(lhs, 40), lhs_minus_piL=mp.nstr(lhs-mp.pi*L, 10),
               pole_prediction=mp.nstr(pred, 40), residual=mp.nstr(lhs-mp.pi*L-pred, 5), real_axis_part=mp.nstr(Ire, 40))
elif mode == 'win':
    def f(t):
        u = U(t); return mp.re(mp.conj(u)/u)
    D = real_axis(f, T)
    if a < 1:
        main = (2*mp.pi)**a*T**(1-a)*mp.cos(mp.pi*a/2)/(1-a)
        ray = ray_int(lambda y: Sm(T+1j*y) - G(T+1j*y))
    else:
        main = mp.mpf(0)
        ray = ray_int(lambda y: Sm(T+1j*y))
    rhs = main + mp.im(ray)
    out.update(D=mp.nstr(D, 40), rhs=mp.nstr(rhs, 40), diff=mp.nstr(D-rhs, 5), main_term=mp.nstr(main, 20), ray_part=mp.nstr(mp.im(ray), 20),
               evenrail=mp.nstr((T+D)/2, 30), oddrail=mp.nstr((T-D)/2, 30))
elif mode == 'rem':
    # remainder R_a(T) from the ray alone, for a list of T; compare with sin(2 phi)/(2 phi')
    mp.mp.dps = 25
    rows = []
    for Ts in sys.argv[4:]:
        T = mp.mpf(Ts)
        mainpow = (2*mp.pi)**a*T**(1-a)*mp.cos(mp.pi*a/2)/(1-a) if a != 1 else mp.pi**2
        if a < 1:
            R = mp.im(ray_int(lambda y: Sm(T+1j*y) - G(T+1j*y))); D = mainpow + R
        else:
            D = mp.im(ray_int(lambda y: Sm(T+1j*y))); R = D - mainpow
        u = U(T); S0 = mp.conj(u)/u
        phip = -mp.im(mp.diff(X, T+1j*a)/u)
        edge = mp.im(S0)/(2*phip)
        rows.append(dict(T=Ts, D=mp.nstr(D, 15), main=mp.nstr(mainpow, 15), R=mp.nstr(R, 12), edge=mp.nstr(edge, 12), R_minus_edge=mp.nstr(R-edge, 8),
                         odd_over_even=mp.nstr((T-D)/(T+D), 12)))
        print(rows[-1], flush=True)
    out['rows'] = rows
print(json.dumps(out, indent=1))
json.dump(out, open(_P(f'out/v45_{mode}_{fn}_a{a_s}_T{T_s}.json'), 'w'), indent=1)
