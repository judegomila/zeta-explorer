"""V6. Zero-point sums (independent recomputation, mpmath).
(a) secondary zeta Z(s) = sum gamma^-s through my own Mellin continuation of f(y) = xi'/xi(1/2 + y):
    Z(s) = (sin(pi s/2)/pi) M(s), M(s) = int_0^inf y^-s f(y) dy, f = (1/2) log(y/2pi) + c1/y + c2/y^2 + O(y^-3), c1 = 7/4, c2 = 1/48.
    Res_{s=-1} Z = -c2/pi; FP Z(-1) = -M_reg(-1)/pi; Z(0) = c1/2; Z'(0) = M_reg(0)/2.
(b) closed forms claimed in VACUUM.md. (c) Hurwitz explicit formula (EF_s) at non-integer complex s, with 440 zeros re-verified.
(d) Bernoulli values, prime-ladder constants."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, glob
import mpmath as mp
mp.mp.dps = 60
half = mp.mpf(1)/2
c1 = mp.mpf(7)/4; c2 = mp.mpf(1)/48
def P(y):      # archimedean + polar part of xi'/xi(1/2+y)
    s = half + y
    return 1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2
def zlog(y):
    s = half + y
    return mp.zeta(s, derivative=1)/mp.zeta(s)
def f(y): return P(y) + zlog(y)
def asym(y): return mp.log(y/(2*mp.pi))/2 + c1/y + c2/y**2
out = {}
# c2 numerically
with mp.workdps(120):
    out['c2_numeric_y1e12'] = mp.nstr((P(mp.mpf(10)**12) - mp.log(mp.mpf(10)**12/(2*mp.pi))/2 - c1/mp.mpf(10)**12)*mp.mpf(10)**24, 15)
Y0 = mp.mpf(260)
def gl(g, pts):
    return mp.quad(g, pts, method='gauss-legendre')
# pieces; the point y = 1/2 (s = 1) is kept interior to a panel
p01 = lambda k: gl(lambda y: y**k*f(y), [0, mp.mpf('0.23'), mp.mpf('0.81'), 1])
mid_pts = [1, 2, 4, 8, 16, 32, 64, 128, Y0]
pmid = lambda k: gl(lambda y: y**k*(f(y) - asym(y)), mid_pts)
def tail(k):
    def g(u):
        if u == 0: return mp.mpf(0)
        with mp.workdps(330):
            y = Y0/u
            v = y**k*(P(y) - asym(y))*Y0/u**2
        return +v
    return mp.quad(g, [0, half, 1])
Mm1 = p01(1) + pmid(1) + tail(1) + (mp.mpf(1)/4 + mp.log(2*mp.pi)/2)/2 - c1
FP = -Mm1/mp.pi
out['FP_Z(-1)_mellin'] = mp.nstr(FP, 45)
M0 = p01(0) + pmid(0) + tail(0) + (1 + mp.log(2*mp.pi))/2 + c2
out['Zprime(0)_mellin'] = mp.nstr(M0/2, 45)
Zp0 = mp.log(mp.mpf(2)**(mp.mpf(11)/4)*mp.sqrt(mp.pi)/(mp.gamma(mp.mpf(1)/4)*abs(mp.zeta(half))))/2
out['Zprime(0)_closed'] = mp.nstr(Zp0, 45); out['Zprime(0)_diff'] = mp.nstr(M0/2 - Zp0, 5)
# closed form of VACUUM.md
Ilog = mp.quad(lambda y: mp.log(abs(mp.zeta(y))), [half, mp.mpf('0.75'), 1, mp.mpf('1.5'), 2, 4, 8, 16, 32, 64, 128, 300])
arch_pole = (1 + mp.log(2) - 12*mp.log(mp.glaisher))/(48*mp.pi) - mp.catalan/(2*mp.pi**2)
FPc = Ilog/mp.pi + arch_pole
out['I_logzeta'] = mp.nstr(Ilog, 45); out['prime_term'] = mp.nstr(Ilog/mp.pi, 45); out['arch_plus_pole'] = mp.nstr(arch_pole, 45)
out['FP_Z(-1)_closed'] = mp.nstr(FPc, 45); out['FP_diff'] = mp.nstr(FP - FPc, 5)
out['FP_minus_reported'] = mp.nstr(FP - mp.mpf('0.76238218813545353047360480912729606059'), 5)
out['Res_Z(-1)'] = mp.nstr(-c2/mp.pi, 40); out['pi_Res = sum_rho(1/2-rho)'] = mp.nstr(-c2, 20)
# (c) EF_s
zs = []
for fn in sorted(glob.glob(_P('../zeros_hp_*.txt'))):
    for line in open(fn):
        p = line.split()
        if len(p) >= 2: zs.append((int(p[0]), mp.mpf(p[1])))
zs.sort()
worst = max(abs(mp.zeta(half + 1j*g)) for _, g in zs)
out['zeros_used'] = len(zs); out['zeros_max_abs_zeta'] = mp.nstr(worst, 5); out['gamma_max'] = mp.nstr(zs[-1][1], 12)
assert [n for n, _ in zs] == list(range(1, len(zs)+1))
def vm(n):
    fa = mp.factorint(n) if hasattr(mp, 'factorint') else None
    return None
import sympy
def Lam(n):
    fa = sympy.factorint(n)
    return mp.log(list(fa)[0]) if len(fa) == 1 else mp.mpf(0)
for (x, s) in [(mp.mpf(30), mp.mpc('20.3', '0.7')), (mp.mpf(18), mp.mpc('23.5', '-1.25')), (mp.mpf('12.5'), mp.mpf(26))]:
    zsum = sum((x - half - 1j*g)**(-s) + (x - half + 1j*g)**(-s) for _, g in zs)
    lhs = zsum + mp.mpf(2)**(-s)*mp.zeta(s, x/2 + 1) - (x-1)**(-s)
    rhs = -sum(Lam(n)*mp.log(n)**(s-1)*mp.mpf(n)**(-x) for n in range(2, 60000 if x < 15 else 3000))/mp.gamma(s)
    out[f'EF x={x} s={s}'] = dict(lhs=mp.nstr(lhs, 30), rhs=mp.nstr(rhs, 30), rel=mp.nstr(abs(lhs-rhs)/abs(rhs), 5),
                                  zero_sum_tail_bound=mp.nstr(abs((x-half-1j*zs[-1][1])**(-s))*zs[-1][1], 5))
# (d)
B2 = lambda q: q*q - q + mp.mpf(1)/6
out['sum_{k>=0}(2k+1/2) = 2 zeta_H(-1,1/4)'] = mp.nstr(2*mp.zeta(-1, mp.mpf(1)/4), 30)
out['sum_{k>=0}(2k+3/2) = 2 zeta_H(-1,3/4)'] = mp.nstr(2*mp.zeta(-1, mp.mpf(3)/4), 30)
out['1/48'] = mp.nstr(mp.mpf(1)/48, 30)
out['trivial zeros from 1/2: 2 zeta_H(-1,5/4)'] = mp.nstr(2*mp.zeta(-1, mp.mpf(5)/4), 30)
out['-zeta\'/zeta(0)+log2pi'] = mp.nstr(-mp.zeta(0, derivative=1)/mp.zeta(0) + mp.log(2*mp.pi), 5)
d2 = mp.diff(lambda s: mp.zeta(s, derivative=1)/mp.zeta(s), 0)
out["(zeta'/zeta)'(0)"] = mp.nstr(d2, 30)
out["(zeta'/zeta)'(0) - (pi^2/12 - g^2 - 2 g1)"] = mp.nstr(d2 - (mp.pi**2/12 - mp.euler**2 - 2*mp.stieltjes(1)), 5)
out['12 zeta\'(-1) - (1 - 12 log A)'] = mp.nstr(12*mp.zeta(-1, derivative=1) - (1 - 12*mp.log(mp.glaisher)), 5)
# single-rail numbers vs vacuum numbers at new a
for a in ['0.3', '0.75', '3']:
    a_ = mp.mpf(a); s = half + a_
    L = P(a_) + zlog(a_)
    xi_ = s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
    out[f'a={a}'] = dict(L_a=mp.nstr(L, 35), piK00=mp.nstr(xi_**2*L, 35), E_Hur=mp.nstr(a_**2/4 + 7*a_/4 - mp.mpf(1)/48, 20))
print(json.dumps(out, indent=1))
json.dump(out, open(_P('out/v6_vacuum.json'), 'w'), indent=1)
