"""Independent check of the heat-flow collision time of the zeros 9 and 10 of zeta.

H_t(x) = int_0^inf exp(t u^2) Phi(u) cos(x u) du,  H_0(x) = xi(1/2 + i x/2)/8,  zeros of H_0 at x = 2 gamma_n.

Methods
  A  2-D Newton on (H_t, d/dx H_t) = 0 in (x, t)           (exact H_t, mpmath, 50 digits)
  B  bisection in t on the sign of H_t at its local extremum between the two zeros (exact H_t)
  C  real zeros z_9(t), z_10(t) tracked for t > t_c; gap^2 extrapolated to zero (exact H_t)
  D  conjugate pair tracked for t < t_c; Im^2 extrapolated to zero (exact H_t)
The local approximations (two bodies, three bodies, ...) are in t15b_local_approximations.py.
Usage: python t15_check_zeros_9_10.py [out.json]     (mpmath; about 10 minutes on one core, below 1 GB)
"""
import json, sys
import mpmath as mp

mp.mp.dps = 50
PI = mp.pi

def Phi(u):
    e4 = mp.exp(4 * u); e5 = mp.exp(5 * u); e9 = mp.exp(9 * u)
    s = mp.mpf(0)
    for n in range(1, 60):
        a = PI * n * n * e4
        if a > 400:
            break
        s += (2 * PI**2 * n**4 * e9 - 3 * PI * n * n * e5) * mp.exp(-a)
    return s

def make_rule(N, UMAX=mp.mpf('1.25')):
    # trapezoid rule on the even integrand; error exp(-2 pi d / h) with d = pi/8 (super-exponential decay)
    h = UMAX / N
    us = [h * i for i in range(N + 1)]
    ph = [Phi(u) for u in us]
    w = [h] * (N + 1); w[0] = h / 2
    return us, [a * b for a, b in zip(ph, w)]

class HF:
    def __init__(self, N):
        self.us, self.pw = make_rule(N)
        self.u2 = [u * u for u in self.us]
    def jets(self, x, t):
        """H, H_x, H_xx, H_xxx at (x, t); x may be complex. H_t = -H_xx, H_xt = -H_xxx."""
        H = Hx = Hxx = Hxxx = 0
        for u, u2, pw in zip(self.us, self.u2, self.pw):
            g = pw * mp.exp(t * u2)
            c = mp.cos(x * u); s = mp.sin(x * u)
            H += g * c; Hx -= g * u * s; Hxx -= g * u2 * c; Hxxx += g * u2 * u * s
        return H, Hx, Hxx, Hxxx
    def H(self, x, t):
        return self.jets(x, t)[0]

def newton_double(hf, x, t, it=40):
    for _ in range(it):
        H, Hx, Hxx, Hxxx = hf.jets(x, t)
        # F = (H, Hx); J = [[Hx, -Hxx], [Hxx, -Hxxx]]
        det = Hx * (-Hxxx) + Hxx * Hxx
        dx = (H * (-Hxxx) + Hxx * Hx) / det
        dt = (Hx * Hx - Hxx * H) / det
        x -= dx; t -= dt
        if abs(dx) + abs(dt) < mp.mpf(10) ** (-(mp.mp.dps - 8)):
            break
    H, Hx, Hxx, _ = hf.jets(x, t)
    return x, t, H, Hx, Hxx

def newton_zero(hf, x, t, it=60):
    for _ in range(it):
        H, Hx, _, _ = hf.jets(x, t)
        dx = H / Hx
        x -= dx
        if abs(dx) < mp.mpf(10) ** (-(mp.mp.dps - 10)):
            break
    return x

def extremum(hf, x, t, it=60):
    for _ in range(it):
        _, Hx, Hxx, _ = hf.jets(x, t)
        dx = Hx / Hxx
        x -= dx
        if abs(dx) < mp.mpf(10) ** (-(mp.mp.dps - 10)):
            break
    return x

out = {}
g = [mp.zetazero(n).imag for n in range(1, 61)]
out['gamma_9'] = mp.nstr(g[8], 20); out['gamma_10'] = mp.nstr(g[9], 20)
dx0 = 2 * (g[9] - g[8])
out['two_body_-dx^2/8'] = mp.nstr(-dx0**2 / 8, 12)

# validation of the quadrature: H_0(2 gamma) = 0, H_0(x) = xi(1/2 + i x/2)/8
hfA = HF(1200); hfB = HF(1900)
def xi(s):
    return s * (s - 1) / 2 * PI ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
x = mp.mpf(97)
ref = (xi(mp.mpf(1) / 2 + 1j * x / 2) / 8).real
out['validation_rel_err_H0_at_97'] = mp.nstr(abs(hfA.H(x, 0) / ref - 1), 3)
out['validation_|z9(0)-2gamma_9|'] = mp.nstr(abs(newton_zero(hfA, 2 * g[8] + mp.mpf('0.01'), 0) - 2 * g[8]), 3)
print(out, flush=True)

# A: double zero by 2-D Newton, two quadrature rules
res = {}
for name, hf in (('N=1200', hfA), ('N=1900', hfB)):
    xc, tc, H, Hx, Hxx = newton_double(hf, mp.mpf('99.3'), mp.mpf('-1.85'))
    res[name] = dict(t_c=mp.nstr(tc, 25), x_c=mp.nstr(xc, 25), resid_H_over_Hxx=mp.nstr(abs(H / Hxx), 3),
                     resid_Hx_over_Hxx=mp.nstr(abs(Hx / Hxx), 3))
    if name == 'N=1200':
        tcA, xcA = tc, xc
out['A_newton_double_zero'] = res
out['A_rule_difference_t_c'] = mp.nstr(abs(mp.mpf(res['N=1200']['t_c']) - mp.mpf(res['N=1900']['t_c'])), 3)
print(res, flush=True)

# B: bisection in t on the sign of H at the extremum between the two zeros
def ext_val(t):
    xe = extremum(hfA, (2 * g[8] + 2 * g[9]) / 2 if t > -1 else mp.mpf('99.33'), t)
    return hfA.H(xe, t), xe
lo, hi = mp.mpf('-2.2'), mp.mpf('-1.0')
slo, shi = mp.sign(ext_val(lo)[0]), mp.sign(ext_val(hi)[0])
assert slo != shi
for _ in range(60):
    mid = (lo + hi) / 2
    if mp.sign(ext_val(mid)[0]) == shi:
        hi = mid
    else:
        lo = mid
out['B_bisection_extremum_sign'] = dict(t_c=mp.nstr((lo + hi) / 2, 18), bracket_width=mp.nstr(hi - lo, 3))
print(out['B_bisection_extremum_sign'], flush=True)

# C: tracked real zeros, gap^2 -> 0
ts = [mp.mpf(s) for s in ('-1.0', '-1.4', '-1.7', '-1.8', '-1.85', '-1.87', '-1.875', '-1.877', '-1.8775')]
z9, z10 = 2 * g[8], 2 * g[9]
z9 = newton_zero(hfA, z9, 0); z10 = newton_zero(hfA, z10, 0)
track = []
tprev = mp.mpf(0)
for t in ts:
    # continuation in small steps
    n = 20
    for k in range(1, n + 1):
        tt = tprev + (t - tprev) * k / n
        z9 = newton_zero(hfA, z9, tt); z10 = newton_zero(hfA, z10, tt)
    tprev = t
    track.append((t, z9, z10))
rowsC = [dict(t=mp.nstr(t, 6), z9=mp.nstr(a, 12), z10=mp.nstr(b, 12), gap2=mp.nstr((b - a) ** 2, 10),
              t_c_linear=mp.nstr(t - (b - a) ** 2 / 8, 10)) for t, a, b in track]
# two-point extrapolation of gap^2 (linear in t near t_c) from the last two points
(t1, a1, b1), (t2, a2, b2) = track[-2], track[-1]
G1, G2 = (b1 - a1) ** 2, (b2 - a2) ** 2
out['C_tracked_real_zeros'] = dict(rows=rowsC, t_c_extrapolated=mp.nstr(t2 - G2 * (t2 - t1) / (G2 - G1), 10),
                                   slope_gap2=mp.nstr((G2 - G1) / (t2 - t1), 8))
print(out['C_tracked_real_zeros']['t_c_extrapolated'], flush=True)

# D: conjugate pair for t < t_c, Im^2 -> 0
zc = xcA + 1j * mp.sqrt(2 * (tcA - mp.mpf('-1.9')))
rowsD = []; pts = []
for t in [mp.mpf(s) for s in ('-1.9', '-1.885', '-1.88', '-1.8785', '-2.1')]:
    if t == mp.mpf('-2.1'):
        zc = xcA + 1j * mp.sqrt(2 * (tcA - t))
    zc = newton_zero(hfA, zc, t)
    rowsD.append(dict(t=mp.nstr(t, 6), z=mp.nstr(zc, 12), t_plus_Im2_over_2=mp.nstr(t + zc.imag ** 2 / 2, 10)))
    pts.append((t, zc.imag ** 2))
(t1, I1), (t2, I2) = pts[2], pts[3]
out['D_conjugate_pair'] = dict(rows=rowsD, t_c_extrapolated=mp.nstr(t2 - I2 * (t2 - t1) / (I2 - I1), 10))
print(out['D_conjugate_pair'], flush=True)

json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'check_zeros_9_10.json', 'w'), indent=1)
