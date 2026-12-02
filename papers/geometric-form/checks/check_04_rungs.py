"""note 04, test T1: the main amount of Theorem C and the gain of Theorem A, rung by rung.

Lean definitions (grh-lean 72fead10), with w = Data.weight, pl(nu) = Data.placeOfInt nu:
  localPrimeSum p y s  = v(pi_p) * sum_{e in I_p} (y/p^e - w(pl(-p^e) s))_+        (UpperBound/Size/ShortColumns)
  localPrimeSumTotal p = F(p) = sum_s localPrimeSum p (w s) s
  gain p               = m ( sum_{tau in Phi_a} localPrimeSum p a tau + k F(p) )
  primeSum y s         = sum_{nu<=a} Lambda(nu)(1-chi_K(nu)) (y/nu - w(pl(-nu) s))_+  (Reduction/Data/AdmissibleData)
  directionAmount      = sum_s ( jetSize(w s) - primeSum (w s) s ),  mainAmount = m k directionAmount
Theorem C uses, at a prime l, the exponent 2 F(l) per main pair (OneLift/HeckeValues/TwistedValueHeights,
heightLe_inv_ratio, step 4), k/2 main pairs squared per lift, m lifts: 2 m k F(l) per dimension.
Theorem A divides squared norms by l^(2 gain(l)).

Rung (p, e), exact rationals (coefficients of log p):
  A(p,e)   = 2 m v(pi_p) [e in I_p] ( sum_{Phi_a} (a/p^e - w(-p^e tau))_+ + k sum_s (w_s/p^e - w(-p^e s))_+ )
  C(p,e)   = 2 m k v(pi_p) [e in I_p] sum_s (w_s/p^e - w(-p^e s))_+
  Out(p,e) = m (1 - chi_K(p^e)) sum_{Phi_a} (a/p^e - w(-p^e tau))_+      (the nu = p^e term of m sum_{Phi_a} primeSum(a, tau))
  Fin(p,e) = m k (1 - chi_K(p^e)) sum_s (w_s/p^e - w(-p^e s))_+          (the nu = p^e term of the finite part of mainAmount)
Claims:  C(p,e) = Fin(p,e)  and  A(p,e) - C(p,e) = Out(p,e)  for every prime p and every e >= 1.
"""
from fractions import Fraction as F
from math import gcd

def legendre(n, d):
    n %= d
    if n == 0: return 0
    return 1 if pow(n, (d - 1) // 2, d) == 1 else -1

def run(d, q0, T, x, x1, b, m, k, step):
    q1 = q0 * T; a = x * b
    units = [u for u in range(q1) if gcd(u, q1) == 1]
    aPl = [u for u in units if u % q0 == 1]
    bPl = [u for u in units if u % q0 == q0 - 1][::step]
    w = {u: (F(b) if u in bPl else F(a, x1)) for u in units}
    place = lambda nu: nu % q1 if gcd(nu % q1, q1) == 1 else 1
    pos = lambda z: z if z > 0 else F(0)
    primes = [p for p in range(2, a + 1) if all(p % r for r in range(2, int(p**0.5) + 1))]
    bad = 0; nonzeroC = 0; rungs = 0; totA = totC = totOut = F(0)
    for p in primes:
        e = 1
        while p**e <= a:
            chi = legendre(p**e, d)
            if p == d: v, inI = F(1, 2), True
            elif legendre(p, d) == -1: v, inI = F(1), (e % 2 == 1)
            else: v, inI = F(1), False
            sa = sum(pos(F(a, p**e) - w[(place(-p**e) * t) % q1]) for t in aPl)
            sw = sum(pos(w[t] / p**e - w[(place(-p**e) * t) % q1]) for t in units)
            Arung = 2 * m * v * (sa + k * sw) if inI else F(0)
            Crung = 2 * m * k * v * sw if inI else F(0)
            Out = m * (1 - chi) * sa
            Fin = m * k * (1 - chi) * sw
            rungs += 1
            if Crung != Fin or Arung - Crung != Out: bad += 1
            if Crung != 0: nonzeroC += 1
            totA += Arung; totC += Crung; totOut += Out
            e += 1
    print("d=%d q1=%d f=%d #Phi_a=%d #Phi_b=%d a=%d b=%d a/x1=%s m=%d k=%d: rungs (p,e) with p^e<=a: %d; failures: %d; "
          "rungs with C(p,e) != 0: %d; sum A = %s, sum C = %s, sum Out = %s"
          % (d, q1, len(units), len(aPl), len(bPl), a, b, F(a, x1), m, k, rungs, bad, nonzeroC, float(totA), float(totC), float(totOut)))

run(7, 8, 3, 5, 40, 30, 4, 6, 1)
run(23, 8, 15, 4, 60, 25, 2, 9, 2)
run(31, 16, 3, 6, 50, 20, 8, 5, 1)
run(7, 8, 35, 6, 36, 48, 4, 10, 3)
