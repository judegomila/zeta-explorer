"""Part 6(a): behaviour of xi at the puncture (end chart q, s = L/q + (1-L)/2) against the dilation S-matrix
S_even(E) = Gamma_R(1/2+iE)/Gamma_R(1/2-iE).   Usage: klein_puncture.py -> data/sec_q_absorber/klein.json"""
import os, json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, exp, arg, fabs, loggamma, conj, cosh, sqrt, re, im
mp.dps = 40
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True); out = {}
def GR(s): return pi**(-s/2)*gamma(s/2)
def Gf(s): return s*(s-1)/2*GR(s)
def xi(s): return Gf(s)*zeta(s)
r = []
for E in [mpf('3.7'), mpf('14.134725141734693790457251983562'), mpf(50)]:
    s = mpf(1)/2+1j*E; Se = GR(s)/GR(1-s)
    r1 = fabs(Se-Gf(s)/conj(Gf(s)))            # S_even = G/conj(G): twice the phase of the gamma part of xi on the seam
    r2 = fabs(Se-conj(zeta(s))/zeta(s)) if fabs(zeta(s)) > 1e-20 else None   # xi real on the seam
    r3 = fabs(fabs(gamma(mpf(1)/4+1j*E/2)*gamma(mpf(3)/4+1j*E/2))**2-2*pi*pi/cosh(pi*E))   # even x odd gamma factors = Fermi factor at beta = 2 pi
    r.append((float(E), float(r1), None if r2 is None else float(r2), float(r3))); print('E=%s  S_even - G/conj G: %.1e   S_even - conj(zeta)/zeta: %s   duplication: %.1e' % (mp.nstr(E, 8), r1, r2 if r2 is None else mp.nstr(r2, 3), r3))
out['seam'] = r
# leading behaviour at the puncture: log xi(s) = (s/2) log(s/2pi) - s/2 + (3/2) log s + (1/2) log pi + log zeta(s) + O(1/s)
r = []
for ph in [0, pi/8, pi/4, 3*pi/8]:
    for R in [mpf(50), mpf(500), mpf(5000)]:
        s = R*exp(1j*ph); lead = (s/2)*log(s/(2*pi))-s/2+mpf(3)/2*log(s)+log(pi)/2
        ex = log(s*(s-1)/2)-(s/2)*log(pi)+loggamma(s/2)+log(zeta(s))
        d = ex-lead-log(zeta(s)); r.append((float(ph), float(R), float(re(lead)), float(fabs(d)), float(fabs(d)*R)))
        print('arg s=%.4f |s|=%s  Re leading %.6g  |log xi - leading - log zeta| = %.3e  x|s| = %.4f' % (ph, R, re(lead), fabs(d), fabs(d)*R))
out['puncture_asymptotics'] = r
# on the seam direction: modulus of the gamma part decays as exp(-pi E/4): |G(1/2+iE)| e^{pi E/4} E^{-7/4} -> const
for E in [mpf(100), mpf(1000), mpf(10000)]:
    v = fabs(Gf(mpf(1)/2+1j*E))*exp(pi*E/4)*E**(-mpf(7)/4); print('E=%s |G(1/2+iE)| e^{pi E/4} E^(-7/4) = %s' % (E, mp.nstr(v, 12)))
out['seam_modulus_const'] = float(v); out['seam_modulus_const_pred'] = float((2*pi)**(mpf(1)/4)/sqrt(2)*sqrt(pi)/sqrt(pi))
json.dump(out, open(os.path.join(D, 'klein.json'), 'w'), indent=1)
