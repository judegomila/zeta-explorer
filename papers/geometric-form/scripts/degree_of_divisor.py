"""degree_of_divisor.py -- checks for 01-slopes.md, Section 6 (the prime sum as an arithmetic degree).

Definitions transcribed from grh-lean @72fead10 (read as text; nothing of grh-lean is built or run):
  lambdaKResidueClass d 1 n = Lambda(n) (1 - chi_K(n))               New/Reduction/Zeros/PrimeError.lean
  primeSum y sigma = sum_{1<=nu<=a} lambda(nu) (y/nu - weight((-nu) sigma))_+     New/Reduction/Data/AdmissibleData.lean
  jetSize j = log j! + j log(M/Omega);  directionAmount = sum_sigma (jetSize(weight sigma) - primeSum(weight sigma, sigma))
  mainAmount = m k directionAmount; mainPrimeSum; totalRemainder      New/Reduction/PrimeSums.lean
  piPrimeValuation d p = 1/2 if p = d else 1; positivePartnerExponents  Lib/CM/FormalGroup/PrimeNotation.lean
  localPrimeSum p y sigma = eps_p sum_{e in I_p, e>0} (y/p^e - weight((-p^e) sigma))_+
  gain p = m (sum_{tau in Phi_a} localPrimeSum p a tau + k sum_sigma localPrimeSum p (weight sigma) sigma)
                                                                      New/UpperBound/Size/ShortColumns.lean
Toy systems of places (the group (Z/q1)^x, two-valued weight) as in geometric-v2/notes/scripts/sub_ladder_checks.py;
they are not admissible data of grh-lean; every identity checked is algebraic in the data.

The arithmetic divisor on Spec Z:  Dv = sum_p gain(p) [p]  (p < x1, chi_K(p) != 1; rational coefficients),
  deg Dv = sum_p gain(p) log p.
Checked EXACTLY (each side is a Q-linear combination of the numbers log p; coefficients compared as Fractions):
  (D1) primeSum(y, sigma) = sum_p 2 localPrimeSum(p, y, sigma) log p       [Lean: primeSum_eq_sum_localPrimeSum]
  (D2) 2 deg Dv = m sum_{Phi_a} primeSum(a, tau) + m k sum_sigma primeSum(weight sigma, sigma)   [two_mul_sum_gain_mul_log]
  (D3) constant partner weight kappa:  sum_n Lambda(n)(1 - chi(n)) (y/n - kappa)_+ = 2 sum_p s_p log p,
       s_p = eps_p sum_{e in I_p} (y/p^e - kappa)_+ : the ladder sum of one rail is twice the degree of the
       divisor sum_p s_p [p] of one jet of order y.
Checked numerically (mpmath, 40 digits):
  (D4) (H): mainAmount - m rem = Arch - 2 deg Dv, Arch = m #Phi_a mainPrimeSum + m k sum jetSize(weight)
       [mainAmount_sub_add_two_mul_sum_gain]; so the height of the normalised map is (Arch - 2 deg Dv)/2.
Run:  memcap.sh 8 python -I degree_of_divisor.py
"""
from fractions import Fraction as F
from math import gcd
import mpmath as mp
mp.mp.dps = 40
OUT = []
def report(tag, label, value, ok):
    OUT.append(ok); print("%-4s %-86s %s  %s" % (tag, label, value, "ok" if ok else "FAIL"))
def is_prime(n): return n >= 2 and all(n % r for r in range(2, int(n ** 0.5) + 1))
def legendre(n, d):
    n %= d
    if n == 0: return 0
    return 1 if pow(n, (d - 1) // 2, d) == 1 else -1
def pos(z): return z if z > 0 else F(0)
def eps(d, p): return F(1, 2) if p == d else F(1)
def in_I(d, p, e): return e > 0 and (p == d or (legendre(p, d) == -1 and e % 2 == 1))
def Q(z): z = F(z); return mp.mpf(z.numerator) / z.denominator
def add(A, B, c=1):
    for p, v in B.items(): A[p] = A.get(p, F(0)) + c * v
    return A
def same(A, B): return all(A.get(p, 0) == B.get(p, 0) for p in set(A) | set(B))
def val(A): return mp.fsum(Q(v) * mp.log(p) for p, v in A.items())

def lam_terms(d, X):
    """n -> (coefficient 1 - chi(n), p) for prime powers n = p^e <= X with nonzero coefficient"""
    out = {}
    for p in range(2, X + 1):
        if is_prime(p):
            q, e = p, 1
            while q <= X:
                c = 1 - legendre(p, d) ** e
                if c: out[q] = (c, p)
                q *= p; e += 1
    return out

def Lratio(d):
    S0 = mp.fsum(legendre(a, d) * (-mp.digamma(mp.mpf(a) / d)) for a in range(1, d))
    S1 = mp.fsum(legendre(a, d) * mp.stieltjes(1, mp.mpf(a) / d) for a in range(1, d))
    L1 = S0 / d
    return (-mp.log(d) * L1 - S1 / d) / L1

def run(d, q0, T, x, x1, b, m, k, step):
    q1 = q0 * T; a = x * b
    units = [u for u in range(q1) if gcd(u, q1) == 1]
    aPl = [u for u in units if u % q0 == 1]
    bPl = [u for u in units if u % q0 == q0 - 1][::step]
    w = {u: (F(a, x) if u in bPl else F(a, x1)) for u in units}
    place = lambda nu: nu % q1 if gcd(nu % q1, q1) == 1 else 1
    lam = lam_terms(d, a)
    def primeSum(y, tau):                                   # as a dict p -> coefficient of log p
        A = {}
        for n, (c, p) in lam.items():
            t = c * pos(F(y) / n - w[(place(-n) * tau) % q1])
            if t: A[p] = A.get(p, F(0)) + t
        return A
    def localPS(p, y, tau):
        s, e = F(0), 1
        while p ** e <= 8 * a:
            if in_I(d, p, e): s += pos(F(y) / p ** e - w[(place(-p ** e) * tau) % q1])
            e += 1
        return eps(d, p) * s
    primes = [p for p in range(2, x1) if is_prime(p) and legendre(p, d) != 1]
    allpr = [p for p in range(2, 8 * a) if is_prime(p)]
    # (D1)
    ok1 = True
    for (y, tau) in [(a, aPl[0]), (a, aPl[-1]), (w[bPl[0]], bPl[0]), (w[units[1]], units[1]), (F(a, 3), units[2])]:
        ok1 &= same(primeSum(y, tau), {p: 2 * localPS(p, y, tau) for p in allpr if localPS(p, y, tau)})
    # (D2)
    gain = {p: m * (sum(localPS(p, a, t) for t in aPl) + k * sum(localPS(p, w[t], t) for t in units)) for p in primes}
    Dv = {p: g for p, g in gain.items() if g}
    R = {}
    for t in aPl: add(R, primeSum(a, t), m)
    for t in units: add(R, primeSum(w[t], t), m * k)
    ok2 = same({p: 2 * g for p, g in Dv.items()}, R)
    # (D4)
    cs = mp.euler - Lratio(d); c1 = -1 - cs
    M, rd = mp.mpf(1009 * 1013), mp.mpf('57.3'); f = len(units)
    Omega = mp.e ** cs * 2 * mp.pi / rd
    jet = lambda j: mp.log(mp.gamma(Q(j) + 1)) + Q(j) * mp.log(M / Omega)
    SA = mp.fsum(val(primeSum(a, t)) for t in aPl); SW = mp.fsum(val(primeSum(w[t], t)) for t in units)
    SJ = mp.fsum(jet(w[t]) for t in units)
    smain = a * (mp.log(a) - mp.fsum(mp.log(Q(w[t])) for t in units) / f + c1)
    rem = SA - len(aPl) * smain; hmain = m * k * (SJ - SW)
    Arch = m * len(aPl) * smain + m * k * SJ; degD = val(Dv)
    e4 = abs((hmain - m * rem) - (Arch - 2 * degD))
    return dict(f=f, na=len(aPl), nb=len(bPl), ok1=ok1, ok2=ok2, e4=e4, Arch=Arch, degD=degD, hmain=hmain, rem=rem, m=m, Dv=Dv, a=a)

for args in [(7, 8, 3, 5, 40, 30, 4, 6, 1), (23, 8, 15, 4, 60, 25, 2, 9, 2), (31, 16, 3, 6, 50, 20, 8, 5, 1)]:
    r = run(*args)
    tag = "d=%d q1=%d f=%d #Phi_a=%d #Phi_b=%d" % (args[0], args[1] * args[2], r['f'], r['na'], r['nb'])
    report("D1", tag + ": primeSum = sum_p 2 s_p log p, coefficientwise (5 pairs)", "exact", r['ok1'])
    report("D2", tag + ": 2 deg Dv = m sum s_fin(a,tau) + m k sum s_fin(kappa,tau), coefficientwise", "exact", r['ok2'])
    report("D4", tag + ": h_main - m rem = Arch - 2 deg Dv", mp.nstr(r['e4'], 2), r['e4'] < mp.mpf(10) ** (-28) * abs(r['Arch']))
    print("       Arch = %s  2 deg Dv = %s  h_main = %s  m rem = %s  (Arch - 2 deg Dv)/2 = %s" %
          (mp.nstr(r['Arch'], 10), mp.nstr(2 * r['degD'], 10), mp.nstr(r['hmain'], 10), mp.nstr(r['m'] * r['rem'], 10), mp.nstr((r['Arch'] - 2 * r['degD']) / 2, 10)))
    top = sorted(r['Dv'].items())[:6]
    print("       Dv = " + " + ".join("%s[%d]" % (g, p) for p, g in top) + " + ...  (%d primes)" % len(r['Dv']))

# (D3) one rail
for (d, y, kap) in [(7, 3000, 30), (23, 20000, 7), (31, 517, 517), (7, 100000, 1)]:
    lam = lam_terms(d, y)
    L = {}
    for n, (c, p) in lam.items():
        t = c * pos(F(y, n) - kap)
        if t: L[p] = L.get(p, F(0)) + t
    S = {}
    for p in range(2, y + 1):
        if is_prime(p):
            s, e = F(0), 1
            while p ** e <= y:
                if in_I(d, p, e): s += pos(F(y, p ** e) - kap)
                e += 1
            if s: S[p] = 2 * eps(d, p) * s
    report("D3", "d=%d y=%d kappa=%d: ladder sum = 2 deg(sum_p s_p [p]); %d primes; value %s" % (d, y, kap, len(S), mp.nstr(val(L), 12)), "exact", same(L, S))
print("\n%d checks, %d failed" % (len(OUT), OUT.count(False)))
