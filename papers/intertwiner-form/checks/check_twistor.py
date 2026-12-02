"""Numerical checks for the section 'The twistor case: GL(4), projective twistor space and its dual'
of 'The twin ladder as a spinor pair with intertwiner'.  Python + mpmath, 34 digits.
Each check prints a label, a description and the relative (or absolute) difference; it PASSES if the
difference is below the tolerance on its line.  Exact (integer) checks print diff=0.0.
Notation: Lam(w) = pi^(-w/2) Gamma(w/2) zeta(w);  Z_Q(sig) = sum over x in Z^n minus 0 of Q(x)^(-sig)."""
from mpmath import (mp, mpf, mpc, zeta, gamma, gammainc, pi, sqrt, exp, log, quad, fabs, re, im, nstr, inf,
                    matrix, det, inverse, altzeta)
import sys, itertools, random
from fractions import Fraction
mp.dps = 34
RES = []
def report(label, desc, d, tol):
    d = fabs(d); ok = d < tol
    RES.append(ok)
    print(f"[{label}] {'PASS' if ok else 'FAIL'}  diff={nstr(d,3)}  (tol {nstr(mpf(tol),1)})  {desc}"); sys.stdout.flush()
def rel(a, b): return fabs(a - b) / max(fabs(a), fabs(b))
def GR(w): return pi ** (-w / 2) * gamma(w / 2)
def Lam(w): return GR(w) * zeta(w)
def c2(s): return Lam(2 * s - 1) / Lam(2 * s)          # GL(2) coefficient of the paper
def c13(s): return Lam(4 * s - 3) / Lam(4 * s)         # projective twistor space
def c22(s): return Lam(4 * s - 3) * Lam(4 * s - 2) / (Lam(4 * s - 1) * Lam(4 * s))   # Grassmannian

# ---------------------------------------------------------------- Epstein zeta by splitting the theta integral
def lattice_points(Qm, bound):
    """all x in Z^n minus 0 with Q(x) <= bound, one of each pair +-x (Fincke-Pohst style enumeration through Cholesky)."""
    n = Qm.rows
    # Cholesky Q = R^T R with R upper triangular, in floats then exact evaluation in mpf
    import math
    A = [[float(Qm[i, j]) for j in range(n)] for i in range(n)]
    Rm = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            sm = A[i][j] - sum(Rm[k][i] * Rm[k][j] for k in range(i))
            if i == j: Rm[i][i] = math.sqrt(sm)
            else: Rm[i][j] = sm / Rm[i][i]
    pts = []
    x = [0] * n
    def rec(i, rest):
        # coordinates i+1..n-1 fixed; choose x[i]
        cen = -sum(Rm[i][j] * x[j] for j in range(i + 1, n)) / Rm[i][i]
        rad = math.sqrt(max(rest, 0.0)) / Rm[i][i]
        lo = math.ceil(cen - rad - 1e-9); hi = math.floor(cen + rad + 1e-9)
        for xi in range(lo, hi + 1):
            x[i] = xi
            t = Rm[i][i] * xi + sum(Rm[i][j] * x[j] for j in range(i + 1, n))
            r2 = rest - t * t
            if r2 < -1e-9: continue
            if i == 0:
                if any(x): pts.append(tuple(x))
            else: rec(i - 1, r2)
        x[i] = 0
    rec(n - 1, bound * (1 + 1e-9))
    half = [p for p in pts if next(c for c in p if c) > 0]   # first non-zero coordinate positive
    return half
def qval(Qm, p):
    n = Qm.rows
    return sum(Qm[i, j] * p[i] * p[j] for i in range(n) for j in range(n))
def epstein(Qm, sig, alpha=1, digits=27):
    """Z_Q(sig) for a positive form in n variables, any complex sig (not a pole):
    pi^-sig Gamma(sig) Z_Q(sig) = sum' (pi Q(x))^-sig Gamma(sig, pi alpha Q(x))
        + D sum' (pi Q^-1(k))^(sig-n/2) Gamma(n/2-sig, pi Q^-1(k)/alpha) + D alpha^(sig-n/2)/(sig-n/2) - alpha^sig/sig,
    D = det(Q)^(-1/2).  The value does not depend on alpha > 0."""
    n = Qm.rows; alpha = mpf(alpha)
    D = 1 / sqrt(det(Qm)); Qi = inverse(Qm)
    cut = (digits * log(10) + 6) / pi
    tot = mpc(0)
    for p in lattice_points(Qm, float(cut / alpha)):
        q = qval(Qm, p); tot += 2 * (pi * q) ** (-sig) * gammainc(sig, pi * alpha * q)
    for p in lattice_points(Qi, float(cut * alpha)):
        q = qval(Qi, p); tot += 2 * D * (pi * q) ** (sig - mpf(n) / 2) * gammainc(mpf(n) / 2 - sig, pi * q / alpha)
    tot += D * alpha ** (sig - mpf(n) / 2) / (sig - mpf(n) / 2) - alpha ** sig / sig
    return tot * pi ** sig / gamma(sig)
def completed(Qm, sig, alpha=1): return pi ** (-sig) * gamma(sig) * epstein(Qm, sig, alpha)

print("===== (b) projective twistor space: I_{1,3}(s) -> I_{3,1}(1-s), coefficient Lam(4s-3)/Lam(4s) =====")
s = mpc("1.3", "0.7")
# W1: p-adic shells in Q_p^3
for p in (2, 3, 5, 7, 11, 13):
    z = mpf(p) ** (3 - 4 * s)
    shell = 1 + sum(mpf(p) ** (3 * m) * (1 - mpf(p) ** (-3)) * mpf(p) ** (-4 * m * s) for m in range(1, 400))
    closed = (1 - mpf(p) ** (-4 * s)) / (1 - mpf(p) ** (3 - 4 * s))
    report("W1", f"p={p}: 1 + sum_m vol(shell m in Q_p^3) p^(-4ms) = (1-p^-4s)/(1-p^(3-4s)), s=1.3+0.7i", rel(shell, closed), mpf(10) ** -30)
# W1b: exact count of the shells: number of x in (p^-M Z/Z)^3 of order p^m is p^(3m) - p^(3m-3)
for p, M in ((2, 5), (3, 3), (5, 2)):
    cnt = {}
    N = p ** M
    for x in itertools.product(range(N), repeat=3):
        v = min((M if c == 0 else min(M, next(k for k in range(M + 1) if c % p ** (k + 1))) ) for c in x)
        cnt[M - v] = cnt.get(M - v, 0) + 1
    ok = all(cnt[m] == (p ** (3 * m) - p ** (3 * m - 3) if m else 1) for m in range(M + 1))
    report("W1b", f"p={p}: number of points of (Q_p/Z_p)^3 of order p^m equals p^3m - p^(3m-3), m<={M} (exact count)", 0 if ok else 1, mpf(10) ** -30)
# W2: archimedean integral over R^3
for ss in (mpc("1.3", "0.7"), mpc("1.5", "2.0")):
    val = 4 * pi * quad(lambda r: r * r * (1 + r * r) ** (-2 * ss), [0, 1, 4, 20, inf])
    report("W2", f"int over R^3 of (1+|x|^2)^(-2s) dx = Gamma_R(4s-3)/Gamma_R(4s), s={nstr(ss,3)}", rel(val, GR(4 * ss - 3) / GR(4 * ss)), mpf(10) ** -28)
# W3: Euler product
PR = [p for p in range(2, 6000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
sE = mpc("2.5", "1.5")
prod = GR(4 * sE - 3) / GR(4 * sE)
for p in PR: prod *= (1 - mpf(p) ** (-4 * sE)) / (1 - mpf(p) ** (3 - 4 * sE))
report("W3", "c_R(s) * prod_(p<=6000) c_p(s) = Lam(4s-3)/Lam(4s) at s=2.5+1.5i (tail of the product ~1e-25)", rel(prod, c13(sE)), mpf(10) ** -22)

# W4: the lattice Z^4: Jacobi's formula Z(sig) = 8 (1-4^(1-sig)) zeta(sig) zeta(sig-1)
I4 = matrix(4); 
for i in range(4): I4[i, i] = 1
def jac(sig): return 8 * (1 - mpf(4) ** (1 - sig)) * zeta(sig) * zeta(sig - 1)
R = 9; tot = mpf(0)
for x in itertools.product(range(-R, R + 1), repeat=4):
    q = x[0] * x[0] + x[1] * x[1] + x[2] * x[2] + x[3] * x[3]
    if q: tot += mpf(q) ** (-16)
report("W4a", "Z^4: direct lattice sum (|x_i|<=9) at sig=16 against 8(1-4^(1-sig)) zeta(sig) zeta(sig-1)", rel(tot, jac(mpf(16))), mpf(10) ** -27)
for sig in (mpc("0.8", "2.3"), mpc("1.0", "5.0"), mpf("3.7")):
    report("W4b", f"Z^4: value from the split theta integral (alpha=1.3) against Jacobi's formula, sig={nstr(sig,3)}", rel(epstein(I4, sig, mpf("1.3")), jac(sig)), mpf(10) ** -24)
    f = lambda w: pi ** (-w) * gamma(w) * jac(w)
    report("W4c", f"Z^4: pi^-sig Gamma(sig) Z(sig) is invariant under sig -> 2-sig (Jacobi's formula, mpmath zeta), sig={nstr(sig,3)}", rel(f(sig), f(2 - sig)), mpf(10) ** -30)
    cc = Lam(2 * sig - 3) / Lam(2 * sig)      # c13 at s = sig/2
    lhs = jac(sig) / (2 * zeta(2 * sig)); rhs = cc * jac(2 - sig) / (2 * zeta(4 - 2 * sig))
    report("W4d", f"Z^4: E(1,s) = [Lam(4s-3)/Lam(4s)] E(1,1-s) with E = Z/(2 zeta(4s)), s = sig/2", rel(lhs, rhs), mpf(10) ** -30)

# W5: a random positive quaternary form
random.seed(20261202)
def randform(n, spread):
    G = matrix(n)
    for i in range(n):
        for j in range(n):
            G[i, j] = (1 if i == j else 0) + spread * mpf(random.uniform(-1, 1))
    return G * G.T
Q4 = randform(4, 0.3)
print("      random quaternary form Q =", [[nstr(Q4[i, j], 8) for j in range(4)] for i in range(4)], " det =", nstr(det(Q4), 12))
tot = mpf(0); R = 13
for x in itertools.product(range(-R, R + 1), repeat=4):
    if any(x): tot += qval(Q4, x) ** (-18)
report("W5a", "random form: direct lattice sum (|x_i|<=13) at sig=18 against the split theta integral", rel(tot, epstein(Q4, mpf(18), 1)), mpf(10) ** -22)
for sig in (mpc("0.8", "2.3"), mpc("1.0", "5.0"), mpc("1.6", "-3.1")):
    a = epstein(Q4, sig, mpf("0.8")); b = epstein(Q4, sig, mpf("1.7"))
    report("W5b", f"random form: Z_Q(sig) independent of the splitting point (alpha=0.8 against 1.7), sig={nstr(sig,3)}", rel(a, b), mpf(10) ** -22)
    lhs = pi ** (-sig) * gamma(sig) * a
    rhs = pi ** (sig - 2) * gamma(2 - sig) * epstein(inverse(Q4), 2 - sig, mpf("2.1")) / sqrt(det(Q4))
    report("W5c", f"random form: pi^-sig Gamma(sig) Z_Q(sig) = det(Q)^(-1/2) pi^(sig-2) Gamma(2-sig) Z_(Q^-1)(2-sig) (alpha=0.8 against 2.1), sig={nstr(sig,3)}", rel(lhs, rhs), mpf(10) ** -22)
    cc = Lam(2 * sig - 3) / Lam(2 * sig)
    lhs = a / (2 * zeta(2 * sig)); rhs = cc * epstein(inverse(Q4), 2 - sig, mpf("2.1")) / (2 * zeta(4 - 2 * sig)) / sqrt(det(Q4))
    report("W5d", f"random form: E(g,s) = |det g|^-1 [Lam(4s-3)/Lam(4s)] E(g^-T,1-s), s = sig/2", rel(lhs, rhs), mpf(10) ** -22)

# W6: the coefficient as a constant term.  Q_h(x', x4) = Q'(x' + x4 h) + B x4^2, Q' ternary, h in (R/Z)^3:
#   mean over h of Z_{Q_h}(sig) = Z_{Q'}(sig) + 2 zeta(2sig) * [Lam(2sig-3)/Lam(2sig)] * det(Q')^(-1/2) B^(3/2-sig).
#   The mean is taken over h in ((1/N)Z/Z)^3; the error is of size exp(-2 pi N sqrt(B / lambda_max(Q'))).
Q3 = randform(3, 0.12); Bq = mpf(7); N = 5
import math
lmax = max(abs(complex(e)) for e in mp.eig(Q3)[0])
alias = math.exp(-2 * math.pi * N * math.sqrt(float(Bq) / lmax))
print("      ternary form Q' =", [[nstr(Q3[i, j], 8) for j in range(3)] for i in range(3)], " B =", Bq, " N =", N, " predicted aliasing error ~", "%.1e" % alias)
def Qh(h):
    M = matrix(4)
    for i in range(3):
        for j in range(3): M[i, j] = Q3[i, j]
    v = Q3 * matrix(h)
    for i in range(3): M[i, 3] = M[3, i] = v[i]
    M[3, 3] = sum(v[i] * h[i] for i in range(3)) + Bq
    return M
for sig in (mpc("0.8", "2.3"),):
    acc = mpc(0); nh = 0
    for hh in itertools.product(range(N), repeat=3):
        neg = tuple((-c) % N for c in hh)
        if neg < hh: continue                      # Z_{Q_{-h}} = Z_{Q_h}
        wgt = 1 if neg == hh else 2
        acc += wgt * epstein(Qh([mpf(c) / N for c in hh]), sig, mpf("0.6")); nh += 1
    mean = acc / N ** 3
    coeff = (mean - epstein(Q3, sig, 1)) / (2 * zeta(2 * sig) * Bq ** (mpf(3) / 2 - sig) / sqrt(det(Q3)))
    print(f"      {nh} forms evaluated; extracted coefficient = {nstr(coeff, 25)}")
    print(f"      Lam(2sig-3)/Lam(2sig)                 = {nstr(Lam(2 * sig - 3) / Lam(2 * sig), 25)}")
    report("W6", f"constant term along the radical of P_(3,1): coefficient extracted from the mean over h against Lam(4s-3)/Lam(4s), s=sig/2, sig={nstr(sig,3)}", rel(coeff, Lam(2 * sig - 3) / Lam(2 * sig)), mpf(10) ** -20)

print("\n===== (c) the Grassmannian: I_{2,2}(s) -> I_{2,2}(1-s), coefficient Lam(4s-3)Lam(4s-2)/(Lam(4s-1)Lam(4s)) =====")
# W7: p-adic, exact: sum over x in M_2(Q_p/Z_p) of H(x)^(-4s), H = max(1,|x_ij|,|det x|) = order of the group generated by the rows.
def val(c, p, cap):
    if c == 0: return cap
    k = 0
    while c % p == 0 and k < cap: c //= p; k += 1
    return k
for p, M in ((2, 5), (3, 3), (5, 2)):
    N = p ** M; cnt = [0] * (2 * M + 1)
    for a, b, c, d in itertools.product(range(N), repeat=4):
        vmin = min(val(a, p, M), val(b, p, M), val(c, p, M), val(d, p, M))
        dt = a * d - b * c
        vd = val(dt, p, 2 * M) if dt else 2 * M
        cnt[max(0, M - vmin, 2 * M - vd)] += 1
    # coefficients of (1-t)(1-pt)/((1-p^2 t)(1-p^3 t)) = sum_k a_k t^k
    ser = [Fraction(0)] * (M + 1)
    geo = [sum(Fraction(p) ** (2 * i + 3 * (k - i)) for i in range(k + 1)) for k in range(M + 1)]
    for k in range(M + 1):
        ser[k] = geo[k] - (1 + p) * (geo[k - 1] if k >= 1 else 0) + p * (geo[k - 2] if k >= 2 else 0)
    ok = all(cnt[k] == ser[k] for k in range(M + 1))
    print(f"      p={p}: counts for H = p^k, k=0..{M}: {cnt[:M+1]}")
    report("W7", f"p={p}: #(x in M_2(Q_p/Z_p): H(x)=p^k) = coefficient of t^k in (1-t)(1-pt)/((1-p^2t)(1-p^3t)), k<={M} (exact count)", 0 if ok else 1, mpf(10) ** -30)
# W8: archimedean: int over M_2(R) of [(1+a^2)(1+b^2)]^(-2s), a,b singular values; dx = 4 pi^2 |a^2-b^2| da db on a>b>0
mp.dps = 26
for ss in (mpf("1.6"), mpc("1.4", "0.5")):
    g = lambda t: (1 + t * t) ** (-2 * ss)
    inner = lambda a: quad(lambda b: (a * a - b * b) * g(b), [0, a])
    val8 = 4 * pi ** 2 * quad(lambda a: g(a) * inner(a), [0, 1, 3, 10, 40, inf])
    ex = GR(4 * ss - 3) * GR(4 * ss - 2) / (GR(4 * ss - 1) * GR(4 * ss))
    report("W8", f"int over M_2(R) of det(1+x x^T)^(-2s) dx = Gamma_R(4s-3)Gamma_R(4s-2)/(Gamma_R(4s-1)Gamma_R(4s)), s={nstr(ss,3)}", rel(val8, ex), mpf(10) ** -20)
mp.dps = 34
norm = 4 * pi ** 2 * quad(lambda a: exp(-pi * a * a) * quad(lambda b: (a * a - b * b) * exp(-pi * b * b), [0, a]), [0, 1, 3, 8])
report("W8b", "normalisation of the measure: 4 pi^2 int_(a>b>0) (a^2-b^2) exp(-pi(a^2+b^2)) da db = 1", fabs(norm - 1), mpf(10) ** -28)
# W9: Gindikin-Karpelevich products
def gk(lam, inv):
    r = mpc(1)
    for i, j in inv: r *= Lam(lam[i] - lam[j]) / Lam(lam[i] - lam[j] + 1)
    return r
s = mpc("1.3", "0.7")
def blocks(zi, zj, ni, nj):
    """block formula: prod_k Lam(z_i-z_j-(n_i-n_j)/2+k-n_j+1)/Lam(z_i-z_j-(n_i-n_j)/2+k+1), and the same as a product of c_1"""
    Z = zi - zj - mpf(ni - nj) / 2
    tel = mpc(1); full = mpc(1)
    for k in range(ni):
        tel *= Lam(Z + k - nj + 1) / Lam(Z + k + 1)
        for l in range(nj): full *= Lam(Z + k - l) / Lam(Z + k - l + 1)
    return tel, full
t13, f13 = blocks(4 * s - 2, 0, 1, 3); t31, f31 = blocks(4 * s - 2, 0, 3, 1); t22, f22 = blocks(4 * s - 2, 0, 2, 2)
report("W9a", "block formula, blocks (1,3), (3,1), (2,2) with z1-z2 = 4s-2: telescoped and full products against Lam(4s-3)/Lam(4s) and the two-ratio formula", max(rel(t13, c13(s)), rel(f13, c13(s)), rel(t31, c13(s)), rel(f31, c13(s)), rel(t22, c22(s)), rel(f22, c22(s))), mpf(10) ** -30)
report("W9a", "P_(1,3) inside the Borel series: lambda = (4s-1, 0, 1, 2), product over the roots e1-e2, e1-e3, e1-e4 against Lam(4s-3)/Lam(4s)", rel(gk([4 * s - 1, 0, 1, 2], [(0, 1), (0, 2), (0, 3)]), c13(s)), mpf(10) ** -30)
lam22 = [-mpf(3) / 2, -mpf(1) / 2, mpf(1) / 2 - 4 * s, mpf(3) / 2 - 4 * s]
report("W9b", "P_(2,2): product over e1-e3, e1-e4, e2-e3, e2-e4 with lambda = (-3/2,-1/2,1/2-4s,3/2-4s) against the two-ratio formula", rel(gk(lam22, [(0, 2), (0, 3), (1, 2), (1, 3)]), c22(s)), mpf(10) ** -30)
report("W9c", "c_(1,3)(s) = c_2(2s) c_2(2s-1/2) c_2(2s-1) and c_(2,2)(s) = c_2(2s-1/2)^2 c_2(2s) c_2(2s-1)", max(rel(c13(s), c2(2 * s) * c2(2 * s - mpf(1) / 2) * c2(2 * s - 1)), rel(c22(s), c2(2 * s - mpf(1) / 2) ** 2 * c2(2 * s) * c2(2 * s - 1))), mpf(10) ** -30)
for t in (mpf(5), mpf("14.134725141734693790457251983562")):
    sa = mpc(mpf(1) / 2, t / 4)
    report("W9d", f"unitary axis Re s = 1/2: |c_(1,3)| = |c_(2,2)| = 1 at 4s = 2+{nstr(t,8)}i", max(fabs(fabs(c13(sa)) - 1), fabs(fabs(c22(sa)) - 1)), mpf(10) ** -28)

print("\n===== (d) one twistor line =====")
# W10: fibre integral, real place: int_R F(x e + f) dx = c_R(2s) |e|^(4s-2) area(e,f)^(1-4s) for F = |u|^(-4s)
e = [mpf("0.3"), mpf("-1.1"), mpf("0.7"), mpf("0.4")]; f = [mpf("1.2"), mpf("0.5"), mpf("-0.8"), mpf("0.9")]
ee = sum(a * a for a in e); ff = sum(a * a for a in f); ef = sum(a * b for a, b in zip(e, f))
for ss in (mpc("1.3", "0.7"),):
    v = quad(lambda x: (x * x * ee + 2 * x * ef + ff) ** (-2 * ss), [-inf, -3, 0, 3, inf])
    ex = GR(4 * ss - 1) / GR(4 * ss) * ee ** (2 * ss - 1) * (ee * ff - ef * ef) ** ((1 - 4 * ss) / 2)
    report("W10", "real place: integral of |x e + f|^(-4s) over x = c_R(2s) |e|^(4s-2) area(e,f)^(1-4s)", rel(v, ex), mpf(10) ** -28)
    v2 = 2 * pi * quad(lambda r: r * (1 + r * r) ** ((1 - 4 * ss) / 2), [0, 1, 5, inf])
    report("W10b", "real place, base: int over R^2 of (1+|y|^2)^((1-4s)/2) dy = Gamma_R(4s-3)/Gamma_R(4s-1) (GL(3), parameter (4s-1)/3)", rel(v2, GR(4 * ss - 3) / GR(4 * ss - 1)), mpf(10) ** -28)
# W11: p-adic: fibre shells p^m(1-1/p), base shells p^(2m)(1-p^-2) with weight p^(m(1-4s)); product = shells of Q_p^3
for p in (2, 3, 7):
    fib = 1 + sum((1 - mpf(1) / p) * mpf(p) ** (m * (1 - 4 * s)) for m in range(1, 400))
    base = 1 + sum((1 - mpf(p) ** -2) * mpf(p) ** (2 * m) * mpf(p) ** (m * (1 - 4 * s)) for m in range(1, 400))
    tot = (1 - mpf(p) ** (-4 * s)) / (1 - mpf(p) ** (3 - 4 * s))
    report("W11", f"p={p}: (shell sum on the line, parameter 2s) x (shell sum on Q_p^2, weight p^(m(1-4s))) = shell sum on Q_p^3", rel(fib * base, tot), mpf(10) ** -30)
# W12: Mellin convolution for Z^2 + Z^2:  with M(z) = pi^-z Gamma(z) Z_{Z^2}(z), Z_{Z^2} = 4 zeta(z) beta(z),
#   pi^-sig Gamma(sig) Z_{Z^4}(sig) = 2 M(sig) + (1/2 pi i) int_{Re z = c} M(z) M(sig - z) dz,   1 < c < Re sig - 1
def beta(z): return (zeta(z, mpf(1) / 4) - zeta(z, mpf(3) / 4)) / mpf(4) ** z
def M2(z): return pi ** (-z) * gamma(z) * 4 * zeta(z) * beta(z)
sig = mpf(5); c = mpf("2.5")
integ = quad(lambda t: M2(mpc(c, t)) * M2(sig - mpc(c, t)), [-40, -20, -10, -5, 0, 5, 10, 20, 40]) / (2 * pi)
lhs12 = pi ** (-sig) * gamma(sig) * jac(sig); rhs12 = 2 * M2(sig) + integ
print("      W12: left side", nstr(lhs12, 30), " right side", nstr(rhs12, 30))
report("W12", "Mellin convolution: pi^-5 Gamma(5) Z_(Z^4)(5) = 2 M(5) + (1/2 pi i) int M(z) M(5-z) dz on Re z = 2.5, M for Z^2", rel(lhs12, rhs12), mpf(10) ** -20)
mp.dps = 34

print("\n===== (e) annihilator duality, n = 4 =====")
def rand_unimodular(n, rng):
    Mx = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(40):
        i, j = rng.sample(range(n), 2); c = rng.randint(-3, 3)
        if rng.random() < 0.5: Mx[i] = [a + c * b for a, b in zip(Mx[i], Mx[j])]
        else:
            for r in range(n): Mx[r][i] += c * Mx[r][j]
    return Mx
def inv_int(Mx):
    n = len(Mx); A = [[Fraction(v) for v in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(Mx)]
    for c in range(n):
        pv = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[pv] = A[pv], A[c]
        A[c] = [v / A[c][c] for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0: A[r] = [v - A[r][c] * w for v, w in zip(A[r], A[c])]
    return [[int(v) for v in row[n:]] for row in A]
rng = random.Random(4); ok = True
for trial in range(200):
    k = rand_unimodular(4, rng); ki = inv_int(k)
    for a in (1, 2, 3):
        b = 4 - a
        rows = ki[4 - a:]; cols = [[k[r][c] for c in range(b)] for r in range(4)]
        prod = [[sum(rows[i][r] * cols[r][j] for r in range(4)) for j in range(b)] for i in range(a)]
        ok &= all(v == 0 for row in prod for v in row)
report("E4", "200 random k in GL_4(Z): (last a rows of k^-1)(first b columns of k) = 0 for (a,b) = (1,3), (2,2), (3,1) (exact)", 0 if ok else 1, mpf(10) ** -30)

print(f"\nTOTAL: {sum(RES)} passed, {len(RES) - sum(RES)} failed, of {len(RES)}")
