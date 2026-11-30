#!/usr/bin/env python
"""Numerical checks of the dictionary identities of Section 4. usage: cs_identities.py zeros1e6.npy ; output data/s04_coupled/identities.json"""
import sys, os, json, math, random
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cslib import *
from flint import acb, arb
out = {}
random.seed(7)
def m_of(z, a):
    E, Es, A, B = EAB(Xi, z, a); return B/A
def S_of(z, a):
    E, Es, A, B = EAB(Xi, z, a); return Es/E
def K_of(w, z, a):
    Ew, Esw, _, _ = EAB(Xi, w, a); Ez, Esz, _, _ = EAB(Xi, z, a)
    return (Ew.conjugate()*Ez - Esw.conjugate()*Esz)/(2*I*PI*(C(w).conjugate() - C(z)))
# I1: m Nevanlinna, S contractive, K>0 at random points of C_+ ; algebraic relations
for a in [0.25, 0.5, 1.0]:
    mn_im = 1e9; mx_S = 0; mn_K = 1e9; e1 = 0; e2 = 0; e3 = 0
    for _ in range(200):
        z = acb(random.uniform(0, 60), random.uniform(0.01, 3))
        E, Es, A, B = EAB(Xi, z, a); m = B/A; S = Es/E; K = K_of(z, z, a)
        y = z.imag
        mn_im = min(mn_im, float(m.imag)); mx_S = max(mx_S, float(abs(S))); mn_K = min(mn_K, float((K/(abs(E)**2)).real))
        e1 = max(e1, float(abs(S - (1+I*m)/(1-I*m))/abs(S)))
        e2 = max(e2, float(abs(m.imag - (1-abs(S)**2)/abs(1+S)**2)/abs(m.imag)))
        Kn = abs(A)**2*m.imag/(PI*y)
        e3 = max(e3, float(abs(K - Kn)/abs(K)))
    out['I1_a=%g' % a] = dict(min_Im_m=mn_im, max_abs_S=mx_S, min_K_over_E2=mn_K, relerr_S_cayley=e1, relerr_Imm_vs_S=e2, relerr_K_eq_A2_Imm_over_pi_y=e3)
# I1b: off-diagonal kernel = A(z) conj A(w) N_m(z,w)/pi
w = acb(1.4, 0.45); z = acb(3.1, 0.7); a = 0.3
E, Es, Az, Bz = EAB(Xi, z, a); _, _, Aw, Bw = EAB(Xi, w, a)
Kd = K_of(w, z, a); Kn = Az*Aw.conjugate()*((Bz/Az) - (Bw/Aw).conjugate())/(PI*(z - w.conjugate()))
out['I1b_K_eq_A_Abar_Nm_over_pi'] = float(abs(Kd-Kn)/abs(Kd))
# I2: real axis: pi K(t,t) = |E|^2 phi' = A^2 m'(t)
r = {}
for a in [0.25, 0.5, 1.0]:
    for t in [5.0, 17.3, 20.0, 100.3]:
        s = HALF + arb(a) + I*arb(t); dphi = dlogxi(s)[0].real
        E, Es, A, B = EAB(Xi, t, a)
        h = 1e-12; dm = (m_of(acb(t)+h, a) - m_of(acb(t)-h, a))/(2*h)
        dE = (Xi(acb(t, a)+h) - Xi(acb(t, a)-h))/(2*h)
        W = -(dE*E.conjugate()).imag            # owner's W_a(t)
        Kdiag = (A*(EAB(Xi, acb(t)+h, a)[3]-EAB(Xi, acb(t)-h, a)[3])/(2*h) - B*(EAB(Xi, acb(t)+h, a)[2]-EAB(Xi, acb(t)-h, a)[2])/(2*h)).real
        r['a=%g,t=%g' % (a, t)] = dict(dphi=float(dphi), rel_W_vs_E2dphi=float(abs(W - abs(E)**2*dphi)/abs(W)),
                                       rel_W_vs_A2dm=float(abs(W - (A*A*dm).real)/abs(W)), rel_W_vs_wronskian=float(abs(W-Kdiag)/abs(W)))
out['I2_storedenergy'] = r
# I3: residues at the first poles: -B/A' = 1/phi'
pol = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a0.5_T0.json')))['poles']
r = []
for t, dG, dz in pol[:6]:
    # refine pole with ball arithmetic Newton on A
    a = 0.5; tt = acb(t)
    for _ in range(5):
        A = EAB(Xi, tt, a)[2]; h = 1e-14; dA = (EAB(Xi, tt+h, a)[2] - EAB(Xi, tt-h, a)[2])/(2*h); tt = acb((tt - A/dA).real.mid())
    E, Es, A, B = EAB(Xi, tt, a); h = 1e-14; dA = (EAB(Xi, tt+h, a)[2] - EAB(Xi, tt-h, a)[2])/(2*h)
    g2 = -(B/dA).real; dphi = dlogxi(HALF + arb(a) + I*tt.real)[0].real
    r.append(dict(t_n=float(tt.real), gamma2_residue=float(g2), one_over_dphi=float(1/dphi), rel=float(abs(g2*dphi-1)), json_t=t, json_g2=1/(dG+dz)))
out['I3_residues_a=0.5'] = r
# I4: time delay = sum of Lorentzians over zeros (10^6 zeros + tail)
zer = np.load(sys.argv[1])  # first 10^6 zeta zeros (float64 .npy); see scripts/common/make_zeros.py
G = zer[-1]
r = {}
for a in [0.25, 0.5, 1.0]:
    for t in [20.0, 1000.5]:
        lor = np.sum(a/(a*a + (t-zer)**2) + a/(a*a + (t+zer)**2))
        tail = (a/math.pi)*(math.log(G/(2*math.pi)) + 1)/G
        ex = float(dlogxi(HALF + arb(a) + I*arb(t))[0].real)
        r['a=%g,t=%g' % (a, t)] = dict(exact=ex, lorentz_sum=float(lor), tail=tail, abs_err=abs(ex - lor - tail))
out['I4_delay_lorentzians'] = r
# I5: partial fractions of m_a from the computed poles (a = 0.5, 1), tail 2z/(pi T)
r = {}
for a in [0.5, 1.0]:
    d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a%s_T0.json' % ('0.5' if a == 0.5 else '1.0'))))
    tn = np.array([p[0] for p in d['poles']]); g2 = 1/np.array([p[1]+p[2] for p in d['poles']]); T = d['T1']
    r['a=%g_strength_sum_gamma2_over_T' % a] = dict(sum_g2=float(g2.sum()), T_over_pi=T/math.pi, ratio=float(g2.sum()/(T/math.pi)), n=len(tn))
    for zz in [complex(5, 2), complex(30, 0.5), complex(17.0, 0), complex(200.2, 1.0)]:
        ps = np.sum(g2*2*zz/(tn**2 - zz**2)); tail = 2*zz/(math.pi*T)
        ex = cf(m_of(acb(zz.real, zz.imag), a))
        r['a=%g,z=%s' % (a, zz)] = dict(m_exact=[ex.real, ex.imag], partial_sum=[ps.real, ps.imag], with_tail=[(ps+tail).real, (ps+tail).imag], abs_err=abs(ex - ps - tail))
out['I5_partial_fractions'] = r
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'identities.json'), 'w'), indent=1)
# I7: Lorentzian (Poisson) energy average of S on the real axis equals S(t + i I)
a = 0.5; t0 = 30.0; Iw = 1.0; L = 1500.0; d = 0.01
n = int(2*L/d); acc = 0j
for k in range(n+1):
    t = t0 - L + k*d
    s = HALF + arb(a) + I*arb(t)
    v = xi(s); S = cf(v/v.conjugate())   # S_a(t) = E^#/E = conj(E)/E, E = xi(1/2+a-it) = conj xi(1/2+a+it)
    wgt = (Iw/math.pi)/((t-t0)**2 + Iw**2)
    acc += S*wgt*(d if 0 < k < n else d/2)
ex = cf(S_of(acb(t0, Iw), a))
out['I7_poisson_average'] = dict(a=a, t0=t0, I=Iw, L=L, step=d, average=[acc.real, acc.imag], S_at_t_plus_iI=[ex.real, ex.imag], abs_err=abs(acc-ex), tail_bound=2*Iw/(math.pi*L),
                                 transmission_1_minus_absS2=1-abs(ex)**2)
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'identities.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
