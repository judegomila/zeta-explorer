# zeta(3) and neighbours in the twin-ladder objects. mpmath, 60 working digits, PSLQ at 1e-40.
import json, sys
from mpmath import (mp, mpf, mpc, zeta, pi, log, euler, glaisher, catalan, psi, gamma, quad, exp, sqrt,
                    pslq, diff, stieltjes, nsum, inf, cosh, cos, sin, sinh, nstr, findroot, re, im, taylor, factorial)
mp.dps = 60
out = {}
def S(x, n=45): return nstr(x, n)
z3, z5 = zeta(3), zeta(5)
logA = log(glaisher)

# ---------- A. ladder -----------
def Lfun(s): return -zeta(s, derivative=1)/zeta(s)          # sum Lambda(n) n^-s
def M(s): return Lfun(s)/(s*(s-1)) - 1/(s-1)**2 + (1+euler)/(s-1)
A = {}
for s in (2, 3, 4, 5):
    A[str(s)] = {"minus_zeta_prime_over_zeta": S(Lfun(s)), "M": S(M(s)), "zeta_prime": S(zeta(s, derivative=1))}
# direct prime-power partial sum
N = 10**7
import numpy as np
sieve = np.ones(N+1, dtype=bool); sieve[:2] = False
for i in range(2, int(N**0.5)+1):
    if sieve[i]: sieve[i*i::i] = False
primes = np.nonzero(sieve)[0]
part = {}
for s in (2, 3, 4):
    p = primes.astype(np.longdouble); lp = np.log(p)
    tot = np.sum(lp/(p**s - 1))   # sum_j log p p^{-js} over all j, primes <= N
    part[str(s)] = {"partial_primes_le_1e7_all_powers": repr(float(tot)), "exact": S(Lfun(s), 20),
                    "diff": float(Lfun(s) - mpf(float(tot))), "tail_estimate_N^(1-s)/(s-1)": float(mpf(N)**(1-s)/(s-1))}
A["direct_sum"] = part
# closed forms
A["L2_closed_form_resid"] = S(Lfun(2) - (12*logA - euler - log(2*pi)), 5)
A["M2_closed_form_resid"] = S(M(2) - (6*logA + euler/2 - log(2*pi)/2), 5)
A["pslq_M2_[M2,1,gamma,log2,logpi,logA]"] = pslq([M(2), 1, euler, log(2), log(pi), logA], tol=mpf(10)**-40, maxcoeff=10**6, maxsteps=10**5)
# reflection identity at s=3
zm2_1 = zeta(-2, derivative=1); zm2_2 = zeta(-2, derivative=2)
A["zeta'(-2)+zeta(3)/(4pi^2)"] = S(zm2_1 + z3/(4*pi**2), 5)
A["L3_reflection_resid: L(3)-(3/2-gamma-log2pi+zeta''(-2)/(2 zeta'(-2)))"] = S(Lfun(3) - (mpf(3)/2 - euler - log(2*pi) + zm2_2/(2*zm2_1)), 5)
A["L2_reflection_resid: L(2)-(1-gamma-log2pi - zeta'(-1)/zeta(-1))"] = S(Lfun(2) - (1 - euler - log(2*pi) - zeta(-1, derivative=1)/zeta(-1)), 5)
basis_names = ["x", "1", "gamma", "log2", "log3", "logpi", "logA", "zeta3", "pi^2", "zeta3/pi^2", "zeta5", "Catalan", "gamma1"]
def basis(x): return [x, 1, euler, log(2), log(3), log(pi), logA, z3, pi**2, z3/pi**2, z5, catalan, stieltjes(1)]
for nm, val in (("L3", Lfun(3)), ("M3", M(3)), ("L5", Lfun(5)), ("L4", Lfun(4))):
    r = pslq(basis(val), tol=mpf(10)**-40, maxcoeff=10**4, maxsteps=10**6)
    A["pslq_"+nm] = {"basis": basis_names, "relation": r}
# L4: zeta'(4)/zeta(4) via zeta'(-3): check closed form with zeta'(-3)
A["L4_reflection_resid: L(4)-(psi(4)-log2pi - zeta'(-3)/zeta(-3))"] = S(Lfun(4) - (psi(0, 4) - log(2*pi) - zeta(-3, derivative=1)/zeta(-3)), 5)
# poles of M at trivial zeros: residue at s=-2
eps = mpf(10)**-25
A["residue_M_at_-2 (expect -1/6)"] = S(eps*M(-2+eps), 20)
A["M(-1) finite"] = S(M(-1), 30); A["M(-3) finite"] = S(M(-3), 30)
out["A_ladder"] = A

# ---------- B. xi and theta density ----------
def xi(s):
    s = mpmathify(s)
    return mpf(1)/2*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
from mpmath import mpmathify
def xi_safe(s):
    s = mpmathify(s)
    if s == 1 or s == 0: return mpf(1)/2
    if re(s) < mpf(1)/2: s = 1 - s
    return xi(s)
def kappa(t):
    t = abs(t); et = exp(t)
    tot = mpf(0); n = 1
    while True:
        term = (2*pi**2*n**4*exp(9*t/4) - 3*pi*n**2*exp(5*t/4))*exp(-pi*n*n*et)
        tot += term
        if abs(term) < mpf(10)**-(mp.dps+10)*abs(tot) or (pi*n*n*et > 250 and n > 1): break
        n += 1
    return tot
T = 6.0  # kappa(6) ~ exp(-pi e^6) = 0
pts = [mpf(k)/2 for k in range(0, 13)]
def mom(j, x):
    f = lambda t: t**j*kappa(t)*exp(x*t/2)
    return quad(f, [-mpf(6)] + [-p for p in pts[::-1][:-1]] + pts[1:] + [mpf(6)]) if False else quad(f, [mpf(k)/2 for k in range(-12, 13)])
B = {}
B["xi_closed"] = {"xi(1)": "1/2", "xi(2)-pi/6": S(xi(2)-pi/6, 5), "xi(3)-3zeta3/(2pi)": S(xi(3)-3*z3/(2*pi), 5),
                  "xi(4)-pi^2/15": S(xi(4)-pi**2/15, 5), "xi(5)-15zeta5/(2pi^2)": S(xi(5)-15*z5/(2*pi**2), 5), "xi(6)-2pi^3/63": S(xi(6)-2*pi**3/63, 5),
                  "xi(3)": S(xi(3)), "xi(5)": S(xi(5))}
tol = mpf(10)**-40
ebasis_names = ["m", "1", "pi", "pi^2", "pi^3", "1/pi", "1/pi^2", "zeta3", "zeta3/pi", "zeta3/pi^2", "zeta5", "zeta5/pi", "zeta5/pi^2", "logpi"]
def ebasis(m): return [m, 1, pi, pi**2, pi**3, 1/pi, 1/pi**2, z3, z3/pi, z3/pi**2, z5, z5/pi, z5/pi**2, log(pi)]
expm = {}
for k in range(0, 6):   # x = k + 1/2 <-> s = k+1 ; plus x=0
    x = mpf(k) + mpf(1)/2
    m = mom(0, x)
    r = pslq(ebasis(m), tol=tol, maxcoeff=10**4, maxsteps=10**6)
    expm["s=%d (x=%s)" % (k+1, nstr(x, 3))] = {"moment": S(m, 42), "xi(s)": S(xi(k+1) if k > 0 else mpf(1)/2, 42),
            "abs_diff": S(abs(m - (xi(k+1) if k > 0 else mpf(1)/2)), 5), "pslq": r,
            "norm": (float(sqrt(sum(c*c for c in r))) if r else None)}
B["exp_moments int kappa e^{xt/2} dt"] = {"basis": ebasis_names, "rows": expm}
# polynomial moments
pbasis_names = ["m", "1", "pi", "pi^2", "1/pi", "zeta3", "zeta3/pi", "zeta3/pi^2", "zeta5", "zeta5/pi^2", "logpi", "gamma", "log2", "Catalan", "logA"]
def pbasis(m): return [m, 1, pi, pi**2, 1/pi, z3, z3/pi, z3/pi**2, z5, z5/pi**2, log(pi), euler, log(2), catalan, logA]
polym = {}
for j in (0, 2, 4, 6):
    m = mom(j, 0)
    r = pslq(pbasis(m), tol=tol, maxcoeff=10**4, maxsteps=10**6)
    polym["mu_%d" % j] = {"moment": S(m, 42), "pslq": r}
    hm = quad(lambda t: t**j*kappa(t), [mpf(k)/2 for k in range(0, 13)])
polym["mu_0 - xi(1/2)"] = S(mom(0, 0) - xi(mpf(1)/2), 5)
polym["xi(1/2) + Gamma(1/4) zeta(1/2)/(8 pi^(1/4))"] = S(xi(mpf(1)/2) + gamma(mpf(1)/4)*zeta(mpf(1)/2)/(8*pi**(mpf(1)/4)), 5)
for j in (1, 3):
    hm = quad(lambda t: t**j*kappa(t), [mpf(k)/2 for k in range(0, 13)])
    polym["half_line_mu_%d" % j] = {"moment": S(hm, 42), "pslq": pslq(pbasis(hm), tol=tol, maxcoeff=10**4, maxsteps=10**6)}
polym["kappa(0)"] = {"value": S(kappa(0), 42), "pslq": pslq(pbasis(kappa(mpf(0))), tol=tol, maxcoeff=10**4, maxsteps=10**6)}
B["poly_moments int t^j kappa dt"] = {"basis": pbasis_names, "rows": polym}
# first tilted moments: int t kappa e^{xt/2} dt = 2 xi'(1/2+x)
fm = {}
m11 = mom(1, mpf(1)/2)
fm["s=1: m"] = S(m11, 42)
fm["s=1: pslq [m,1,gamma,log2,logpi]"] = pslq([m11, 1, euler, log(2), log(pi)], tol=tol, maxcoeff=10**4)
fm["s=1: m-(1/2)(1+gamma/2-log2-(1/2)logpi)"] = S(m11 - (1 + euler/2 - log(2) - log(pi)/2)/2, 5)
m12 = mom(1, mpf(3)/2)
fm["s=2: m"] = S(m12, 42)
fm["s=2: pslq [m/pi,1,gamma,log2,logpi,logA]"] = pslq([m12/pi, 1, euler, log(2), log(pi), logA], tol=tol, maxcoeff=10**4)
m13 = mom(1, mpf(5)/2)
fm["s=3: m"] = S(m13, 42)
fm["s=3: m - 2 xi'(3)"] = S(m13 - 2*diff(xi, 3), 5)
fm["s=3: pslq [m*pi, zeta3, zeta3*gamma, zeta3*log2, zeta3*logpi, zeta3*logA, 1, pi^2, zeta5]"] = pslq([m13*pi, z3, z3*euler, z3*log(2), z3*log(pi), z3*logA, 1, pi**2, z5], tol=tol, maxcoeff=10**4, maxsteps=10**6)
fm["s=3: resid m*pi/(3 zeta3) - (5/6 + 1 - gamma/2 - log2 - (1/2)logpi + zeta'(3)/zeta(3))"] = S(m13*pi/(3*z3) - (mpf(5)/6 + 1 - euler/2 - log(2) - log(pi)/2 + zeta(3, derivative=1)/z3), 5)
B["first_tilted_moments int t kappa e^{xt/2} dt"] = fm
# cumulants of the probability density 2 kappa(t) e^{t/4}
m0 = mom(0, mpf(1)/2); m1 = mom(1, mpf(1)/2)/m0; 
cm2 = quad(lambda t: (t-m1)**2*kappa(t)*exp(t/4), [mpf(k)/2 for k in range(-12, 13)])/m0
cm3 = quad(lambda t: (t-m1)**3*kappa(t)*exp(t/4), [mpf(k)/2 for k in range(-12, 13)])/m0
g1, g2 = stieltjes(1), stieltjes(2)
cum = {"mass": S(m0, 42), "mean c1": S(m1, 42), "variance c2": S(cm2, 42), "third cumulant c3": S(cm3, 42)}
cum["pslq c1 [c1,1,gamma,log2,logpi]"] = pslq([m1, 1, euler, log(2), log(pi)], tol=tol, maxcoeff=10**4)
cum["pslq c2 [c2,1,pi^2,gamma^2,gamma1,gamma,log2,logpi]"] = pslq([cm2, 1, pi**2, euler**2, g1, euler, log(2), log(pi)], tol=tol, maxcoeff=10**4, maxsteps=10**6)
cum["pslq c3 [c3,1,zeta3,gamma^3,gamma*gamma1,gamma2,pi^2,gamma]"] = pslq([cm3, 1, z3, euler**3, euler*g1, g2, pi**2, euler], tol=tol, maxcoeff=10**4, maxsteps=10**6)
sig3_formula = 1 - mpf(7)/8*z3 + euler**3 + 3*euler*g1 + mpf(3)/2*g2
cum["sigma3 formula 1-7zeta3/8+gamma^3+3 gamma gamma1+3 gamma2/2"] = S(sig3_formula, 42)
cum["c3 - 16*sigma3"] = S(cm3 - 16*sig3_formula, 5)
sig2_formula = 1 + euler**2 + 2*g1 - pi**2/8
cum["c2 + 4*sigma2 (sigma2=1+gamma^2+2gamma1-pi^2/8)"] = S(cm2 + 4*sig2_formula, 5)
# zeros check
try:
    g = np.load(sys.argv[2])  # optional: first 10^6 zeta zeros (float64 .npy); see scripts/common/make_zeros.py
    gz = g.astype(np.longdouble).ravel()
    rho = 0.5 + 1j*gz.astype(np.complex128)
    s3 = float(2*np.sum((rho**-3).real)); s2 = float(2*np.sum((rho**-2).real))
    cum["zeros_check"] = {"n_zeros": int(gz.size), "first": float(gz[0]), "sum_rho^-3 (pairs)": s3, "formula": float(sig3_formula),
                          "sum_rho^-2 (pairs)": s2, "formula2": float(sig2_formula)}
except Exception as e:
    cum["zeros_check"] = "unavailable: %r" % (e,)
B["cumulants of 2 kappa(t) e^{t/4}"] = cum
out["B_theta_density"] = B

# ---------- C. bridge kernel and energies ----------
C = {}
def Kdiag(y, a): return (xi_safe(mpf(1)/2+y+a)**2 - xi_safe(mpf(1)/2+y-a)**2)/(4*pi*y)
def Koff(y1, y2, a): return (xi_safe(mpf(1)/2+y1+a)*xi_safe(mpf(1)/2+y2+a) - xi_safe(mpf(1)/2+y1-a)*xi_safe(mpf(1)/2+y2-a))/(2*pi*(y1+y2))
rows = {}
for sname, y in (("s=2", mpf(3)/2), ("s=3", mpf(5)/2), ("s=4", mpf(7)/2)):
    rows[sname] = {("a=%s" % nstr(a, 4)): S(Kdiag(y, a), 30) for a in (mpf(1)/10, mpf(1)/4, mpf(1)/2, mpf(1), mpf(2), mpf(3))}
    s = y + mpf(1)/2
    rows[sname]["lim K_a/(2a) = xi(s) xi'(s)/(2 pi y)"] = S(xi(s)*diff(xi, s)/(2*pi*y), 30)
    rows[sname]["xi'/xi(s)"] = S(diff(xi, s)/xi(s), 30)
C["K_a(iy,iy), y=s-1/2"] = rows
C["closed: K_1 at s=3 minus (pi^3/2250 - pi/360)"] = S(Kdiag(mpf(5)/2, 1) - (pi**3/2250 - pi/360), 5)
C["closed: K_2 at s=3 minus ((15 zeta5/(2pi^2))^2 - 1/4)/(10 pi)"] = S(Kdiag(mpf(5)/2, 2) - ((15*z5/(2*pi**2))**2 - mpf(1)/4)/(10*pi), 5)
C["closed: K_1 at s=2 minus ((3 zeta3/(2 pi))^2 - 1/4)/(6 pi)"] = S(Kdiag(mpf(3)/2, 1) - ((3*z3/(2*pi))**2 - mpf(1)/4)/(6*pi), 5)
C["closed: K_1 at s=4 minus ((15 zeta5/(2pi^2))^2-(3 zeta3/(2pi))^2)/(14 pi)"] = S(Kdiag(mpf(7)/2, 1) - ((15*z5/(2*pi**2))**2 - (3*z3/(2*pi))**2)/(14*pi), 5)
C["Gram 3x3 of K_1 at s=2,3,4 nodes"] = [[S(Koff(y1, y2, 1), 20) for y2 in (mpf(3)/2, mpf(5)/2, mpf(7)/2)] for y1 in (mpf(3)/2, mpf(5)/2, mpf(7)/2)]
from mpmath import matrix, eigsy
G3 = matrix(3, 3)
ys = (mpf(3)/2, mpf(5)/2, mpf(7)/2)
for i in range(3):
    for j in range(3): G3[i, j] = Koff(ys[i], ys[j], 1)
C["Gram eigenvalues a=1"] = [S(e, 15) for e in eigsy(G3, eigvals_only=True)]
for i in range(3):
    for j in range(3): G3[i, j] = Koff(ys[i], ys[j], mpf(1)/4)
C["Gram eigenvalues a=1/4"] = [S(e, 15) for e in eigsy(G3, eigvals_only=True)]
out["C_bridge_kernel"] = C
json.dump(out, open(sys.argv[1], "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
