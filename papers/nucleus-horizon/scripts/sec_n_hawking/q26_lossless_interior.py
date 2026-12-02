# Q2: lossless (model, real axis) against absorbing (Schwarzschild exterior greybody factors).
# Q6: a -> 0 and a -> -a in the model.
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_n_hawking'); _os.makedirs(_DATA, exist_ok=True)
import numpy as np, math, json
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, diff, zetazero, re, im
def factorint(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = 1
    return f

from scipy.integrate import solve_ivp
from scipy.special import lambertw
mp.dps = 25
out = {}
def xi(s): return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def S(a, z): return xi(mpf(1)/2+a+1j*z)/xi(mpf(1)/2-a+1j*z)
# --- Q2 model side: |S_a| on the real axis and on Im z = h
rows = []
for a in [0.1, 0.25, 0.5]:
    for t in [20.0, 100.0, 1000.0]:
        r = [float(abs(S(mpf(a), mpc(t, h)))) for h in [0.0, 0.1, 0.5]]
        rows.append((a, t, r)); print('a=%.2f t=%g |S_a| at h=0,0.1,0.5:' % (a, t), ['%.6f' % x for x in r], ' smooth (t/2pi)^(-2h): ', ['%.6f' % ((t/(2*math.pi))**(-2*h)) for h in [0.1, 0.5]])
out['S_abs'] = rows
# S_{-a} = 1/S_a, and S_0 = 1
z = mpc(37.3, 0.2); print('S_{-a} S_a - 1 =', abs(S(mpf('0.3'), z)*S(mpf('-0.3'), z)-1), ' ; S_0 =', S(mpf(0), z))
# --- Q2 horizon side: greybody factor of Schwarzschild, Regge-Wheeler potential, M=1
def grey(om, l, s):
    def r_of(x):  # tortoise x = r + 2 ln(r/2 - 1)
        w = lambertw(np.exp(x/2-1)).real if x < 600 else None
        return 2*(1+w) if w is not None else x
    def rhs(x, y):
        if x < -30: r = 2*(1+math.exp(x/2-1)); f = math.exp(x/2-1)/(1+math.exp(x/2-1))
        elif x < 200: r = 2*(1+lambertw(math.exp(x/2-1)).real); f = 1-2/r
        else:
            r = x
            for _ in range(60): r = x-2*math.log(r/2-1)
            f = 1-2/r
        V = f*(l*(l+1)/r**2+2*(1-s*s)/r**3)
        return [y[1], -(om*om-V)*y[0]]
    x0 = -60.0; x1 = max(400.0, 60/om)
    y0 = [np.exp(-1j*om*x0), -1j*om*np.exp(-1j*om*x0)]
    sol = solve_ivp(rhs, [x0, x1], np.array(y0, dtype=complex), rtol=1e-10, atol=1e-13, method='DOP853')
    psi, dpsi = sol.y[0, -1], sol.y[1, -1]
    # psi = Ain e^{-i om x} + Aout e^{+i om x} (far field; correct for 1/r tail by averaging two radii not needed at this accuracy)
    Ain = (psi-dpsi/(1j*om))/2*np.exp(1j*om*x1); Aout = (psi+dpsi/(1j*om))/2*np.exp(-1j*om*x1)
    return 1/abs(Ain)**2, abs(Aout/Ain)**2
gb = []
for (l, s) in [(0, 0), (1, 1), (2, 2)]:
    for om in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.6, 1.0]:
        T, R = grey(om, l, s); gb.append((l, s, om, T, R))
        extra = ('  16 om^2 = %.5f' % (16*om*om)) if l == 0 else ''
        print('greybody s=%d l=%d M om=%.2f : T=%.6f R=%.6f T+R=%.6f%s' % (s, l, om, T, R, T+R, extra))
out['greybody'] = gb
# model 'transmission' of the energy-averaged S-matrix: T = 1 - (E/2pi)^(-2a)
print('model averaged transmission 1-(E/2pi)^(-2a): a=0.25:', [round(1-(E/(2*math.pi))**(-0.5), 4) for E in [14.13, 100, 1e4, 1e8]], ' a=0.5:', [round(1-(E/(2*math.pi))**(-1.0), 4) for E in [14.13, 100, 1e4, 1e8]])
# --- Q6: V(a) = (1/2) sum Lambda^2 n^{-1-2a}; 8 a^2 V(a) -> 1 ; symmetric continuation is NOT V(-a)=V(a)
def cK(K):
    r = 1
    for p in factorint(K): r *= (1-p)
    return r
def g2(s): return diff(lambda x: log(zeta(x)), s, 2)
def V(a): return sum(cK(K)*g2(K*(1+2*mpf(a))) for K in range(1, 150))/2
vr = []
for a in [0.5, 0.25, 0.1, 0.05, 0.02, 0.01, 0.005]:
    v = V(a); vr.append((a, float(v), float(8*a*a*v))); print('a=%g V=%.6f 8a^2V=%.6f rms delay fluct sqrt(4V)=%.3f' % (a, v, 8*a*a*v, math.sqrt(4*v)))
out['V'] = vr
# time delay at a -> 0+: tau_a(t) = sum_n 2a/(a^2+(t-g_n)^2) + smooth; at fixed t between zeros -> 0 linearly in a; at a zero -> 2/a
g1 = float(im(zetazero(1))); g2_ = float(im(zetazero(2)))
def tau(a, t): return float(2*re(diff(lambda s: log(xi(s)), mpc(0.5+a, t))))
td = []
for a in [0.2, 0.1, 0.05, 0.01]:
    td.append((a, tau(a, g1), 2/a, tau(a, (g1+g2_)/2), tau(-a, g1)))
    print('a=%g  tau at first zero %.4f (2/a=%.1f) ; tau midway to second zero %.5f ; tau_{-a} at first zero %.4f' % td[-1])
out['tau'] = td
# black-hole interior numbers, 1 solar mass
G = 6.67430e-11; c = 299792458.0; Ms = 1.98841e30
print('max proper time horizon -> r=0: pi G M/c^3 = %.3f micro-s ; from rest at horizon (radial geodesic max) ; r_s = %.3f km' % (math.pi*G*Ms/c**3*1e6, 2*G*Ms/c**2/1e3))
json.dump(out, open(_os.path.join(_DATA, 'q26.json'), 'w'), indent=1, default=str)
