"""Owner's even/odd boundary energies E_+(t,h), E_-(t,h) with boundary shift a (MODEL_SPEC 3.4), h = a/2.
Usage: epm.py <func>.  P_a(x,y) = Im(F(x) conj F(y)) / (a (y-x)), F(x) = X(x + i a); P_a(x,x) = -Im(F'(x) conj F(x))/a.
e_+- = (D_- + D_+ +- 2C)/4; E_+- = int_0^inf omega_{a,h}(r) e_+-(t,r) dr.  Panels a/4, 40 nodes, r <= 40 a."""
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
def run(a_str, t_str, hfrac=arb(1)/2):
    a = arb(a_str); h = a*hfrac; t = arb(t_str); PI = arb.pi()
    sn = (PI*h/a).sin(); cs = (PI*h/a).cos()
    def omega(r):
        ch = (PI*r/a).cosh(); sh = (PI*r/a).sinh()
        return PI*r*sn*sh/(a*h*(ch + cs)**2)
    def FP(x):
        z = acb(x, a); F = mid(X(z)); Fp = dX(X, z); return F, Fp
    Ep = arb(0); Em = arb(0); nrm = arb(0); P = a/4
    for k in range(160):
        for r, w in panel_nodes(P*k, P*(k+1), 40):
            Fm, Fmp = FP(t - r); Fq, Fqp = FP(t + r)
            Dm = -(Fmp*Fm.conjugate()).imag/a; Dq = -(Fqp*Fq.conjugate()).imag/a
            Cc = (Fm*Fq.conjugate()).imag/(a*2*r)
            om = omega(r)
            Ep += w*om*(Dm + Dq + 2*Cc)/4; Em += w*om*(Dm + Dq - 2*Cc)/4; nrm += w*om
            Ep = Ep.mid(); Em = Em.mid(); nrm = nrm.mid()
    z = acb(t, h); F = mid(X(z)); Fp = dX(X, z); Wh = -(Fp*F.conjugate()).imag
    return dict(a=a_str, h=s40(h), t=t_str, E_plus=s40(Ep), E_minus=s40(Em), diff=s40(Ep-Em), W_h_over_h=s40(Wh/h),
                rel_err=float(abs(Ep-Em-Wh/h)/abs(Wh/h)), omega_mass_minus_1=float(nrm-1), ratio_minus_over_plus=float(Em/Ep),
                P_a_tt=s40(-(mid(X(acb(t,a))).conjugate()*dX(X, acb(t,a))).imag/a))
res = []
ts = ['0', '14.134725141734693790457251983562', '20'] if name != 'dh' else ['0', '20']
for a_str in ['2', '1', '0.5', '0.25', '0.1']:
    for t_str in ts:
        t0 = time.time(); r = run(a_str, t_str); res.append(r); print(r, time.time()-t0, flush=True)
        json.dump(res, open(_P(f'out/epm_{name}.json'), 'w'), indent=1)
# h -> 0 and h -> a behaviour at a = 1/2, t = 0
if name == 'xi':
    for hf in ['0.02', '0.1', '0.9', '0.98']:
        r = run('0.5', '0', arb(hf)); r['hfrac'] = hf; res.append(r); print(r, flush=True)
    json.dump(res, open(_P(f'out/epm_{name}.json'), 'w'), indent=1)
