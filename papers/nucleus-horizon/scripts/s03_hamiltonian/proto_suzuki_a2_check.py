"""Prototype: Suzuki's canonical-system Hamiltonian for E_a(z)=xi(1/2+a-iz) at a=2 (unconditional range a>1).
Checks:
 (1) Mellin identity  int_0^inf K_a(u) e^{izu} du = Theta_a(z) = xi(1/2-a-iz)/xi(1/2+a-iz)   (kernel formula)
 (2) gamma_a(t) = (det(1+K[t])/det(1-K[t]))^2, top |eigenvalue| of K[t]
 (3) ODE  A' = z*gamma*B, B' = -(z/gamma)*A  from (A_a,B_a) at t=0, compared with Suzuki's
     closed formula (2.12) of arXiv:1606.05726 (solution of the integral equations), at one complex z.
 (4) Bessel closed-form check of the sign convention.
"""
import os
import json, numpy as np, mpmath as mp
from scipy.special import jv
mp.mp.dps = 30
a = 2.0
NMAX = 3000
# c_a(n) = n^a prod_{p|n}(1-p^{-2a})
def c_table(N, a):
    c = np.arange(N + 1, dtype=float) ** a
    sieve = np.ones(N + 1, bool)
    for p in range(2, N + 1):
        if sieve[p]:
            sieve[2 * p::p] = False
            c[p::p] *= (1 - p ** (-2 * a))
    return c
C = c_table(NMAX, a)
def g2(x):  # a=2 closed form: 2 pi^2 (1-x)(5x-3) on (0,1)
    return 2 * np.pi ** 2 * (1 - x) * (5 * x - 3)
def K(u):
    u = np.asarray(u, float)
    out = np.zeros_like(u)
    pos = u > 0
    up = u[pos]
    eu = np.exp(-up)
    acc = np.zeros_like(up)
    nmax = int(np.floor(np.exp(up.max()))) if up.size else 0
    assert nmax <= NMAX, nmax
    for n in range(1, nmax + 1):
        x = n * eu
        m = x < 1
        acc[m] += C[n] * g2(x[m])
    out[pos] = np.exp(-up / 2) * acc
    return out
res = {"a": a}
# (1) Mellin check
def xi(s):
    return mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
def Theta(z):
    s = mp.mpf(1) / 2 - 1j * z
    return xi(s - a) / xi(s + a)
z1 = 0.7 + 4.0j
U = 7.5; M = 600001
ug = np.linspace(0, U, M); Kg = K(ug)
f = Kg * np.exp(1j * z1 * ug)
I1 = (f.sum() - 0.5 * (f[0] + f[-1])) * (ug[1] - ug[0])
T1 = complex(Theta(z1))
res["mellin_check"] = {"z": str(z1), "integral": str(I1), "Theta": str(T1), "abs_err": abs(I1 - T1)}
# (2) Nystrom on (-t,t)
from numpy.polynomial.legendre import leggauss
def nystrom(t, panels=40, q=8):
    xs, ws = [], []
    gx, gw = leggauss(q)
    edges = np.linspace(-t, t, panels + 1)
    for i in range(panels):
        h = (edges[i + 1] - edges[i]) / 2; c = (edges[i + 1] + edges[i]) / 2
        xs.append(c + h * gx); ws.append(h * gw)
    return np.concatenate(xs), np.concatenate(ws)
def gamma_and_solve(t, want_phi=False, panels=40):
    if t <= 0:
        return 1.0, 0.0, None
    x, w = nystrom(t, panels)
    Km = K((x[:, None] + x[None, :]).ravel()).reshape(len(x), len(x))
    S = np.sqrt(w)[:, None] * Km * np.sqrt(w)[None, :]
    ev = np.linalg.eigvalsh((S + S.T) / 2)
    gam = (np.prod(1 + ev) / np.prod(1 - ev)) ** 2
    top = np.abs(ev).max()
    if not want_phi:
        return gam, top, None
    rhs = K(x + t)
    I = np.eye(len(x))
    php = np.linalg.solve(I + Km * w[None, :], rhs)
    phm = np.linalg.solve(I - Km * w[None, :], rhs)
    return gam, top, (x, w, php, phm)
ts = [0.05,0.1,0.15,0.2,0.25,0.3]
tab = []
for t in ts:
    g40, top, _ = gamma_and_solve(t, panels=40)
    g80, _, _ = gamma_and_solve(t, panels=160)
    tab.append({"t": float(t), "L=e^t": float(np.exp(t)), "gamma": g80, "gamma_panels40": g40, "top_abs_eig_K[t]": top})
    print(tab[-1], flush=True)
res["gamma_table"] = tab
# (3) ODE vs closed formula
z = 0.9 + 8.0j
import sys
T = float(sys.argv[1]); nstep = 80
def AB0(z):
    s = mp.mpf(1) / 2 - 1j * mp.mpc(z)
    Ep = xi(s + a); Em = xi(s - a)
    return complex((Ep + Em) / 2), complex(1j * (Ep - Em) / 2), complex(Ep)
A0, B0, E0 = AB0(z)
gcache = {}
def gam(t):
    t = round(t, 12)
    if t not in gcache:
        gcache[t] = gamma_and_solve(t, panels=120)[0]
    return gcache[t]
def rhs(t, y):
    g = gam(t)
    return np.array([z * g * y[1], -(z / g) * y[0]])
y = np.array([A0, B0]); h = T / nstep; t = 0.0
for k in range(nstep):
    k1 = rhs(t, y); k2 = rhs(t + h / 2, y + h / 2 * k1); k3 = rhs(t + h / 2, y + h / 2 * k2); k4 = rhs(t + h, y + h * k3)
    y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += h
A_ode, B_ode = y
gT, topT, (x, w, php, phm) = gamma_and_solve(T, want_phi=True, panels=120)
X = T + 6.0; Mx = 24001
xg = np.linspace(T, X, Mx)
# phi^{+-}(T,x) = K(x+T) -/+ int_{-T}^{T} K(x+y) phi_T^{+-}(y) dy
Kxy = K((xg[:, None] + x[None, :]).ravel()).reshape(Mx, len(x))
phiP = K(xg + T) - Kxy @ (w * php)
phiM = K(xg + T) + Kxy @ (w * phm)
def trap(fv):
    return (fv.sum() - 0.5 * (fv[0] + fv[-1])) * (xg[1] - xg[0])
ez = np.exp(1j * z * xg)
IP = trap(phiP * ez); IM = trap(phiM * ez)
A_cf = 0.5 * np.sqrt(gT) * E0 * (np.exp(1j * z * T) + IP)
B_cf = 1j * 0.5 / np.sqrt(gT) * E0 * (np.exp(1j * z * T) - IM)
res["ode_vs_closed_form"] = {"z": str(z), "T": T, "A_ode": str(A_ode), "A_closed": str(A_cf), "B_ode": str(B_ode), "B_closed": str(B_cf),
    "rel_err_A": abs(A_ode - A_cf) / abs(A_cf), "rel_err_B": abs(B_ode - B_cf) / abs(B_cf), "gamma(T)": gT}
# kernel-energy identity: pi*J(t;z,z) = (A conj(B) - conj(A) B)/(z - conj z) ... monotone decrease
def J(A, B, z):
    return ((np.conj(A) * B - A * np.conj(B)) / (np.pi * (z - np.conj(z)))).real
res["J_diag"] = {"J(0;z,z)": J(A0, B0, z), "J(T;z,z)": J(A_ode, B_ode, z)}
# (4) Bessel check: A=(tz)^{-nu}J_nu(tz), B=z^{-2nu-1}(tz)^{nu+1}J_{nu+1}(tz): A'=-z t^{-2nu-1}B, B'=z t^{2nu+1}A
nu = 0.3; zz = 1.7; tt = 0.9; d = 1e-5
Af = lambda t: (t * zz) ** (-nu) * jv(nu, t * zz)
Bf = lambda t: zz ** (-2 * nu - 1) * (t * zz) ** (nu + 1) * jv(nu + 1, t * zz)
res["bessel_check"] = {"A'+z t^(-2nu-1) B": (Af(tt + d) - Af(tt - d)) / (2 * d) + zz * tt ** (-2 * nu - 1) * Bf(tt),
                       "B'-z t^(2nu+1) A": (Bf(tt + d) - Bf(tt - d)) / (2 * d) - zz * tt ** (2 * nu + 1) * Af(tt)}
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s03_hamiltonian"), "proto_suzuki_a2_T%s.json" % sys.argv[1]), "w"), indent=1, default=float)
