#!/usr/bin/env python
"""Owner's boundary energies E_+, E_- (MODEL_SPEC 3.4) against the time-delay / stored-energy form:
E_+ - E_- = W_h/h = |Xi(t+ih)|^2 tau_h(t)/(2h),  tau_h = 2 phi_h' = 2 Re xi'/xi(1/2+h+it)
          = A_h(t)^2 m_h'(t)/h   (Foster form: reactance slope times squared amplitude).
mpmath 30 digits. Output out/energy.json"""
import json, os
from mpmath import mp, mpf, mpc, zeta, gamma, pi, quad, diff, conj, re, im, sin, sinh, cosh, cos, linspace
mp.dps = 30
def xi(s): return mpf(1)/2*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
def Xi(z): return xi(mpf(1)/2 + 1j*z)
def P(zz, ww, h): return (Xi(zz+1j*h)*Xi(conj(ww)-1j*h) - Xi(zz-1j*h)*Xi(conj(ww)+1j*h))/(2j*h*(conj(ww)-zz))
def omega(r, a, h): return pi*r*sin(pi*h/a)*sinh(pi*r/a)/(a*h*(cosh(pi*r/a) + cos(pi*h/a))**2)
def W(x, hh): return -im(diff(Xi, x + 1j*hh)*conj(Xi(x + 1j*hh)))
out = {}
ab = mpf('0.5')
for tt, h in [('20', '0.2'), ('14.134725', '0.2'), ('30', '0.1'), ('50.3', '0.35')]:
    tt = mpf(tt); h = mpf(h)
    Pr = lambda x, y: (W(x, ab)/ab if x == y else re(P(mpc(x), mpc(y), ab)))
    Ep = quad(lambda r: omega(r, ab, h)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) + 2*Pr(tt-r, tt+r))/4, linspace(0, 8, 33))
    Em = quad(lambda r: omega(r, ab, h)*(Pr(tt-r, tt-r) + Pr(tt+r, tt+r) - 2*Pr(tt-r, tt+r))/4, linspace(0, 8, 33))
    s = mpf(1)/2 + h + 1j*tt
    dphi = re(diff(xi, s)/xi(s)); E2 = abs(Xi(tt + 1j*h))**2
    A = lambda x: re(xi(mpf(1)/2 + h + 1j*x)); B = lambda x: im(xi(mpf(1)/2 + h + 1j*x))
    m = lambda x: B(x)/A(x)
    foster = A(tt)**2*diff(m, tt)/h
    out['t=%s,h=%s' % (tt, h)] = dict(E_plus=float(Ep), E_minus=float(Em), diff=float(Ep-Em), absE2_tau_over_2h=float(E2*2*dphi/(2*h)),
        rel_err_delay_form=float(abs(Ep-Em-E2*dphi/h)/abs(Ep-Em)), rel_err_foster_form=float(abs(Ep-Em-foster)/abs(Ep-Em)),
        tau_h=float(2*dphi), ratio_Eminus_over_Eplus=float(Em/Ep))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's04_coupled', 'energy.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
