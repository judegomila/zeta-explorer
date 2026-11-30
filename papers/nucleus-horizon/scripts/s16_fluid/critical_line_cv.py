# Sign of VarE = Re (log zeta)''(1/2 + i x) on the critical line (C_v = VarE/4 there).
# Run: python critical_line_cv.py
import mpmath as mp, numpy as np
from flint import acb, acb_series, ctx
mp.mp.dps = 25
def f(x):
    s = mp.mpc(0.5, x); z = mp.zeta(s); r = mp.zeta(s, derivative=1) / z
    return mp.re(mp.zeta(s, derivative=2) / z - r * r)
print('sign changes on sigma = 1/2 at x =', mp.findroot(f, (0.3, 1.5), solver='bisect', tol=1e-15, verify=False),
      mp.findroot(f, (4, 7), solver='bisect', tol=1e-15, verify=False))
ctx.prec = 64
def d2(sg, x):
    c = acb_series([acb(sg, x), 1], prec=3).zeta(); r = c[1] / c[0]; return float((2 * c[2] / c[0] - r * r).real.mid())
xs = np.arange(6, 3000, 0.01); v = np.array([d2(0.5, float(x)) for x in xs]); i = v.argmin()
print('min VarE on [6,3000], step 0.01:', v[i], 'at x =', xs[i], '; non-positive samples:', int((v <= 0).sum()))
