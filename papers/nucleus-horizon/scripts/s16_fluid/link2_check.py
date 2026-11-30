# Check: Burgers velocity gradient at height a against the specific heat of the continued primon gas.
#   w = -2 nu d_x log H, H(x,0) = xi(1/2 + i x)/8, nu = 1/4;  s = 1/2 + a + i x
#   w_x(x + i a) = 2 nu (log xi)''(s)
#   Re w_x = 2 nu [ VarE(sigma, x) + Re g''(s) ],  g(s) = log( s(s-1)/2 * pi^(-s/2) * Gamma(s/2) ),  VarE = Re (log zeta)''(s)
#   Im w   = 2 nu [ -U(sigma, x) + Re g'(s) ],     U = -Re (zeta'/zeta)(s)
# Run: python link2_check.py
import mpmath as mp
mp.mp.dps = 40
nu = mp.mpf(1) / 4
xi = lambda s: mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
H0 = lambda z: xi(mp.mpf(1) / 2 + 1j * z) / 8
g = lambda s: mp.log(s * (s - 1) / 2) - s / 2 * mp.log(mp.pi) + mp.loggamma(s / 2)
worst = 0
for (x, a) in [(14.0, 0.3), (21.5, 0.05), (30.0, 0.5), (47.3, 0.75), (60.2, 1.2), (95.2, 0.1)]:
    z = mp.mpc(x, a)   # 1/2 + i z = 1/2 - a + i x; by xi(1-s) = xi(s) and reality the real parts equal those at 1/2 + a + i x
    s = mp.mpf(1) / 2 - a + 1j * x
    w = lambda zz: -2 * nu * mp.diff(H0, zz) / H0(zz)
    wx = mp.diff(w, z)
    zt = mp.zeta(s); r = mp.zeta(s, derivative=1) / zt
    VarE = mp.re(mp.zeta(s, derivative=2) / zt - r * r); U = -mp.re(r)
    e1 = abs(mp.re(wx) - 2 * nu * (VarE + mp.re(mp.diff(g, s, 2))))
    # Im w(z) = -2 nu Im( i (xi'/xi)(s) ) = -2 nu Re (xi'/xi)(s) at s = 1/2 - a + i x  (= +2 nu Re (xi'/xi)(1/2 + a + i x))
    e2 = abs(mp.im(w(z)) + 2 * nu * mp.re(r + mp.diff(g, s)))
    worst = max(worst, e1, e2)
    print(f"x={x} a={a} Re w_x={mp.nstr(mp.re(wx), 15)} 2nu(VarE+Re g'')={mp.nstr(2 * nu * (VarE + mp.re(mp.diff(g, s, 2))), 15)} VarE={mp.nstr(VarE, 8)} Re g''={mp.nstr(mp.re(mp.diff(g, s, 2)), 6)} diff={mp.nstr(e1, 3)} | Im w diff={mp.nstr(e2, 3)}")
print('worst', mp.nstr(worst, 3))
