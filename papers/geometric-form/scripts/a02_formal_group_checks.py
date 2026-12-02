"""Line 2 checks (Theorem A, local statements on one CM curve).

Curve 49a1: y^2 + x y = x^3 - x^2 - 2 x - 1, CM by the integers of Q(sqrt(-7)), good reduction
away from 7, rational 2-torsion point T = (2, -1).  z = linear coordinate of the differential
dx/(2y + x); P(z) = wp(z + T) satisfies P'' = 6 P^2 - g2/2, P(0) = 7/4, P'(0) = 0,
g2 = 35/4, g3 = 49/8.  All arithmetic is exact (fractions).

Check K (Katz limit, one curve).  Y(z) = (1/2)(P'(z) - (P(z) - 7/4)) is the function y - y(T)
translated by T, a parameter at 0 of the integral model at every odd prime p != 7.
  c_n = max_j |n! [z^n] Y^j|_p   (the sup of |n! [z^n] G| over G in O_p[[Y]]).
  claim: gamma_p n - s_p(n)/(p-1) <= v_p(c_n) <= gamma_p n,
  gamma_p = 1/(p-1) - rho_p, rho_p = 1/(p^2-1) (inert), 1/(p-1) (split).

Check G (Gaussian normal form, inert p).  g with g'' = P - 7/4 + const, c_n = [z^n] g
  = P_{n-2} / (n (n-1)) for n >= 3.  Lean: CMLattice.exists_exponent_tsum.  Prediction for inert p,
  n = p+1 mod (p^2-1):  v_p(c_n) + (n - p - 1)/(p^2-1) + 1 >= 0, with equality exactly when
  n = p^(odd) + p^(even) (the monomials (z^{p^e} z)^{p^j}, e odd).
"""
from fractions import Fraction as Fr
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 130

def vp(q, p):
    if q == 0:
        return None
    a, b = q.numerator, q.denominator
    v = 0
    while a % p == 0:
        a //= p; v += 1
    while b % p == 0:
        b //= p; v -= 1
    return v

def digsum(n, p):
    s = 0
    while n:
        s += n % p; n //= p
    return s

g2 = Fr(35, 4)
P = [Fr(0)] * (N + 3)
P[0] = Fr(7, 4); P[1] = Fr(0)
for n in range(0, N + 1):
    conv = sum(P[i] * P[n - i] for i in range(n + 1))
    P[n + 2] = (6 * conv - (g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1))
# sanity: P''(0) = 14, 4e^3 - g2 e - g3 = 0
assert 2 * P[2] == 14
assert 4 * P[0] ** 3 - g2 * P[0] - Fr(49, 8) == 0

# Y = (1/2)(P' - (P - 7/4))
Y = [Fr(0)] * (N + 1)
for n in range(N + 1):
    Y[n] = ((n + 1) * P[n + 1] - (P[n] if n > 0 else 0)) / 2
assert Y[0] == 0 and Y[1] == 7

def mul(a, b):
    c = [Fr(0)] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(0, N + 1 - i):
            if b[j] != 0:
                c[i + j] += ai * b[j]
    return c

fact = [1]
for n in range(1, N + 1): fact.append(fact[-1] * n)

primes = [(3, 'inert'), (5, 'inert'), (13, 'inert'), (11, 'split'), (23, 'split')]
NK = min(N, 90)
# powers of Y up to NK
best = {p: [None] * (NK + 1) for p, _ in primes}
pw = [Fr(1)] + [Fr(0)] * N
for j in range(1, NK + 1):
    pw = mul(pw, Y)
    for n in range(j, NK + 1):
        q = pw[n] * fact[n]
        for p, _ in primes:
            v = vp(q, p)
            if v is not None and (best[p][n] is None or v < best[p][n]):
                best[p][n] = v
print("CHECK K  (v = v_p(c_n);  lower = gamma n - s_p(n)/(p-1);  upper = gamma n)")
okK = True
for p, kind in primes:
    rho = Fr(1, p * p - 1) if kind == 'inert' else Fr(1, p - 1)
    gam = Fr(1, p - 1) - rho
    viol = 0; maxgap = Fr(0); tight = 0
    for n in range(1, NK + 1):
        v = best[p][n]
        lo = gam * n - Fr(digsum(n, p), p - 1); up = gam * n
        if not (lo <= v <= up): viol += 1
        maxgap = max(maxgap, up - v)
        if v == up or up - v < 1: tight += 1
    okK &= (viol == 0)
    print(f"  p={p:2d} {kind:5s} gamma={gam}  n<= {NK}: violations={viol}  max(gamma n - v)={float(maxgap):.3f}"
          f"  v(c_{NK})/{NK}={best[p][NK]/NK:.4f} vs gamma={float(gam):.4f}")
print("  K passed" if okK else "  K FAILED")

print("CHECK G  (inert p; n = p+1 mod p^2-1; e_n = v_p(c_n) + (n-p-1)/(p^2-1) + 1)")
okG = True
for p in (3, 5, 13):
    special = set()
    e = 1
    while p ** e <= N:
        j = 0
        while p ** j * (p ** e + 1) <= N:
            special.add(p ** j * (p ** e + 1)); j += 1
        e += 2
    rows = []
    n = p + 1
    while n <= N:
        c = P[n - 2] / (n * (n - 1))
        v = vp(c, p)
        en = None if v is None else v + (n - p - 1) // (p * p - 1) + 1
        pred = 'zero' if n in special else 'pos'
        good = (en == 0) if n in special else (en is None or en > 0)
        okG &= good
        rows.append(f"n={n}:e={en}({'S' if n in special else '-'})")
        n += p * p - 1
    print(f"  p={p}: " + " ".join(rows))
print("  G passed" if okG else "  G FAILED")
# unit coefficient [z^{p-1}] of P (Lean: norm_coeff_taylorVia_translatedX_eq_one)
print("unit coefficient [z^(p-1)] P:", {p: vp(P[p - 1], p) for p in (3, 5, 13)})
