"""note 04, test T2: the one-place rung law (Katz rate) in a model CM field.

Model: K = Q(sqrt(-7)), curve E: y^2 = x^3 - 35 x - 98 (CM by the maximal order of K,
j = -3375, discriminant -2^12 7^3; good reduction at 3, 5, 11, 13, 23).
z = additive variable (x = wp(z), y = wp'(z)/2), t = -x/y = formal parameter at the origin.
An integral series is g in Z_(p)[[t]].  Least valuation of the n-th jet:

    val_p(n) = min over g integral of v_p( g^(n)(0) ) = min_{1<=m<=n} v_p( n! [z^n] t(z)^m ).

Lean (New/Derivatives/Sharpness/OneCurve, CMLattice.katz_divisibility_limit, and
Divisibility/Count): val_p(n) is gamma_p n up to O(log n), gamma_p = 1/(p-1) - rho_p,
rho_p = v(pi_p)/(q_p - 1).  Rung form:  gamma_p n = v(pi_p) sum_{e in I_p} n / p^e,
I_p = odd e (p inert), all e >= 1 (p ramified), empty (p split).
"""
from fractions import Fraction as F
import sys
N = int(sys.argv[1]) if len(sys.argv) > 1 else 110
A, B = -35, -98

# wp(z) = z^-2 + sum_{k>=2} c_k z^(2k-2)
c = {2: F(-A, 5), 3: F(-B, 7)}
K = N // 2 + 3
for k in range(4, K + 1):
    c[k] = F(3, (2 * k + 1) * (k - 3)) * sum(c[j] * c[k - j] for j in range(2, k - 1))
# z^2 wp(z) and z^3 wp'(z) as series in z (index = power of z), up to z^(N+2)
L = N + 3
P = [F(0)] * L; P[0] = F(1)
Pp = [F(0)] * L; Pp[0] = F(-2)
for k in range(2, K + 1):
    if 2 * k < L:
        P[2 * k] = c[k]
        Pp[2 * k] = (2 * k - 2) * c[k]
def mul(a, b, n):
    r = [F(0)] * n
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(0, n - i):
            if b[j] != 0: r[i + j] += ai * b[j]
    return r
def inv(a, n):
    r = [F(0)] * n; r[0] = 1 / a[0]
    for i in range(1, n):
        r[i] = -r[0] * sum(a[j] * r[i - j] for j in range(1, i + 1))
    return r
# t = -x/y = -2 wp/wp' = -2 z (z^2 wp)/(z^3 wp')
u = mul(P, inv(Pp, L), L)             # (z^2 wp)/(z^3 wp')
t = [F(0)] + [-2 * ui for ui in u[:N]]  # t(z) = z + ..., length N+1
assert t[1] == 1

def vp(q, p):
    if q == 0: return None
    a, b, v = q.numerator, q.denominator, 0
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v
def vfact(n, p):
    s = 0
    while n: n //= p; s += n
    return s
primes = {3: 'inert', 5: 'inert', 13: 'inert', 11: 'split', 23: 'split'}
val = {p: [None] * (N + 1) for p in primes}
pw = [F(0)] * (N + 1); pw[0] = F(1)
for m in range(1, N + 1):
    pw = mul(pw, t, N + 1)
    for p in primes:
        for n in range(m, N + 1):
            v = vp(pw[n], p)
            if v is None: continue
            v += vfact(n, p)
            if val[p][n] is None or v < val[p][n]: val[p][n] = v
print("N =", N)
for p, kind in primes.items():
    if kind == 'inert':
        rung = lambda n: sum(n // p**e for e in range(1, 12, 2))
        gam = F(p, p * p - 1)
    else:
        rung = lambda n: 0
        gam = F(0)
    dev_rung = [val[p][n] - rung(n) for n in range(1, N + 1)]
    dev_gam = [float(val[p][n] - gam * n) for n in range(1, N + 1)]
    eq = sum(1 for x in dev_rung if x == 0)
    print("p=%2d %-6s gamma_p=%-6s  val_p(n) - sum_{e in I_p} floor(n/p^e): min %d max %d, equal in %d of %d degrees;"
          "  val_p(n) - gamma_p n in [%.3f, %.3f]" % (p, kind, gam, min(dev_rung), max(dev_rung), eq, N, min(dev_gam), max(dev_gam)))
    print("      val_p(n), n=1..30:", val[p][1:31])
    closed = all(val[p][n] == -((-gam * n).__floor__()) - 1 for n in range(1, N + 1)) if kind == 'inert' else all(v == 0 for v in val[p][1:])
    print("      closed form val_p(n) = ceil(gamma_p n) - 1 (inert) / 0 (split) for all n <= N:", closed)
    if kind == 'inert':
        print("      rung sum , n=1..30:", [rung(n) for n in range(1, 31)])
