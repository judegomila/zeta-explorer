"""Phase function of F(x) = f(1/2 + a + i x) on the real line for f = xi, a displaced-zero control, or the
Davenport-Heilbronn completed function, via python-flint (Arb).

For E_a(z) = Xi(z + i a):  conj(E_a(x)) = F(x) = |F| e^{i phi(x)},  A_a = |F| cos(phi),  B_a = |F| sin(phi),
phi'(x) = Re (f'/f)(1/2 + a + i x) = pi K_a(x,x)/|E_a(x)|^2.
Zeros lam_n of A_a: phi = pi/2 mod pi.  Residues of q_a = B_a/A_a = sum w_n/(lam_n - z):  w_n = 1/phi'(lam_n).
E_a Hermite-Biehler  =>  phi' > 0 on R; a real zero of A_a with phi' < 0 is a pole of q_a with negative residue.
"""
import math
from flint import acb, arb, ctx, acb_series, dirichlet_char

PREC = 128

class XiFunc:
    name = "xi"
    def __init__(self, a):
        self.a = arb(a) if not isinstance(a, arb) else a
    def s(self, x):
        return acb(arb(1) / 2 + self.a, x)
    def unit_and_ld(self, x):
        """returns (u, ld): u = F(x)/|F(x)| as python complex, ld = f'/f(s) as acb (phi' = Re ld)."""
        s = self.s(x)
        old = ctx.cap; ctx.cap = 2
        z = acb_series([s, 1]).zeta()
        ctx.cap = old
        z0, z1 = z[0], z[1]
        lg = (s / 2).lgamma() - (s / 2) * arb.pi().log()
        # xi = (1/2) s (s-1) exp(lg) zeta
        v = s * (s - 1) * acb(0, lg.imag).exp() * z0
        u = v / abs(v)
        ld = 1 / s + 1 / (s - 1) - arb.pi().log() / 2 + (s / 2).digamma() / 2 + z1 / z0
        return complex(float(u.real.mid()), float(u.imag.mid())), ld
    def unit_ld_arb(self, x):
        s = self.s(x)
        old = ctx.cap; ctx.cap = 2
        z = acb_series([s, 1]).zeta()
        ctx.cap = old
        z0, z1 = z[0], z[1]
        lg = (s / 2).lgamma() - (s / 2) * arb.pi().log()
        v = s * (s - 1) * acb(0, lg.imag).exp() * z0
        ld = 1 / s + 1 / (s - 1) - arb.pi().log() / 2 + (s / 2).digamma() / 2 + z1 / z0
        return v, ld

class DisplacedXi(XiFunc):
    """Xi_ctrl(z) = Xi(z) * (z^2-(g0+i d)^2)(z^2-(g0-i d)^2) / ((z^2-g1^2)(z^2-g2^2)):
    the zeros +-g1, +-g2 of Xi (two consecutive zeros on the line) are replaced by the quadruple +-g0 +- i d.
    F(x) = Xi_ctrl(x - i a)."""
    name = "xi_displaced"
    def __init__(self, a, g1, g2, g0, d):
        super().__init__(a)
        self.g1, self.g2, self.g0, self.d = arb(g1), arb(g2), arb(g0), arb(d)
    def _R(self, x):
        z = acb(x, -self.a)
        z2 = z * z
        p1 = acb(self.g0, self.d); p2 = acb(self.g0, -self.d)
        num = (z2 - p1 * p1) * (z2 - p2 * p2)
        den = (z2 - self.g1 ** 2) * (z2 - self.g2 ** 2)
        # d/dz log R
        dl = 2 * z * (1 / (z2 - p1 * p1) + 1 / (z2 - p2 * p2) - 1 / (z2 - self.g1 ** 2) - 1 / (z2 - self.g2 ** 2))
        return num / den, dl
    def unit_ld_arb(self, x):
        v, ld = super().unit_ld_arb(x)
        R, dl = self._R(x)
        # d/dx log F = i * ld_xi + dlogR/dz ;  express as i*ld_total  => ld_total = ld_xi - i*dl
        return v * R, ld - acb(0, 1) * dl
    def unit_and_ld(self, x):
        v, ld = self.unit_ld_arb(x)
        u = v / abs(v)
        return complex(float(u.real.mid()), float(u.imag.mid())), ld

class DHFunc(XiFunc):
    """Davenport-Heilbronn: f(s) = (1-i k)/2 L(s,chi) + (1+i k)/2 L(s,chibar), chi mod 5 with chi(2)=i,
    k = (sqrt(10-2 sqrt5) - 2)/(sqrt5 - 1);  xi_DH(s) = (5/pi)^{s/2} Gamma((s+1)/2) f(s) = xi_DH(1-s)."""
    name = "davenport_heilbronn"
    def __init__(self, a):
        super().__init__(a)
        s5 = arb(5).sqrt()
        self.kap = ((10 - 2 * s5).sqrt() - 2) / (s5 - 1)
        self.chi = dirichlet_char(5, 2); self.chib = dirichlet_char(5, 3)
    def f_series(self, s):
        old = ctx.cap; ctx.cap = 2
        S = acb_series([s, 1])
        L1 = S.dirichlet_l(self.chi); L2 = S.dirichlet_l(self.chib)
        ctx.cap = old
        c1 = acb(1, -self.kap) / 2; c2 = acb(1, self.kap) / 2
        return c1 * L1[0] + c2 * L2[0], c1 * L1[1] + c2 * L2[1]
    def unit_ld_arb(self, x):
        s = self.s(x)
        f0, f1 = self.f_series(s)
        lg = ((s + 1) / 2).lgamma() + (s / 2) * (arb(5) / arb.pi()).log()
        v = acb(0, lg.imag).exp() * f0
        ld = (arb(5) / arb.pi()).log() / 2 + ((s + 1) / 2).digamma() / 2 + f1 / f0
        return v, ld
    def unit_and_ld(self, x):
        v, ld = self.unit_ld_arb(x)
        u = v / abs(v)
        return complex(float(u.real.mid()), float(u.imag.mid())), ld

def track_phase(F, Lam, h0=0.05, tol=0.4, hmin=1e-9):
    """Adaptive continuous phase of F on [0, Lam]. Returns lists xs, phis, dphis (phi' at nodes).
    An interval is accepted when |principal phase increment| < tol and |phi'|*h < tol at both ends."""
    ctx.prec = PREC
    ctx.prec = 3 * PREC
    xs = [0.0]; u0, ld0 = F.unit_and_ld(arb("1e-25"))   # x=0 itself is a removable singularity of the formulas at a=1/2
    ctx.prec = PREC
    phi0 = 0.0 if u0.real > 0 else math.pi   # F(0) is real; the sign is a normalisation
    phis = [phi0]; dps = [float(ld0.real.mid())]; us = [u0]
    x = 0.0; h = h0
    while x < Lam - 1e-15:
        h = min(h, Lam - x)
        while True:
            xn = x + h
            un, ldn = F.unit_and_ld(arb(xn))
            dpn = float(ldn.real.mid())
            r = un / us[-1]
            inc = math.atan2(r.imag, r.real)
            if (abs(inc) < tol and abs(dpn) * h < tol and abs(dps[-1]) * h < tol) or h <= hmin:
                break
            h /= 2
        xs.append(xn); phis.append(phis[-1] + inc); dps.append(dpn); us.append(un)
        x = xn
        h = min(h0, h * 2)
    return xs, phis, dps

def refine_zero(F, xl, xr, sgn_hint=None, iters=60):
    """Zero of Re F (i.e. cos phi) in [xl, xr], Newton on cot(phi) = A/B with bisection safeguard, Arb midpoints.
    Returns (lam, phi'(lam)) as arb."""
    ctx.prec = PREC
    def g(x):
        v, ld = F.unit_ld_arb(x)
        return v.real / abs(v), v, ld
    a_, b_ = arb(xl), arb(xr)
    ga = float(g(a_)[0].mid()); gb = float(g(b_)[0].mid())
    if ga == 0: return a_, F.unit_ld_arb(a_)[1].real
    assert ga * gb < 0, (xl, xr, ga, gb)
    x = (a_ + b_) / 2
    for it in range(iters):
        c, v, ld = g(x)
        cf = float(c.mid())
        if cf * ga < 0: b_ = x
        else: a_ = x
        # Newton: A/B = cot(phi), d/dx = -phi'/sin^2 ; step = (A/B) * sin^2/phi' = cos*sin/phi'
        sn = v.imag / abs(v)
        step = c * sn / ld.real
        xn = arb((x + step).mid())
        if not (float((xn - a_).mid()) > 0 and float((b_ - xn).mid()) > 0):
            xn = arb(((a_ + b_) / 2).mid())
        if abs(float((xn - x).mid())) < 1e-33 * max(1.0, abs(float(x.mid()))) or float((b_ - a_).mid()) < 1e-34:
            x = xn; break
        x = xn
    v, ld = F.unit_ld_arb(x)
    return x, ld.real

def zeros_and_weights(F, Lam, h0=0.05):
    xs, phis, dps = track_phase(F, Lam, h0=h0)
    zs = []
    for i in range(len(xs) - 1):
        k0 = math.floor(phis[i] / math.pi - 0.5); k1 = math.floor(phis[i + 1] / math.pi - 0.5)
        if k0 != k1:
            lam, dphi = refine_zero(F, xs[i], xs[i + 1])
            zs.append((lam, dphi))
    info = {"n_grid": len(xs), "phi_end": phis[-1], "min_dphi_grid": min(dps), "argmin_dphi_grid": xs[dps.index(min(dps))],
            "n_zeros": len(zs), "phase_count": phis[-1] / math.pi + 0.5 - (phis[0] / math.pi)}
    return zs, info, (xs, phis, dps)
