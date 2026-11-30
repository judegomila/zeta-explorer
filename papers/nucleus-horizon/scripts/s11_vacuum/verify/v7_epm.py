"""V7. Owner's even/odd boundary energies E_+, E_- (BRIDGE-RESEARCH.md section 3; MODEL_SPEC 3.4) at parameters not used before.
Checks E_+ - E_- = W_h(t)/h, and reports E_-/E_+, E_+ against W_h/h (the 'vacuum' pairing P11)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
import mpmath as mp
mp.mp.dps = 45
half = mp.mpf(1)/2
def xi(s): return s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
def xild(s): return 1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s, derivative=1)/mp.zeta(s)
out = []
for a, h, t in [('0.8', '0.3', '0'), ('0.8', '0.3', '7.3'), ('0.8', '0.3', '25'), ('1.5', '1.1', '14.5'), ('0.8', '0.75', '0'), ('3', '0.2', '0')]:
    a_ = mp.mpf(a); h_ = mp.mpf(h); t_ = mp.mpf(t)
    U = lambda r: xi(half + a_ + 1j*r)
    Pd = lambda r: mp.re(xild(half + a_ + 1j*r))*abs(U(r))**2/a_
    Pc = lambda r1, r2: mp.im(mp.conj(U(r1))*U(r2))/(a_*(r2-r1))
    def om(r):
        c = mp.cos(mp.pi*h_/a_); x = mp.pi*r/a_
        return mp.pi*r*mp.sin(mp.pi*h_/a_)*mp.sinh(x)/(a_*h_*(mp.cosh(x)+c)**2)
    def e(r, sgn):
        Dm = Pd(t_-r); Dp = Pd(t_+r); C = Pc(t_-r, t_+r)
        return om(r)*(Dm + Dp + sgn*2*C)/4
    pts = [0, 0.5, 1, 2, 4, 8, 16, 32, 64]
    Ep = mp.quad(lambda r: e(r, 1), pts); Em = mp.quad(lambda r: e(r, -1), pts)
    mass = mp.quad(om, pts)
    s = half + h_ + 1j*t_
    W = abs(xi(s))**2*mp.re(xild(s))
    out.append(dict(a=a, h=h, t=t, Eplus=mp.nstr(Ep, 35), Eminus=mp.nstr(Em, 35), W_over_h=mp.nstr(W/h_, 35),
                    identity_rel=mp.nstr((Ep-Em-W/h_)/(W/h_), 5), Em_over_Ep=mp.nstr(Em/Ep, 10), mass_minus_1=mp.nstr(mass-1, 5)))
    print(out[-1], flush=True)
json.dump(out, open(_P('out/v7_epm.json'), 'w'), indent=1)
