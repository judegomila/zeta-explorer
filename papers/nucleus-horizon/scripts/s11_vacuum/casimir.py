"""Zeta-regularised zero-point sum of the modes t_n = positive zeros of A_a (a = 0: Riemann zero ordinates).
Z_a(s) = sum t_n^(-s) = (sin(pi s/2)/pi) M_a(s),  M_a(s) = int_0^inf y^(-s) L_a'(y) dy  (1 < Re s < 2),  L_a(y) = log A_a(iy),
A_a(iy) = [xi(h+y) + xi(h-y)]/2, h = 1/2 + a.  Continuation to s = -1: Laurent  Z_a(s) = R/(s+1) + FP + O(s+1)."""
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
from mpmath import quad, nstr, sqrt, sin
mp.dps = 100
def Lp(y, a):
    h = mpf(1)/2 + a
    if a == 0: return lam(h + y)
    S = xi(1 - h + y)/xi(h + y)
    return (lam(h + y) + S*lam(1 - h + y))/(1 + S)
def coeffs(a):
    h = mpf(1)/2 + a
    c1 = (3 + h)/2
    c2 = mpf(5)/6 - 3*h/2 - h*h/4
    extra = []            # (p, coefficient) of y^(-p), p < 2, from the S-tower
    if a == mpf(1)/2:
        extra.append((mpf(3)/2, -a*(2*pi)**a)); c2 += a*(2*pi)**(2*a)
    elif a != 0 and a != 2: raise ValueError
    return c1, c2, extra
def asym(y, a, c1, c2, extra): return log(y/(2*pi))/2 + c1/y + c2/y**2 + sum(d*y**(-p) for p, d in extra)
out = {}
for astr in sys.argv[1:]:
    a = mpf(astr); c1, c2, extra = coeffs(a)
    rem = lambda y: Lp(y, a) - asym(y, a, c1, c2, extra)
    chk = [nstr(y**2*rem(y), 8) for y in [mpf(10)**3, mpf(10)**5, mpf(10)**7]]
    I0 = quad(lambda y: y*Lp(y, a), [0, mpf(1)/4, mpf(1)/2, mpf(3)/4, 1], method='gauss-legendre')
    I1 = quad(lambda y: y*rem(y), [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128], method='gauss-legendre')
    v0 = 1/sqrt(mpf(128))
    I2 = quad(lambda v: 2*v**(-5)*rem(v**(-2)), [0, v0/2, v0], method='gauss-legendre')
    I2b = quad(lambda v: 2*v**(-5)*rem(v**(-2)), [0, v0/4, v0/2, 3*v0/4, v0], method='gauss-legendre')
    MFP = I0 + I1 + I2 + (mpf(1)/4 + log(2*pi)/2)/2 - c1 + sum(d/(p-2) for p, d in extra)
    FP = -MFP/pi; RES = -c2/pi
    out['a=' + astr] = dict(c1=nstr(c1, 30), c2=nstr(c2, 30), y2rem_at_1e3_1e5_1e7=chk, I0=nstr(I0, 40), I1=nstr(I1, 40), I2=nstr(I2, 40),
        tail_quadrature_consistency=nstr(abs(I2-I2b), 3), residue_at_minus1=nstr(RES, 40), finite_part_Z_at_minus1=nstr(FP, 40),
        zero_point_energy_half_FP=nstr(FP/2, 40), Z_at_0=nstr(c1/2, 20))
    print(json.dumps(out['a=' + astr], indent=1)); sys.stdout.flush()
json.dump(out, open(_P('out/casimir_%s.json' % '_'.join(sys.argv[1:])), 'w'), indent=1)
