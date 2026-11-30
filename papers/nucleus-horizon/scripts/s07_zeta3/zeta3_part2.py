import json, sys
from mpmath import *
out = {}
def S(x, n=30): return nstr(x, n)
# ---- 1. null PSLQ tests at 100 digits ----
mp.dps = 110
z3, z5 = zeta(3), zeta(5); logA = log(glaisher)
def Lfun(s): return -zeta(s, derivative=1)/zeta(s)
def M(s): return Lfun(s)/(s*(s-1)) - 1/(s-1)**2 + (1+euler)/(s-1)
def kappa(t):
    t = abs(t); et = exp(t); tot = mpf(0); n = 1
    while True:
        term = (2*pi**2*n**4*exp(9*t/4) - 3*pi*n**2*exp(5*t/4))*exp(-pi*n*n*et)
        tot += term
        if pi*n*n*et > 300 and n > 1: break
        n += 1
    return tot
grid = [mpf(k)/2 for k in range(-12, 13)]; hgrid = [mpf(k)/2 for k in range(0, 13)]
names = ["x", "1", "pi", "pi^2", "1/pi", "zeta3", "zeta3/pi", "zeta3/pi^2", "zeta5", "zeta5/pi^2", "logpi", "gamma", "log2", "Catalan", "logA"]
def basis(m): return [m, 1, pi, pi**2, 1/pi, z3, z3/pi, z3/pi**2, z5, z5/pi**2, log(pi), euler, log(2), catalan, logA]
tests = {"L(3)=-zeta'/zeta(3)": Lfun(3), "M(3)": M(3), "L(5)": Lfun(5), "zeta'(3)": zeta(3, derivative=1),
         "mu_0=int kappa": quad(kappa, grid), "mu_2": quad(lambda t: t*t*kappa(t), grid), "mu_4": quad(lambda t: t**4*kappa(t), grid),
         "half-line mu_1": quad(lambda t: t*kappa(t), hgrid), "kappa(0)": kappa(mpf(0))}
nul = {"basis": names, "dps": 110, "tol": "1e-95", "maxcoeff": 10**5, "rows": {}}
for k, v in tests.items():
    r = pslq(basis(v), tol=mpf(10)**-95, maxcoeff=10**5, maxsteps=10**6)
    nul["rows"][k] = {"value": S(v, 42), "relation": r}
out["null_pslq_100_digits"] = nul
# positive controls at 100 digits (same basis must recover a planted relation)
ctrl = 3*z3/(2*pi)
out["control: pslq on 3zeta3/(2pi) in same basis"] = pslq(basis(ctrl), tol=mpf(10)**-95, maxcoeff=10**5, maxsteps=10**6)

# ---- 2. bridge energies at t=0 ----
mp.dps = 30
def xi(s): return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def dlogxi(s): return 1/s + 1/(s-1) - log(pi)/2 + psi(0, s/2)/2 + zeta(s, derivative=1)/zeta(s)
def energies(h, a):
    c = cos(pi*h/a); sn = sin(pi*h/a)
    def omega(r):
        if r == 0: return mpf(0)
        x = pi*r/a
        if x > 60: return 4*pi*r*sn*exp(-x)/(2*a*h)
        return pi*r*sn*sinh(x)/(a*h*(cosh(x)+c)**2)
    def parts(r):
        s = mpf(1)/2 + a - 1j*r          # f(r+ia) = xi(1/2-a+ir) = xi(1/2+a-ir)
        u = xi(s); du = -dlogxi(s)*u      # xi'(1/2-a+ir) = -xi'(1/2+a-ir)
        fp = 1j*du                        # f'(z) = i xi'(1/2+iz)
        W = -im(fp*conj(u))
        D = W/a
        Cc = -im(u*u)/(2*a*r) if r != 0 else D
        return D, Cc
    def ep(r): D, Cc = parts(r); return omega(r)*(D + Cc)/2
    def em(r): D, Cc = parts(r); return omega(r)*(D - Cc)/2
    pts = [0, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 90]
    Ep = quad(ep, pts); Em = quad(em, pts); norm = quad(omega, pts)
    m2 = quad(lambda r: r*r*omega(r), pts)
    sp = mpf(1)/2 + h
    Wh = xi(sp)**2*dlogxi(sp)
    return {"a": S(a, 5), "h": S(h, 5), "E_plus": S(Ep, 25), "E_minus": S(Em, 25), "E_plus-E_minus": S(Ep-Em, 25), "W_h(0)/h = xi xi'(1/2+h)/h": S(Wh/h, 25),
            "identity_resid": S(Ep-Em-Wh/h, 5), "int omega - 1": S(norm-1, 5), "int r^2 omega-(a^2-h^2)": S(m2-(a*a-h*h), 5), "E_minus/E_plus": S(Em/Ep, 15)}
en = {}
for nm, h in (("s=2 (h=3/2)", mpf(3)/2), ("s=3 (h=5/2)", mpf(5)/2), ("s=4 (h=7/2)", mpf(7)/2)):
    en[nm] = {"a=4": energies(h, mpf(4))}
en["s=3 (h=5/2)"]["a=3"] = energies(mpf(5)/2, mpf(3))
en["critical-strip reference (h=1/4)"] = {"a=1/2": energies(mpf(1)/4, mpf(1)/2)}
out["bridge_energies_t=0"] = en

# ---- 3. functional-equation identity for odd values ----
mp.dps = 50
fe = {}
for k in (1, 2, 3):
    lhs = zeta(-2*k, derivative=1); rhs = (-1)**k*factorial(2*k)*zeta(2*k+1)/(2*(2*pi)**(2*k))
    fe["zeta'(-%d) - (-1)^k (2k)! zeta(%d)/(2 (2pi)^(2k))" % (2*k, 2*k+1)] = S(lhs-rhs, 5)
out["FE_odd"] = fe
# ---- 4. CUE cumulants of log|Z| (Keating-Snaith): Q_n(N) = (1-2^{1-n}) sum_{j=1}^N psi^{(n-1)}(j) ----
cu = {}
for N in (10, 100, 1000, 10000):
    cu["N=%d" % N] = {"Q3": S((1-mpf(2)**-2)*nsum(lambda j: psi(2, j), [1, N]), 15), "Q4": S((1-mpf(2)**-3)*nsum(lambda j: psi(3, j), [1, N]), 15)}
cu["limits"] = {"Q3=-(3/2)zeta(2)": S(-mpf(3)/2*zeta(2), 15), "Q4=21 zeta(3)/4": S(21*zeta(3)/4, 15)}
out["CUE_cumulants"] = cu
# ---- 5. plane partitions vs Wright ----
Nmax = 3000
sig2 = [0]*(Nmax+1)
for d in range(1, Nmax+1):
    for m in range(d, Nmax+1, d): sig2[m] += d*d
pp = [1] + [0]*Nmax
for n in range(1, Nmax+1):
    pp[n] = sum(sig2[k]*pp[n-k] for k in range(1, n+1))//n
def wright(n):
    z = zeta(3)
    return z**(mpf(7)/36)*exp(zeta(-1, derivative=1))/(mpf(2)**(mpf(11)/36)*sqrt(3*pi))*mpf(n)**(-mpf(25)/36)*exp(3*z**(mpf(1)/3)*(mpf(n)/2)**(mpf(2)/3))
out["plane_partitions"] = {"pp(10)": pp[10], "ratio pp(n)/Wright(n)": {str(n): S(mpf(pp[n])/wright(n), 10) for n in (100, 300, 1000, 3000)}}
# ---- 6. physics numbers ----
z = zeta(3)
kB = mpf("1.380649e-23"); hbar = mpf("1.054571817e-34"); c = mpf("299792458")
Tc = mpf("2.7255")
ph = {"2 zeta3/pi^2": S(2*z/pi**2, 15), "n_gamma(2.7255 K) per cm^3": S(2*z/pi**2*(kB*Tc/(hbar*c))**3*1e-6, 8),
      "s/n photon gas = 2 pi^4/(45 zeta3)": S(2*pi**4/(45*z), 12), "<E>/kT = pi^4/(30 zeta3)": S(pi**4/(30*z), 12),
      "pi^4/(30 zeta3) in bits": S(pi**4/(30*z)/log(2), 10),
      "fermion number factor (3/4) zeta3/pi^2 per dof": S(mpf(3)/4*z/pi**2, 12), "fermion <E>/kT = 7 pi^4/(180 zeta3)": S(7*pi**4/(180*z), 12),
      "QED C2 = 197/144 + pi^2/12 - (pi^2/2) ln2 + (3/4) zeta3": S(mpf(197)/144 + pi**2/12 - pi**2/2*log(2) + mpf(3)/4*z, 15),
      "muon 2-loop c2 = 156815/5184 - 518 pi^2/81 - 895 zeta3/36 + 67 pi^4/720 + 53 pi^2 ln2/6": S(mpf(156815)/5184 - 518*pi**2/81 - 895*z/36 + 67*pi**4/720 + 53*pi**2*log(2)/6, 12),
      "muon 1-loop (25/4 - pi^2)/2": S((mpf(25)/4 - pi**2)/2, 12),
      "BCS jump 12/(7 zeta3)": S(12/(7*z), 12), "BCS GL coefficient 7 zeta3/(8 pi^2)": S(7*z/(8*pi**2), 12),
      "trap BEC kTc/(hbar omega N^(1/3)) = zeta3^(-1/3)": S(z**(-mpf(1)/3), 12),
      "XXX <S^z_1 S^z_3> = 1/12 - (4/3) ln2 + (3/4) zeta3": S(mpf(1)/12 - mpf(4)/3*log(2) + mpf(3)/4*z, 12),
      "XXX <S^z_1 S^z_2> = 1/12 - (1/3) ln2": S(mpf(1)/12 - log(2)/3, 12),
      "phi^4 3-loop coefficient 145/8 + 12 zeta3": S(mpf(145)/8 + 12*z, 12),
      "QCD beta3 (nf=0) = 149753/6 + 3564 zeta3": S(mpf(149753)/6 + 3564*z, 12),
      "Mahler m(1+x+y+z) = 7 zeta3/(2 pi^2)": S(7*z/(2*pi**2), 12),
      "Casimir high-T coefficient zeta3/(8 pi)": S(z/(8*pi), 12),
      "1/zeta3 (3 integers coprime)": S(1/z, 12), "4G/pi (spanning-tree entropy, Z^2)": S(4*catalan/pi, 12), "G/pi (dimer entropy, Z^2)": S(catalan/pi, 12),
      "Dyson-Widom constant log c0 = (1/12) ln2 + 3 zeta'(-1)": S(log(2)/12 + 3*zeta(-1, derivative=1), 12)}
out["physics_numbers"] = ph
json.dump(out, open(sys.argv[1], "w"), indent=1, default=str)
print(json.dumps(out, indent=0, default=str))
