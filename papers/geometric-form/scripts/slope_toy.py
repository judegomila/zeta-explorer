"""slope_toy.py -- exact checks for 01-slopes.md, Section 3 (defect formula) on toy twisted lattices over Q.

Model (a twisted lattice in the sense of New/Reduction/Lattices/TwistedLattice.lean with K = Q, so
that Aut(C) acts trivially on all numbers and every sup over sigma, iota is a value):
  V = Q^D with the standard inner product; twists T = {1} u {theta_p : p in P} u {0};
  Theta_1 = A (M x D rational, injective), Space(1) = Q^M standard, Gram matrix = identity;
  Theta_{theta_p} = A_p (M x D integral, injective), lattice(theta_p, p) = Z_p^M; theta_p allowed at p only;
  twist 0: Theta = identity of Q^D, lattice Z_q^D, allowed at the primes q outside P.
  The family theta has theta(p) = theta_p for p in P and theta(q) = 0 otherwise.
  Integral vectors at p:  F_p = {v : A_p v in Z_p^M}.   Z(xi) = det(Theta_xi^T Theta_xi).
Checked, with exact rational arithmetic (python Fractions):
  (T1) defect formula, n' = 0:  for a rational basis w of V
       det(w^T A^T A w) * prod_p p^(2 e_p(w)) * prod_p |Z(1)/Z(theta_p)|_p
            =  prod_p p^( 2 len_p(F_p/(F_p cap Y_p)) + v_p disc(F_p, H_{theta_p}) ),   Y_p = Z_p-span of w,
       where e_p(w) = len_p(Y_p/(F_p cap Y_p)) is the least loss of a matrix carrying w into F_p.
       In logarithms: c + 2 delta + b_volume = sum_p (2 len_p + v_p disc_p) log p >= 0.
  (T2) 2 deg(F, H_1) = h_fin(Z(1)/Z(theta)) - sum_p v_p(disc_p) log p   (degree of the bundle of integral vectors).
  (T3) the inequality of covolume_add_index_nonneg with n' > 0 (completion by z with denominators gamma_p):
       0 <= c_y + 2 delta_y + n'(b_short + b_denom) + b_volume, slack printed.
Run:  memcap.sh 8 python -I slope_toy.py
"""
import random
from fractions import Fraction as F
from math import log
random.seed(20261202)
PR = [2, 3, 5, 7]

def vp(x, p):
    x = F(x)
    if x == 0: return 10 ** 9
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
def det(Mx):
    A = [r[:] for r in Mx]; n = len(A); d = F(1)
    for k in range(n):
        piv = next((i for i in range(k, n) if A[i][k] != 0), None)
        if piv is None: return F(0)
        if piv != k: A[k], A[piv] = A[piv], A[k]; d = -d
        d *= A[k][k]
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            if f:
                for j in range(k, n): A[i][j] -= f * A[k][j]
    return d
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(r) for r in zip(*A)]
def inv(A):
    n = len(A); M = [list(A[i]) + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(n):
        piv = next(i for i in range(k, n) if M[i][k] != 0)
        M[k], M[piv] = M[piv], M[k]
        f = M[k][k]; M[k] = [x / f for x in M[k]]
        for i in range(n):
            if i != k and M[i][k]:
                g = M[i][k]; M[i] = [a - g * b for a, b in zip(M[i], M[k])]
    return [r[n:] for r in M]
def smith_p(A, p):
    """p-adic Smith form of a rational M x D matrix by row and column operations over Z_(p).
    Returns (list of valuations of the elementary divisors, column transform C in GL_D(Z_(p)))
    with  U^-1 A C = diag(d) (U not returned)."""
    A = [[F(x) for x in r] for r in A]; M, D = len(A), len(A[0])
    C = [[F(int(i == j)) for j in range(D)] for i in range(D)]
    vals = []
    for k in range(min(M, D)):
        best = None
        for i in range(k, M):
            for j in range(k, D):
                if A[i][j] != 0 and (best is None or vp(A[i][j], p) < best[0]): best = (vp(A[i][j], p), i, j)
        if best is None: break
        _, i, j = best
        A[k], A[i] = A[i], A[k]
        for r in A: r[k], r[j] = r[j], r[k]
        for r in C: r[k], r[j] = r[j], r[k]
        for jj in range(k + 1, D):
            f = A[k][jj] / A[k][k]                       # p-integral
            if f:
                for r in A: r[jj] -= f * r[k]
                for r in C: r[jj] -= f * r[k]
        for ii in range(k + 1, M):
            f = A[ii][k] / A[k][k]
            if f: A[ii] = [a - f * b for a, b in zip(A[ii], A[k])]
        vals.append(vp(A[k][k], p))
    return vals, C

def basis_p(Ath, p, D):
    vals, C = smith_p(Ath, p)
    return [[C[i][j] * F(p) ** (-vals[j]) for j in range(D)] for i in range(D)]

def trial(D, M, nprime, seed):
    random.seed(seed)
    def rmat(r, c, lo=-4, hi=4, den=1):
        while True:
            X = [[F(random.randint(lo, hi), random.choice(den) if isinstance(den, list) else den) for _ in range(c)] for _ in range(r)]
            if r != c or det(X) != 0:
                if r == c or det(mul(tr(X), X)) != 0: return X
    A1 = rmat(M, D, den=[1, 2, 3])                      # Theta_1
    Ap = {p: rmat(M, D, -9, 9) for p in PR}              # Theta_{theta_p}, integral
    w = rmat(D, D, -6, 6, den=[1, 2, 3, 5, 7, 4, 9])     # columns = the basis w_1..w_D
    H1 = mul(tr(A1), A1); Z1 = det(H1)
    Gram1 = det(mul(tr(w), mul(H1, w)))                  # exp(c) exactly
    lhs = Gram1; rhs = F(1)
    allp = set(PR)
    for x in (Z1, det(w)):
        for n in (abs(x.numerator), x.denominator):
            q = 2
            while n > 1 and q * q <= n:
                if n % q == 0:
                    allp.add(q)
                    while n % q == 0: n //= q
                q += 1
            if n > 1: allp.add(n)
    Zth = {}
    for p in sorted(allp):
        Ath = Ap[p] if p in PR else [[F(int(i == j)) for j in range(D)] for i in range(D)]
        Zth[p] = det(mul(tr(Ath), Ath))
        B = basis_p(Ath, p, D)                           # Z_p-basis of F_p
        disc = det(mul(tr(mul(Ath, B)), mul(Ath, B)))
        assert vp(disc, p) >= 0
        s, _ = smith_p(mul(inv(B), w), p)
        e_p = sum(max(0, -v) for v in s)                 # len(Y_p / F_p cap Y_p) = least loss
        len_p = sum(max(0, v) for v in s)                # len(F_p / F_p cap Y_p)
        lhs *= F(p) ** (2 * e_p) * F(p) ** (-(vp(Z1, p) - vp(Zth[p], p)))
        rhs *= F(p) ** (2 * len_p + vp(disc, p))
    return lhs, rhs, Z1, Zth, allp, A1, Ap, w

ok_all = True
print("(T1),(T2): defect formula and degree, n' = 0")
for (D, M, seed) in [(3, 3, 1), (3, 5, 2), (4, 4, 3), (4, 6, 4), (5, 7, 5), (5, 5, 6), (6, 8, 7), (4, 7, 8)]:
    lhs, rhs, Z1, Zth, allp, A1, Ap, w = trial(D, M, len(PR), seed)
    I = [[F(int(i == j)) for j in range(D)] for i in range(D)]
    deg2 = -log(Z1); hfin = 0.0; dsum = 0.0
    for p in sorted(allp):
        Ath = Ap[p] if p in PR else I
        B = basis_p(Ath, p, D)
        deg2 += -2 * vp(det(B), p) * log(p)              # covolume of F is prod_p p^{v_p(det B_p)} (det B_p has v_p <= 0)
        hfin += -(vp(Z1, p) - vp(Zth[p], p)) * log(p)
        dsum += vp(det(mul(tr(mul(Ath, B)), mul(Ath, B))), p) * log(p)
    ok = (lhs == rhs) and rhs >= 1 and abs(deg2 - (hfin - dsum)) < 1e-9
    ok_all &= ok
    print("  D=%d M=%d: exp(c+2delta+b_vol) = %-28s = prod p^(2len+disc): %s ; 2deg(F)=%.6f, h_fin(Z1/Ztheta)=%.6f, sum disc log p=%.6f  %s"
          % (D, M, str(lhs) if len(str(lhs)) < 28 else "%.6e" % float(lhs), lhs == rhs, deg2, hfin, dsum, "ok" if ok else "FAIL"))

print("(T3): covolume_add_index_nonneg with completion, n' > 0")
for (D, M, n, seed) in [(4, 4, 3, 11), (5, 7, 3, 12), (6, 8, 4, 13), (6, 6, 5, 14), (5, 5, 2, 15)]:
    lhs, rhs, Z1, Zth, allp, A1, Ap, w = trial(D, M, len(PR), seed)
    I = [[F(int(i == j)) for j in range(D)] for i in range(D)]
    H1 = mul(tr(A1), A1)
    y = [r[:n] for r in w]; z = [r[n:] for r in w]; n2 = D - n
    c_y = log(det(mul(tr(y), mul(H1, y))))
    Gz = mul(tr(z), mul(H1, z)); b_short = log(max(Gz[i][i] for i in range(n2)))
    delta = 0.0; b_denom = 0.0; b_vol = 0.0
    for p in sorted(allp):
        Ath = Ap[p] if p in PR else I
        B = basis_p(Ath, p, D); Bi = inv(B)
        s, _ = smith_p(mul(Bi, y), p)
        delta += sum(max(0, -v) for v in s) * log(p)
        Xz = mul(Bi, z)
        g = max(0, -min(vp(e, p) for r in Xz for e in r))        # gamma_p = p^g clears the denominators of all z_i
        b_denom += 2 * g * log(p)                                 # height of |gamma|^-2
        b_vol += -(vp(Z1, p) - vp(Zth[p], p)) * log(p)
    total = c_y + 2 * delta + n2 * (b_short + b_denom) + b_vol
    ok = total >= -1e-9; ok_all &= ok
    print("  D=%d M=%d n=%d n'=%d: c=%.4f 2delta=%.4f n'(b_short+b_denom)=%.4f b_vol=%.4f  sum=%.4f >= 0  %s"
          % (D, M, n, n2, c_y, 2 * delta, n2 * (b_short + b_denom), b_vol, total, "ok" if ok else "FAIL"))
print("\nall checks passed" if ok_all else "\nFAILURES")
