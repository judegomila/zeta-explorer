"""V8. (i) Foster split W_m, W_e = (W +- A B/t)/8 on a grid: positivity for xi, failure for the displaced control; integrated ratio.
(ii) Zero-point energies of the two rail ladders (zeros t_n of A_a, zeros s_n > 0 of B_a):
     Z^A_a(s) - Z^B_a(s) = (sin(pi s/2)/pi) int_0^inf y^-s [1/y - mu'/mu] dy,  mu_a(y) = (1 - S)/(1 + S), S = xi(h-y)/xi(h+y),
     continued to s = -1 (a > 1):  FP sum t_n - FP sum s_n = -(1/pi) int_0^inf log mu_a(y) dy   (finite, scale independent).
     Sanity check of the Mellin formula at s = 3/2 against the zero files of THEORY (zeros below 700)."""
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
mp.mp.dps = 34
half = mp.mpf(1)/2
def xi(s):
    if mp.re(s) < half: s = 1 - s
    if s == 1: return half
    return s*(s-1)/2*mp.exp(-(s/2)*mp.log(mp.pi) + mp.loggamma(s/2))*mp.zeta(s)
def lam(s):
    sg = 1
    if mp.re(s) < half: s = 1 - s; sg = -1
    if abs(s-1) < mp.mpf(10)**(-20): return sg*(1 + mp.euler/2 - mp.log(2) - mp.log(mp.pi)/2)
    return sg*(1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s, derivative=1)/mp.zeta(s))
out = {}
# (i)
g1 = mp.im(mp.zetazero(2)); g2 = mp.im(mp.zetazero(3)); gs = (g1+g2)/2; b = mp.mpf('0.35')
def Xd(z):
    z2 = z*z
    return xi(half+1j*z)*(z2-(gs+1j*b)**2)*(z2-(gs-1j*b)**2)/((z2-g1*g1)*(z2-g2*g2))
Xx = lambda z: xi(half + 1j*z)
def WmWe(X, a, t):
    with mp.workdps(20):
        E = X(t + 1j*a); dE = mp.diff(X, t + 1j*a)
        A = mp.re(E); B = -mp.im(E); dA = mp.re(dE); dB = -mp.im(dE)
        W = A*dB - B*dA; n = abs(E)**2
        return (W + A*B/t)/(8*n), (W - A*B/t)/(8*n)
for name, X, a in (('xi a=0.3', Xx, '0.3'), ('xi a=0.75', Xx, '0.75'), ('disp(b=0.35) a=0.15', Xd, '0.15'), ('disp(b=0.35) a=0.5', Xd, '0.5')):
    a_ = mp.mpf(a); mn_m = (mp.inf, 0); mn_e = (mp.inf, 0)
    for k in range(1, 601):
        t = mp.mpf(k)/10
        wm, we = WmWe(X, a_, t)
        if wm < mn_m[0]: mn_m = (wm, t)
        if we < mn_e[0]: mn_e = (we, t)
    out[name] = dict(min_Wm_over_E2=mp.nstr(mn_m[0], 6), at=mp.nstr(mn_m[1], 4), min_We_over_E2=mp.nstr(mn_e[0], 6), at_e=mp.nstr(mn_e[1], 4))
    print(name, out[name], flush=True)
# (ii)
def S(a, y): return xi(half + a - y)/xi(half + a + y)
def logmu(a, y):
    return -2*mp.atanh(S(a, y))
for a in ['1.5', '2', '3', '6']:
    a_ = mp.mpf(a)
    I = mp.quad(lambda y: logmu(a_, y), [0, a_/3, a_, a_+mp.mpf('1.1'), a_+3, a_+10, 50, 200, mp.inf])
    out[f'Delta a={a}'] = mp.nstr(-I/mp.pi, 28)
    print('Delta', a, out[f'Delta a={a}'], flush=True)
# sanity at s = 3/2, a = 2
a_ = mp.mpf(2); s = mp.mpf(3)/2
def q(y):
    with mp.workdps(110):
        Sv = S(a_, y); h = half + a_
        v = 1/y - 2*Sv*(lam(h-y) + lam(h+y))/(1 - Sv*Sv)
    return +v
mell = mp.sin(mp.pi*s/2)/mp.pi*mp.quad(lambda y: y**(-s)*q(y), [0, mp.mpf('0.5'), 1, 2, 3, 5, 10, 50, 200, mp.inf])
zA = [mp.mpf(x) for x in json.load(open(_P('../out/zeros_a2_off0.5.json')))]
zB = [mp.mpf(x) for x in json.load(open(_P('../out/zeros_a2_off0.json')))]
zA = sorted(x for x in zA if x > 0); zB = sorted(x for x in zB if x > mp.mpf('1e-9'))
n = min(len(zA), len(zB)) - 1
# zeros interlace 0 < t_1 < s_1 < t_2 < ...; average the two truncations (after t_n, after s_n)
p1 = sum(x**(-s) for x in zA[:n]) - sum(x**(-s) for x in zB[:n])
p0 = sum(x**(-s) for x in zA[:n]) - sum(x**(-s) for x in zB[:n-1])
direct = (p0 + p1)/2
out['Mellin_check_s=3/2_a=2'] = dict(mellin=mp.nstr(mell, 20), zeros=mp.nstr(direct, 20), diff=mp.nstr(mell-direct, 5), first=(mp.nstr(zA[0], 12), mp.nstr(zB[0], 12)), n=n)
print(json.dumps(out, indent=1))
json.dump(out, open(_P('out/v8_extra.json'), 'w'), indent=1)
