"""Heat-evolved Xi (de Bruijn-Newman family), float64 with a shifted contour.

H_t(z) = int_0^oo exp(t u^2) Phi(u) cos(z u) du,   H_0(z) = xi(1/2 + i z/2)/8   (Polymath15 / Tao convention)
Phi(u) = sum_n (2 pi^2 n^4 e^{9u} - 3 pi n^2 e^{5u}) exp(-pi n^2 e^{4u}),  Phi even, analytic in |Im u| < pi/8.
d_t H = - d_z^2 H.  Zeros of H_0 are z = 2*gamma.

Numerics: H_t(z) = (1/2) int_R exp(t u^2) Phi(u) exp(i z u) du with u = v + i*theta, theta = pi/8 - eps,
which removes the factor exp(-pi x/8); the remaining cancellation is exp(x*eps) (eps = EPSX/xmax).
Trapezoid rule in v; the aliasing terms are H_t(x + 2 pi k/h) and are below exp(-ALIAS) relative.
All values are returned multiplied by exp(theta*Re z) (a positive factor for real z: zeros unchanged).
"""
import numpy as np
EPSX = 12.0     # cancellation exp(EPSX) at x = xmax
ALIAS = 36.0

def Phi(u):
    """Phi at complex u (array). Uses evenness to keep Re u >= 0."""
    u = np.where(u.real < 0, -u, u)
    c = np.cos(4*np.abs(u.imag)).min()
    nmax = int(np.ceil(np.sqrt(50.0/(np.pi*max(c, 1e-6))))) + 2
    e4 = np.exp(4*u); e5 = np.exp(5*u); e9 = np.exp(9*u)
    s = np.zeros_like(u)
    for n in range(1, nmax+1):
        s += (2*np.pi**2*n**4*e9 - 3*np.pi*n**2*e5)*np.exp(-np.pi*n*n*e4)
    return s

class Grid:
    """Nodes and weights for one (t, xmax). xmax = largest Re z to be used (>= 0)."""
    def __init__(self, t, xmax, ymax=0.0, epsx=EPSX, alias=ALIAS):
        eps = min(np.pi/8, epsx/max(xmax, 1e-9))
        self.theta = np.pi/8 - eps
        self.t = t
        # h: aliasing k=+1 suppressed by exp(-2 pi eps/h) (eps part) -- also need 2 pi/h > 2*xmax
        h = 2*np.pi*eps/alias
        h = min(h, 2*np.pi/(2.5*xmax + 80.0))
        c = max(np.cos(4*self.theta), 1e-9)
        V = 0.25*np.log(60.0/(np.pi*c)) + 0.35 + 0.02*abs(t) + 0.05*ymax
        M = int(np.ceil(V/h))
        v = h*np.arange(-M, M+1)
        self.u = v + 1j*self.theta
        self.w = 0.5*h*np.exp(t*self.u**2)*Phi(self.u)
        self.h = h
    def eval(self, z, nder=0, chunk=400):
        """Returns array (nder+1, len(z)) of d^k H_t / dz^k at z, times exp(theta*Re z)."""
        z = np.atleast_1d(np.asarray(z, dtype=complex))
        out = np.empty((nder+1, z.size), dtype=complex)
        iu = 1j*self.u
        wk = [self.w*iu**k for k in range(nder+1)]
        for a in range(0, z.size, chunk):
            zz = z[a:a+chunk]
            E = np.exp(np.outer(zz, iu) + (self.theta*zz.real)[:, None])
            for k in range(nder+1):
                out[k, a:a+chunk] = E @ wk[k]
        return out

def real_zeros(t, x0, x1, dx=0.02, grid=None, nd=1):
    """Real zeros of H_t in [x0, x1] by sign scan + Newton/bisection polish. Returns sorted array."""
    g = grid or Grid(t, x1)
    xs = np.arange(x0, x1+dx/2, dx)
    f = g.eval(xs)[0].real
    idx = np.nonzero(np.sign(f[:-1])*np.sign(f[1:]) < 0)[0]
    lo = xs[idx].copy(); hi = xs[idx+1].copy(); flo = f[idx].copy()
    for _ in range(46):
        mid = 0.5*(lo+hi); fm = g.eval(mid)[0].real
        left = np.sign(fm) == np.sign(flo)
        lo = np.where(left, mid, lo); flo = np.where(left, fm, flo); hi = np.where(left, hi, mid)
    return 0.5*(lo+hi)

def newton_complex(t, z0, grid=None, it=30, tol=1e-12):
    z = np.atleast_1d(np.asarray(z0, dtype=complex)).copy()
    g = grid or Grid(t, max(z.real.max(), 1.0)*1.05 + 5, ymax=np.abs(z.imag).max())
    for _ in range(it):
        H = g.eval(z, 1); dz = H[0]/H[1]
        # damp
        m = np.abs(dz) > 0.5; dz[m] *= 0.5/np.abs(dz[m])
        z -= dz
        if np.abs(dz).max() < tol: break
    return z, np.abs(dz)

def double_zero(xg, tg, xmax=None, it=40):
    """Solve H_t(x) = 0 = d_x H_t(x) for real (x, t) (a collision). Newton with Jacobian from d_t = -d_x^2."""
    x, t = float(xg), float(tg)
    for i in range(it):
        g = Grid(t, (xmax or x)*1.02 + 5)
        H = g.eval([x], 3).real[:, 0]
        J = np.array([[H[1], -H[2]], [H[2], -H[3]]]); F = np.array([H[0], H[1]])
        d = np.linalg.solve(J, F)
        sc = min(1.0, 0.3/max(abs(d[0]), 1e-300), 0.5*max(abs(t), 1e-3)/max(abs(d[1]), 1e-300)) if i < 25 else 1.0
        x -= sc*d[0]; t -= sc*d[1]
        if abs(d[0]) < 1e-11 and abs(d[1]) < 1e-11: break
    return x, t, abs(d[0]) + abs(d[1])
