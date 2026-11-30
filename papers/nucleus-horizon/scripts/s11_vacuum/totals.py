"""Frequency-integrated rail energies (unnormalised, drive amplitude A_a(t) as in the owner's E_+-).
N_A = int_R A_a^2 dt, N_B = int_R B_a^2 dt:  N_A - N_B = Re int_R xi(1/2+a+it)^2 dt = int_R Xi(t)^2 dt  for every a  (Cauchy + xi(s) = xi(1-s)).
U_m = int_0^inf W_m dt, U_e = int_0^inf W_e dt, W_m + W_e = (B'A - A'B)/4, W_m - W_e = AB/(4t).
Also the owner's E_+, E_- at (t, h) = (20, 0.2), boundary shift 1/2, against W_m, W_e at thickness h."""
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
from mpmath import quad, nstr, linspace, sin, cos, sinh, cosh, diff
mp.dps = 40
out = {}
brk = [0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 40, 50, 60, 80, 100, 130, 160]
c0 = 2*quad(lambda t: re(Xi(t))**2, brk)
out['int_Xi2'] = nstr(c0, 35)
for astr in ['0.5', '1', '2']:
    a = mpf(astr)
    def AB(t):
        x = xi(mpf(1)/2 + a + 1j*t); return re(x), im(x)
    NA = 2*quad(lambda t: AB(t)[0]**2, brk); NB = 2*quad(lambda t: AB(t)[1]**2, brk)
    def W(t):
        E, Es, A, B = EAB(t, a); dE, dEs, dA, dB = dEAB(t, a)
        A, B, dA, dB = re(A), re(B), re(dA), re(dB)
        return (dB*A - dA*B)/4, A*B/(4*t)
    Ut = quad(lambda t: W(t)[0], brk); Ud = quad(lambda t: W(t)[1], brk)
    out['a=' + astr] = dict(N_A=nstr(NA, 35), N_B=nstr(NB, 35), NA_minus_NB=nstr(NA - NB, 35), rel_err_vs_int_Xi2=nstr(abs(NA - NB - c0)/c0, 3),
        ratio_NB_over_NA=nstr(NB/NA, 12), U_m=nstr((Ut+Ud)/2, 30), U_e=nstr((Ut-Ud)/2, 30), ratio_Ue_over_Um=nstr((Ut-Ud)/(Ut+Ud), 12))
    print(astr, out['a=' + astr])
# owner's E_+-: boundary shift ab = 1/2, h = 0.2, t = 20
mp.dps = 30
ab = mpf('0.5'); h = mpf('0.2'); tt = mpf(20)
def P(zz, ww, hh): return (Xi(zz+1j*hh)*Xi(conj(ww)-1j*hh) - Xi(zz-1j*hh)*Xi(conj(ww)+1j*hh))/(2j*hh*(conj(ww)-zz))
def omega(r): return pi*r*sin(pi*h/ab)*sinh(pi*r/ab)/(ab*h*(cosh(pi*r/ab) + cos(pi*h/ab))**2)
def Wd(x, hh): return -im(diff(Xi, x + 1j*hh)*conj(Xi(x + 1j*hh)))
Pr = lambda x, y: (Wd(x, ab)/ab if x == y else re(P(mpc(x), mpc(y), ab)))
Ep = quad(lambda r: omega(r)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) + 2*Pr(tt-r, tt+r))/4, linspace(0, 10, 41))
Em = quad(lambda r: omega(r)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) - 2*Pr(tt-r, tt+r))/4, linspace(0, 10, 41))
E, Es, A, B = EAB(tt, h); dE, dEs, dA, dB = dEAB(tt, h)
A, B, dA, dB = re(A), re(B), re(dA), re(dB)
Wt = (dB*A - dA*B)/4; Wdf = A*B/(4*tt)
out['owner_E_pm_t20_h0.2'] = dict(E_plus=nstr(Ep, 15), E_minus=nstr(Em, 15), ratio=nstr(Ep/Em, 10), four_Wm_over_h=nstr(4*(Wt+Wdf)/2/h, 15),
    four_We_over_h=nstr(4*(Wt-Wdf)/2/h, 15), Eplus_minus_Eminus=nstr(Ep-Em, 15), four_Wtot_over_h=nstr(4*Wt/h, 15),
    rel_err_difference=nstr(abs(Ep-Em-4*Wt/h)/(4*Wt/h), 3))
print(out['owner_E_pm_t20_h0.2'])
json.dump(out, open(_P('out/totals.json'), 'w'), indent=1)
