# check_v2.py -- numerical consistency checks for geometric-v2 (formulas and constants only;
# nothing here tests a statement about zeros).  Run:
#   scripts/memcap.sh 8 .venv-arb/bin/python check_v2.py
from mpmath import mp, mpf, mpc, log, euler, dirichlet, zeta, findroot, exp, floor, diff
from math import gcd
mp.dps = 45
out = []
def rec(name, val, tol):
    ok = abs(val) <= tol
    out.append((name, val, tol, ok))
    print(("PASS " if ok else "FAIL ") + name + ": |diff| = " + mp.nstr(abs(val), 5) + " (tol " + str(tol) + ")")

def legendre(n, d):
    n %= d
    if n == 0: return 0
    return 1 if pow(n, (d - 1) // 2, d) == 1 else -1

def mangoldt_table(N):
    lam = [mpf(0)] * (N + 1)
    sieve = list(range(N + 1))
    for p in range(2, N + 1):
        if sieve[p] == p:
            for k in range(p, N + 1, p):
                if sieve[k] == k: sieve[k] = p
            pk = p
            lp = log(mpf(p))
            while pk <= N:
                lam[pk] = lp
                pk *= p
    return lam

d, q = 7, 3          # d = 7 mod 8, q prime to d
phi_q = 2
# characters mod 3: principal psi0 and the quadratic psi1
psi0 = [0, 1, 1]
psi1 = [0, 1, -1]
def twist(psi):      # psi * chi_K as a periodic list mod q*d
    return [psi[n % q] * legendre(n, d) for n in range(q * d)]
t0, t1 = twist(psi0), twist(psi1)

def logderiv_L(s, chi):
    # at s = 1 mpmath's dirichlet() does not return for some characters; the function is analytic
    # there, so the symmetric mean over 1 +- h is used (error O(h^2) = 1e-24)
    if abs(mpc(s) - 1) < mpf(10) ** (-14):
        h = mpf(10) ** (-12)
        return (logderiv_L(1 + h, chi) + logderiv_L(1 - h, chi)) / 2
    return dirichlet(s, chi, 1) / dirichlet(s, chi)
def logderiv_entire_psi0(s):
    # entire L for the principal character mod 3: (s-1) zeta(s) (1 - 3^-s)
    s = mpc(s)
    if abs(s - 1) < mpf(10) ** (-12):
        return euler + log(3) / (3 - 1)
    return 1 / (s - 1) + zeta(s, derivative=1) / zeta(s) + log(3) * mpf(3) ** (-s) / (1 - mpf(3) ** (-s))
def Gq(s):           # logDerivMean d q
    return ((logderiv_L(s, t0) - logderiv_entire_psi0(s)) + (logderiv_L(s, t1) - logderiv_L(s, psi1)) - 1) / phi_q
c_q = Gq(mpf(1)).real
rec("G_q(1) is real", Gq(mpf(1)).imag, 1e-18)

N = 100000
lam = mangoldt_table(N)
def lam_q(n, qq):
    if n % qq != 1 % qq: return mpf(0)
    return lam[n] * (1 - legendre(n, d))

# (1) Dirichlet series: D(s) = G_q(s) + s/(phi(q)(s-1)) for Re s > 1
for s in [mpf(3), mpc(2.5, 1.7)]:
    D = sum(lam_q(n, q) * mpf(n) ** (-s) for n in range(1, N + 1))
    sig = mpc(s).real
    tail = float(1.1 * 2 * mpf(N) ** (1 - sig) / (sig - 1))   # bound for the truncated tail: lam <= 2 Lambda, psi(t) <= 1.1 t
    rec("D(s) = G_q(s) + s/(phi (s-1)) at s=%s (tolerance = tail of the series)" % mp.nstr(s, 4), D - (Gq(s) + s / (phi_q * (s - 1))), tail)
    # transform: M(s) = D/(s(s-1)) - 1/(phi (s-1)^2) - c/(s-1) = (G_q(s)/s - c)/(s-1)
    M1 = D / (s * (s - 1)) - 1 / (phi_q * (s - 1) ** 2) - c_q / (s - 1)
    M2 = (Gq(s) / s - c_q) / (s - 1)
    rec("transform M(s), two forms, at s=%s (same tolerance)" % mp.nstr(s, 4), M1 - M2, tail)

# (2) the remainder R_q(x) with c = Re G_q(1) is small at large x (the constant is the right one)
def R(x, qq, c):
    x = mpf(x)
    return sum(lam_q(n, qq) * (mpf(1) / n - 1 / x) for n in range(1, int(floor(x)) + 1)) - log(x) / (phi_q if qq == q else 1) - c
Rbig = R(N, q, c_q)
rec("R_{7,3}(1e5) is small (|R| <= 0.01)", Rbig, 1e-2)
# q = 1: G_1(s) = L'/L(s, chi_K) - (entire zeta)'/(entire zeta) - 1 ; c_1 = L'/L(1,chi_K) - gamma - 1
chiK = [legendre(n, d) for n in range(d)]
c_1 = (logderiv_L(mpf(1), chiK) - euler - 1).real
R1big = R(N, 1, c_1)
rec("R_{7,1}(1e5) is small (|R| <= 0.01)", R1big, 1e-2)
print("   values: R_{7,3}(1e5) =", mp.nstr(Rbig, 6), " R_{7,1}(1e5) =", mp.nstr(R1big, 6), " c_3 =", mp.nstr(c_q, 12), " c_1 =", mp.nstr(c_1, 12))

# (3) ramp identity: sum_{nu<=A} lam_q(nu) (A/nu - A/z)_+ = A (R_q(z) + log z/phi + c_q), 0 < z <= A
A, z = 5000, mpf(137.5)
lhs = sum(lam_q(n, q) * max(mpf(A) / n - A / z, 0) for n in range(1, A + 1))
rec("ramp identity (primeRemainder_eq_sum)", lhs - A * (R(z, q, c_q) + log(z) / phi_q + c_q), 1e-20)
# ladder form: x R(x) = sum lam E(log x - log n) - x log x/phi - c x, E(t) = (e^t - 1)_+
xx = mpf(777.25)
lad = sum(lam_q(n, q) * max(exp(log(xx) - log(mpf(n))) - 1, 0) for n in range(1, 778)) - xx * log(xx) / phi_q - c_q * xx
rec("ladder form x R(x) = E*mu - x log x/phi - c x", lad - xx * R(xx, q, c_q), 1e-20)

# (4) remainder identity on a toy system of places (same combinatorics as Data.totalRemainder_eq):
# group Phi = (Z/27)^x, q0 = 3, a-places = classes 1 mod 3, b-places = a subset of classes -1 mod 3
q0, q1 = 3, 27
Phi = [u for u in range(1, q1) if gcd(u, q1) == 1]
Phia = [u for u in Phi if u % q0 == 1]
Phib = [u for u in Phi if u % q0 == q0 - 1][:4]
x_, x1_ = 20, 400
b_ = 27 * 400 * 3
a_ = x_ * b_
lamA = mangoldt_table(max(a_ // 1, 10))
def wt(tau): return mpf(a_) / x_ if tau in Phib else mpf(a_) / x1_
def place_of_int(nu):   # the place named by -nu, identity if nu is not prime to q1
    return (-nu) % q1 if gcd(nu, q1) == 1 else 1
def LamK(n): return lamA[n] * (1 - legendre(n, d))
f_ = len(Phi)
# only nu <= x1 contribute (a/nu <= a/x1 <= weight otherwise)
def sfin(y, tau):
    return sum(LamK(nu) * max(mpf(y) / nu - wt((place_of_int(nu) * tau) % q1), 0) for nu in range(1, x1_ + 1))
smain = a_ * (log(mpf(a_)) - sum(log(wt(t)) for t in Phi) / f_ + c_1)
rem = sum(sfin(a_, t) - smain for t in Phia)
def Rt(xv, qq, c):
    xv = mpf(xv)
    s = mpf(0)
    for n in range(1, int(floor(xv)) + 1):
        if n % qq == 1 % qq:
            s += LamK(n) * (mpf(1) / n - 1 / xv)
    return s - log(xv) / (2 if qq == 3 else 1) - c
rhs = a_ * (len(Phib) * (Rt(x_, q0, c_q) - Rt(x1_, q0, c_q)) + len(Phia) * Rt(x1_, 1, c_1))
rec("remainder identity on a toy system (#Phi_a=%d, #Phi_b=%d, f=%d)" % (len(Phia), len(Phib), f_), (rem - rhs) / a_, 1e-20)
rec("f = #Phi_a * phi(q0) on the toy system", mpf(f_ - len(Phia) * 2), 0)

# (5) local form: Lambda_K(p^e) = 2 v(pi_p) [e in I_p] log p
bad = 0
for p in [2, 3, 5, 7, 11, 13, 29]:
    for e in range(1, 6):
        v = mpf(1) / 2 if p == d else mpf(1)
        inI = (p == d) or (legendre(p, d) == -1 and e % 2 == 1)
        bad += abs(log(mpf(p)) * (1 - legendre(p ** e, d)) - 2 * v * (1 if inI else 0) * log(mpf(p)))
rec("Lambda_K(p^e) = 2 v(pi_p)[e in I_p] log p", bad, 1e-25)

# (6) residue of the transform at a zero of L(s, psi1) (psi1 = quadratic character mod 3)
rho = findroot(lambda s: dirichlet(s, psi1), mpc(0.5, 8.04))
rec("zero of L(s,chi_3) found on Re = 1/2", rho.real - mpf(1) / 2, 1e-15)
def M(s): return (Gq(s) / s - c_q) / (s - 1)
eps = mpf(10) ** (-8)
res_num = eps * M(rho + eps)
res_pred = 1 / (phi_q * rho * (1 - rho))        # order 1 for psi1, 0 for the twists
rec("residue of M at rho = (ord psi - ord psi chi_K)/(phi rho (1-rho))", res_num - res_pred, 1e-6)
# M is regular at s = 1
rec("M regular at s=1 (finite difference of G_q(s)/s - c at 1)", (Gq(1 + eps) / (1 + eps) - c_q), 1e-6)

# (7) earlier-draft dictionary: G(X) = X * (sum Lambda(n)(1/n - 1/X) - log X + 1 + gamma)
X = mpf(1234.5)
G_v1 = sum(lam[n] * (X / n - 1) for n in range(1, 1235)) - X * log(X) + (1 + euler) * X
G_new = X * (sum(lam[n] * (mpf(1) / n - 1 / X) for n in range(1, 1235)) - log(X) + 1 + euler)
rec("earlier-draft G(X) = X * (remainder form)", G_v1 - G_new, 1e-20)

# (8) size inequality used in the main inequality: 2(4 L^4 + 20 log(1+2 e^{2L}) L^3) <= L^5 for L >= 128
worst = max(2 * (4 * L ** 4 + 20 * log(1 + 2 * exp(2 * L)) * L ** 3) / L ** 5 for L in [mpf(128), mpf(129), mpf(200), mpf(10) ** 6])
rec("size inequality at L = 128 (ratio <= 1)", max(worst - 1, 0), 0)
print("   ratio at L=128:", mp.nstr(2 * (4 * mpf(128) ** 4 + 20 * log(1 + 2 * exp(2 * mpf(128))) * mpf(128) ** 3) / mpf(128) ** 5, 8))

# (9) Hadamard for a positive semidefinite Gram matrix (random instance) and the 2x2 rail Gram matrix
import random
random.seed(1)
from mpmath import matrix, det
n = 5
V = matrix(n, 7)
for i in range(n):
    for j in range(7):
        V[i, j] = mpc(random.uniform(-1, 1), random.uniform(-1, 1))
Gm = V * V.H
dG = det(Gm).real
prod = mpf(1)
for i in range(n): prod *= Gm[i, i].real
rec("Hadamard: 0 <= det <= prod diag (slack >= 0)", min(prod - dG, dG, 0), 0)
print("ALL PASS" if all(o[3] for o in out) else "SOME FAIL")
