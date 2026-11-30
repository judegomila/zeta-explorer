#!/usr/bin/env python
"""STRINGS_TWIN_LADDER checks, part 1: compact-boson zero modes against xi, the rails and the bridge kernel.
Run: python stl_theta_bridge.py   -> stl_theta_bridge.json
mpmath, 40 digits. No functional equation of zeta is used on the lattice side."""
import json, os
from mpmath import mp, mpf, mpc, pi, exp, log, sqrt, gamma, zeta, quad, inf, cosh, sinh, cos, sin, besselk, conj, re, im, diff, nstr
mp.dps = 40
OUT = {}
def rec(tag, **kw):
    OUT[tag] = {k: (nstr(v, 34) if not isinstance(v, (str, int, list)) else v) for k, v in kw.items()}
    print(tag, OUT[tag], flush=True)

def theta_direct(t, nmax=None):
    t = mpf(t); s = mpf(1); n = 1
    while True:
        term = 2 * exp(-pi * n * n * t)
        s += term
        if term < mpf(10) ** (-(mp.dps + 5)): break
        n += 1
    return s
def theta(t):
    t = mpf(t)
    return theta_direct(t) if t >= 1 else theta_direct(1 / t) / sqrt(t)
def h_direct(u):
    # h = (D^2 + D/2) theta, D = u d/du :  sum over n in Z of (pi^2 n^4 u^2 - (3/2) pi n^2 u) exp(-pi n^2 u)
    u = mpf(u); s = mpf(0); n = 1
    while True:
        c = pi * n * n * u
        term = 2 * (c * c - mpf(3) / 2 * c) * exp(-c)
        s += term
        if abs(term) < mpf(10) ** (-(mp.dps + 8)) and c > 3: break
        n += 1
    return s
def h(u):
    u = mpf(u)
    return h_direct(u) if u >= 1 else h_direct(1 / u) / sqrt(u)     # h(1/u) = sqrt(u) h(u)
def zstar(s): return pi ** (-s / 2) * gamma(s / 2) * zeta(s)
def xi(s): return s * (s - 1) / 2 * zstar(s)
def E(a, z): return xi(mpf(1) / 2 + a - 1j * z)
def Es(a, z): return xi(mpf(1) / 2 - a - 1j * z)

# ---------------- T1: lattice sum, Hamiltonian form against Poisson-dual (Lagrangian) form ----------------
def Z_ham(t1, t2, x, N=40):
    s = mpc(0)
    for n in range(-N, N + 1):
        for w in range(-N, N + 1):
            s += exp(-pi * t2 * (n * n / x + w * w * x) + 2j * pi * t1 * n * w)
    return s
def Z_lag(t1, t2, x, N=40):
    s = mpc(0)
    for m in range(-N, N + 1):
        for w in range(-N, N + 1):
            s += exp(-pi * x * ((m - w * t1) ** 2 + (w * t2) ** 2) / t2)
    return sqrt(x / t2) * s
t1, t2, x = mpf('0.137'), mpf('0.83'), mpf('1.7')
zh, zl = Z_ham(t1, t2, x), Z_lag(t1, t2, x)
rec('T1_general_tau', ham=zh.real, diff_ham_lag=abs(zh - zl), imag_ham=abs(zh.imag))
zh0, zl0 = Z_ham(0, t2, x), Z_lag(0, t2, x)
rec('T1_rect_torus', ham=zh0.real, theta_product=theta_direct(t2 / x) * theta(t2 * x),
    diff_ham_thetaprod=abs(zh0 - theta(t2 / x) * theta(t2 * x)), diff_ham_lag=abs(zh0 - zl0),
    poisson_theta_direct_0p37=abs(theta_direct(mpf('0.37')) - theta_direct(1 / mpf('0.37')) / sqrt(mpf('0.37'))),
    h_sym_direct_0p3=abs(h_direct(mpf('0.3')) - h_direct(1 / mpf('0.3')) / sqrt(mpf('0.3'))))
# level matching: average over tau_1 keeps n w = 0 only
M = 64
avg = sum(Z_ham(mpf(k) / M, t2, x, N=12) for k in range(M)) / M
rec('T1_level_matched', tau1_average=avg.real, theta_sum=theta(t2 / x) + theta(t2 * x) - 1,
    diff=abs(avg - (theta(t2 / x) + theta(t2 * x) - 1)))

# ---------------- T2: xi(s) = int_0^inf h(t) t^(s/2) dt/t  (entire; all s) ----------------
def mellin_h(s, scale=mpf(1)):
    # int h(scale * t) t^(s/2) dt/t  in the variable r = log t
    f = lambda r: h(scale * exp(r)) * exp(r * s / 2)
    return quad(f, [-9, -6, -3, -1, 0, 1, 3, 6, 9])
res = {}
for s in [mpc('2.5', '3'), mpc('0.3', '7'), mpc('-1.7', '0'), mpc('0.5', '14.134725141734693790457251983562470270784257115699'), mpc('0.5', '25')]:
    v = mellin_h(s)
    res[nstr(s, 8)] = [nstr(v, 30), nstr(abs(v - xi(s)), 5)]
OUT['T2_xi_from_h'] = res; print('T2', res, flush=True)
# positivity of h (so psi(r) = 2 e^(r/2) h(e^(2r)) > 0): sample minimum of h(u) u^(1/4) on a grid
mn = min(h(exp(mpf(k) / 20)) for k in range(-120, 121))
rec('T2_h_positive_on_grid', min_h_on_logu_grid=mn, grid='log u = -6..6 step 0.05')

# ---------------- T3: one ladder; Mellin over the modulus and over the radius ----------------
s = mpc('0.3', '7'); x = mpf('1.7'); t2 = mpf('0.6')
mom_mod = quad(lambda r: h(exp(r) / x) * exp(r * s / 2), [-9, -3, 0, 3, 9])       # momentum ladder, over t2
win_mod = quad(lambda r: h(exp(r) * x) * exp(r * s / 2), [-9, -3, 0, 3, 9])       # winding ladder, over t2
mom_rad = quad(lambda r: h(t2 / exp(r)) * exp(-r * s / 2), [-9, -3, 0, 3, 9])     # momentum ladder, over x
win_rad = quad(lambda r: h(t2 * exp(r)) * exp(-r * s / 2), [-9, -3, 0, 3, 9])     # winding ladder, over x: gives xi(-s)-type: t2^(s/2) xi(1+s)? see below
rec('T3_single_ladder', mom_mod_err=abs(mom_mod - x ** (s / 2) * xi(s)), win_mod_err=abs(win_mod - x ** (-s / 2) * xi(s)),
    mom_rad_err=abs(mom_rad - t2 ** (-s / 2) * xi(s)), win_rad_err=abs(win_rad - t2 ** (s / 2) * xi(-s)),
    note='win_rad = t2^(s/2) xi(-s) = t2^(s/2) xi(1+s): T-duality alone sends s -> -s; the Poisson factor sqrt supplies the shift to 1-s')

# ---------------- T4-T6: two-dimensional transform of the zero-mode sum (genuine 2D trapezoid in (log t2, log x)) ----------------
def grid2d(step, cut=mpf('4.75')):
    # nodes (rho, L) = (i, j) * step with |rho - L|, |rho + L| <= cut ; h cached on log u = k * step
    kmax = int(cut / step)
    hc = {k: h(exp(k * step)) for k in range(-kmax, kmax + 1)}
    pts = []
    for i in range(-kmax, kmax + 1):
        for j in range(-kmax, kmax + 1):
            if abs(i - j) <= kmax and abs(i + j) <= kmax:
                pts.append((i * step, j * step, hc[i - j] * hc[i + j]))   # u = t2/x, v = t2 x
    return pts
def I2(pts, step, f):
    return step * step * sum(wt * f(rho, L) for rho, L, wt in pts)
a = mpf('0.3')
for step in [mpf(1) / 8, mpf(1) / 16]:
    pts = grid2d(step)
    tag = 'step_1_%d' % int(1 / step)
    r = {'n_nodes': len(pts)}
    # T4: E_a(z) E_a^#(z) = 2 int int DZ0 t2^(1/2 - i z) x^a
    for z in [mpc('3.1', '0.7'), mpc('17.3', '0'), mpc('14.134725141734693790457251983562470270784257115699', '0')]:
        v = 2 * I2(pts, step, lambda rho, L: exp(rho * (mpf(1) / 2 - 1j * z) + a * L))
        ex = E(a, z) * Es(a, z)
        r['T4_z=' + nstr(z, 8)] = [nstr(v, 30), nstr(abs(v - ex) / abs(ex), 5)]
    # T5: W_a(t) = pi K_a(t,t) = int int DZ0 t2^(1/2 - i t) x^a log x
    for t in [mpf('17.3'), mpf('5')]:
        v = I2(pts, step, lambda rho, L: exp(rho * (mpf(1) / 2 - 1j * t) + a * L) * L)
        sarg = mpf(1) / 2 + a + 1j * t
        ex = abs(xi(sarg)) ** 2 * re(diff(xi, sarg) / xi(sarg))
        r['T5_t=' + nstr(t, 6)] = [nstr(v.real, 30), nstr(abs(v - ex) / abs(ex), 5), nstr(abs(v.imag), 5)]
    # T6: K_a(w,z) = (1/pi) int int DZ0 t2^(1/2 - i (wbar + z)/2) sinh(a L) sin(delta L)/delta, delta = (wbar - z)/2
    for (w, z) in [(mpc('2.2', '0.9'), mpc('3.1', '0.7')), (mpc('14', '0.2'), mpc('15', '1.1'))]:
        wb = conj(w); dl = (wb - z) / 2
        v = I2(pts, step, lambda rho, L: exp(rho * (mpf(1) / 2 - 1j * (wb + z) / 2)) * sinh(a * L) * sin(dl * L) / dl) / pi
        ex = (conj(E(a, w)) * E(a, z) - conj(Es(a, w)) * Es(a, z)) / (2j * pi * (wb - z))
        r['T6_w,z=' + nstr(w, 5) + ',' + nstr(z, 5)] = [nstr(v, 30), nstr(abs(v - ex) / abs(ex), 5)]
    OUT['T456_' + tag] = r; print('T456', tag, r, flush=True)

# ---------------- T7: level-matched zero modes; unfolded form of the Rankin-Selberg integral (AFP eq. 3.24) ----------------
x = mpf('1.7'); R = sqrt(x)
for s2 in [mpc('0.3', '7'), mpc('1', '4.4')]:        # s2 plays the role of 2s - 1
    v = quad(lambda r: (h(exp(r) / x) + h(exp(r) * x)) * exp(r * s2 / 2), [-9, -3, 0, 3, 9])
    ex = xi(s2) * (x ** (s2 / 2) + x ** (-s2 / 2))
    OUT['T7_s2=' + nstr(s2, 6)] = nstr(abs(v - ex) / abs(ex), 5)
# convergent strip check of the undifferentiated form, 2s - 1 = 2.4 (Re > 1):
sig = mpf('2.4')
v = quad(lambda t: ((theta(t / x) - 1) + (theta(t * x) - 1)) * t ** (sig / 2 - 1), [0, mpf('0.01'), mpf('0.2'), 1, 5, 40])
rec('T7_strip_undifferentiated', value=v, err=abs(v - 2 * zstar(sig) * (R ** sig + R ** (-sig))))
# a = 1/2 reading: zeta*(1 - i z) zeta*(-i z) = 4 E_{1/2}(z) E_{1/2}^#(z) / (z^2 (1 + z^2))
z = mpc('3.1', '0.7'); half = mpf(1) / 2
rec('T7_a_half_identity', err=abs(zstar(1 - 1j * z) * zstar(-1j * z) - 4 * E(half, z) * Es(half, z) / (z * z * (1 + z * z))))

# ---------------- T8: Epstein / Eisenstein at tau = i y from the zero-mode product; R^4 coefficient ----------------
def Zstar_x(s, x):   # int (theta(t/x) theta(t x) - 1) t^s dt/t, by splitting at t = 1 and using modular S: F(1/t) = t F(t)
    F = lambda t: theta(t / x) * theta(t * x)
    return quad(lambda t: (F(t) - 1) * (t ** (s - 1) + t ** (-s)), [1, 2, 6, 40]) - 1 / s - 1 / (1 - s)
def sigma_pow(k, e): return sum(mpf(d) ** e for d in range(1, k + 1) if k % d == 0)
def chowla(s, y, K=40):
    return 2 * zstar(2 * s) * y ** s + 2 * zstar(2 * s - 1) * y ** (1 - s) + 8 * sqrt(y) * sum(
        mpf(k) ** (s - half) * sigma_pow(k, 1 - 2 * s) * besselk(s - half, 2 * pi * k * y) for k in range(1, K))
y = mpf(2); s = mpf(3) / 2
zs = Zstar_x(s, y)
f_iy = zs * pi ** s / gamma(s)            # = sum' y^(3/2) / (m^2 + n^2 y^2)^(3/2)
pert = 2 * zeta(3) * y ** s + (2 * pi ** 2 / 3) / sqrt(y)
rec('T8_R4_coefficient_tau_2i', f=f_iy, tree_plus_one_loop=pert, instanton_remainder=f_iy - pert,
    err_vs_chowla_selberg=abs(zs - chowla(s, y)))
S_half_2i = Es(half, 2j) / E(half, 2j)    # xi(2)/xi(3)
rec('T8_loop_over_tree', ratio_loop_tree=(2 * pi ** 2 / 3) / (2 * zeta(3)), three_S_half_at_2i=3 * S_half_2i,
    err=abs((2 * pi ** 2 / 3) / (2 * zeta(3)) - 3 * S_half_2i), S_half_2i=S_half_2i, xi2=xi(mpf(2)), xi3=xi(mpf(3)))

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's17_strings', 'stl_theta_bridge.json'), 'w'), indent=1)
print('done')
