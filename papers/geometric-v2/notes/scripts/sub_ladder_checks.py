"""sub_ladder_checks.py -- numerical checks for geometric-v2/notes/SUB_LADDER_SCOPE.md.

Definitions transcribed from grh-lean (read only; nothing of grh-lean is built or run):
  piPrimeValuation, primeNorm, varpiValuation, gammaPrime, partnerExponents
                                   Lib/CM/FormalGroup/PrimeNotation.lean
  deductionTerm                    New/Derivatives/Divisibility/NullFrames.lean
  predictedDivisibility, deductionAt, heightOneColumns, lowColumnCount, lowBoxCount, boxes
                                   New/Derivatives/Divisibility/Count.lean
  primeSum, jetSize, directionAmount   New/Reduction/Data/AdmissibleData.lean
  mainAmount, mainPrimeSum, totalRemainder   New/Reduction/PrimeSums.lean
  localPrimeSum, gain              New/UpperBound/Size/ShortColumns.lean
  bigOmega = exp(chowlaSelbergConst d) * 2 pi / rootDiscr E     New/Reduction/Data/FieldsAndPlaces.lean
  chowlaSelbergConst d = gamma - Re L'/L(1, chi_K)              Lib/General/NumberTheory/ImaginaryQuadraticField.lean
  re_logDerivMean_one : c_1 = -1 - chowlaSelbergConst d         New/Reduction/Zeros/PrimeError.lean
  primeRemainder R_1(x) = sum_{n<=x} lambda(n)(1/n - 1/x) - log x - c_1
Toy data are not admissible data of grh-lean; every identity checked is algebraic in the data.
Run:  memcap.sh 8 python sub_ladder_checks.py
"""
import random
from fractions import Fraction as F
from math import gcd
import mpmath as mp
mp.mp.dps = 40
random.seed(20261129)
OUT = []
def report(tag, label, value, ok):
    OUT.append(ok)
    print("%-4s %-74s %s  %s" % (tag, label, value, "ok" if ok else "FAIL"))

def is_prime(n):
    return n >= 2 and all(n % r for r in range(2, int(n ** 0.5) + 1))
def legendre(n, d):
    n %= d
    if n == 0: return 0
    return 1 if pow(n, (d - 1) // 2, d) == 1 else -1
def Q(z):
    z = F(z); return mp.mpf(z.numerator) / z.denominator
def pos(z): return z if z > 0 else z * 0

# ---- notation of PrimeNotation.lean -------------------------------------------------------
def eps(d, p): return F(1, 2) if p == d else F(1)                  # piPrimeValuation
def qnorm(d, p): return p * p if legendre(p, d) == -1 else p        # primeNorm
def rho(d, p): return eps(d, p) / (qnorm(d, p) - 1)                 # varpiValuation
def gam(d, p): return F(1, p - 1) - rho(d, p)                       # gammaPrime
def in_I0(d, p, e): return p == d or (legendre(p, d) == -1 and e % 2 == 1)   # partnerExponents
def in_I(d, p, e): return e > 0 and in_I0(d, p, e)                  # positivePartnerExponents

# ---- A. the three rates ---------------------------------------------------------------------
# A1  gamma_p = eps_p * sum_{e in I_p} p^-e          (closed form of the geometric series)
# A2  rho_p   = sum_{e>=1} (1+chi(p^e))/2 * p^-e     (norms of the prime powers of K above p)
# A3  per rung: [Lambda(p^e) - Lambda_K(p^e)/2]/log p = (1-chi(p^e))/2 = eps_p [e in I_p]
okA1 = okA2 = okA3 = True
for d in (7, 23, 31, 47):
    for p in [p for p in range(2, 60) if is_prime(p)]:
        chi = legendre(p, d)
        if p == d:      sI = F(1, p - 1)
        elif chi == -1: sI = F(p, p * p - 1)
        else:           sI = F(0)
        okA1 &= (gam(d, p) == eps(d, p) * sI)
        if chi == 1:    sK = F(1, p - 1)
        elif chi == -1: sK = F(1, p * p - 1)
        else:           sK = F(1, 2) / (p - 1)
        okA2 &= (rho(d, p) == sK)
        for e in range(1, 9):
            ce = chi ** e
            lamQ = F(1)                  # Lambda(p^e)/log p
            lamK = F(1 + ce)             # sum over prime powers of K of norm p^e of log N / log p
            okA3 &= (lamQ - lamK / 2 == F(1 - ce, 2) == (eps(d, p) if in_I(d, p, e) else 0))
report("A1", "gamma_p = eps_p sum_{e in I_p} p^-e  (4 d, primes < 60, exact)", "", okA1)
report("A2", "rho_p = sum_e (1+chi(p^e))/2 p^-e    (same range, exact)", "", okA2)
report("A3", "Lambda - Lambda_K/2 = eps_p [e in I_p] log p  (e <= 8, exact)", "", okA3)

# ---- B. deduction identity (reader's edition eq. (p2-pd); Lean mul_tsum_deductionAt) ----------
def check_B(d, p, q1, N, E=40):
    units = [u for u in range(q1) if gcd(u, q1) == 1]
    def pr(e, t):
        nu = (-p ** e) % q1
        return (nu * t) % q1 if gcd(nu, q1) == 1 else t
    c = {t: [random.choice([0, 0, 1, 2, 5, 40, 300]) for _ in range(N)] for t in units}
    for t in units: c[t][1] = random.choice([0, 0, 3, 77, 2000, 50000])
    a  = {t: F(c[t][1]) for t in units}                                        # heightOneColumns
    a1 = {t: F(sum(c[t][h] for h in range(N) if h != 1)) for t in units}       # lowColumnCount
    l  = {t: F(sum(h * c[t][h] for h in range(N) if h != 1)) for t in units}   # lowBoxCount
    B  = sum(h * c[t][h] for t in units for h in range(N))                     # boxes
    def ded(s, s2, e):                                                         # deductionTerm, ev = empty
        return min(a[s] / p ** e, a1[s2] + a[s2]) + a1[s] / p ** e + min(l[s] / p ** e, l[s2])
    lhs = eps(d, p) * sum(ded(t, pr(e, t), e) for e in range(0, E + 1) if in_I0(d, p, e) for t in units)
    pd = eps(d, p) * sum(pos(a[t] / p ** e - a[pr(e, t)] - a1[pr(e, t)]) + pos(l[t] / p ** e - l[pr(e, t)])
                         - a1[t] / p ** e for e in range(1, E + 1) if in_I(d, p, e) for t in units)
    if p == d:
        pd -= F(1, 2) * sum(min(a[t], a[pr(0, t)] + a1[pr(0, t)]) + a1[t] + min(l[t], l[pr(0, t)]) for t in units)
    gamE = eps(d, p) * sum(F(1, p ** e) for e in range(1, E + 1) if in_I(d, p, e))   # truncated gamma_p
    exact = (lhs == gamE * B - pd)                 # termwise identity, truncated at E on both sides
    tail = float((gam(d, p) - gamE) * B)           # what the truncation leaves out of gamma_p B
    return exact, tail, float(pd), float(gam(d, p) * B)
okB = True; worst = 0.0; sample = None
for (d, p, q1) in [(7, 3, 8), (7, 5, 24), (7, 7, 24), (23, 5, 16), (23, 7, 48), (23, 23, 8), (31, 3, 40), (31, 31, 16), (7, 13, 24)]:
    for N in (3, 6):
        ex, tail, pdv, gB = check_B(d, p, q1, N)
        okB &= ex; worst = max(worst, abs(tail)); sample = (pdv, gB)
report("B", "eps sum_{e in I0} sum_tau ded = gamma_p B - pd  (18 random diagrams, exact,", "tail<%.1e" % worst, okB)
print("     truncation e <= 40; last sample: pd = %.4f, gamma_p B = %.4f)" % sample)

# ---- C. the model series exp(c Gamma_e), Gamma_e = z1^(p^e) z2 --------------------------------
# v(c) = 1/(p-1) - eps  (|c pi_p| = p^(-1/(p-1)));  v(varpi) = rho.
# coefficient of z1^(k p^e) z2^k in exp(c z1^(p^e) z2) is c^k / k!, valuation -k eps + s_p(k)/(p-1)
# jet along z1^y z2^kappa of F(z) = exp(c Gamma_e(z/varpi)) at the top monomial k = min(y/p^e, kappa)
def vfact(n, p):
    s, q = 0, p
    while q <= n: s += n // q; q *= p
    return s
def digitsum(n, p):
    s = 0
    while n: s += n % p; n //= p
    return s
okC = True; worstC = F(0)
for (d, p, e) in [(7, 3, 1), (7, 5, 1), (7, 3, 3), (23, 5, 1), (7, 7, 1), (7, 7, 2)]:
    ep, g, r = eps(d, p), gam(d, p), rho(d, p)
    for (y, kap) in [(p ** e * 40, 7), (p ** e * 40, 40), (p ** e * 40, 90), (p ** e * 600, 13)]:
        k = min(y // p ** e, kap)
        v_coeff = k * (F(1, p - 1) - ep) - vfact(k, p)                 # v(c^k / k!)
        okC &= (v_coeff == -k * ep + F(digitsum(k, p), p - 1))
        yy, kk = k * p ** e, k                                         # exponents of the monomial reached
        v_jet = vfact(yy, p) + vfact(kk, p) + v_coeff - r * (yy + kk)  # mu! * coeff of F(z)=G(z/varpi)... see note
        model = g * (yy + kk) - ep * k                                 # gamma_p B - eps * (number of couplings)
        dev = v_jet - model
        worstC = max(worstC, abs(dev))
        bound = F(3 * (digitsum(yy, p) + digitsum(kk, p) + digitsum(k, p)), p - 1)
        okC &= (abs(dev) <= bound)
report("C", "model exp(c Gamma_e): v(jet) = gamma_p B - eps_p min(y/p^e, kappa) + O(digit sums)", "max dev %.3f" % float(worstC), okC)

# ---- D. the constants -------------------------------------------------------------------------
def Lratio(d):
    """L'/L(1, chi_d) from the Laurent coefficients of the Hurwitz zeta function."""
    S0 = mp.fsum(legendre(a, d) * (-mp.digamma(mp.mpf(a) / d)) for a in range(1, d))
    S1 = mp.fsum(legendre(a, d) * mp.stieltjes(1, mp.mpf(a) / d) for a in range(1, d))
    L1 = S0 / d
    dL1 = -mp.log(d) * L1 - S1 / d
    return dL1 / L1, L1
def lamK_table(d, X):
    lam = {}
    for p in range(2, X + 1):
        if is_prime(p):
            q, e = p, 1
            while q <= X:
                w = 1 - legendre(p, d) ** e
                if w: lam[q] = (w, p)
                q *= p; e += 1
    return lam
CONST = {}
for d in (7, 23, 31):
    r, L1 = Lratio(d)
    h = {7: 1, 23: 3, 31: 3}[d]
    okL = abs(L1 - mp.pi * h / mp.sqrt(d)) < mp.mpf(10) ** (-35)          # class number formula
    s0 = mp.mpf(1) + mp.mpf(10) ** (-12)
    chi = [legendre(a, d) for a in range(d)]
    num = (mp.dirichlet(s0 + mp.mpf(10) ** (-12), chi) - mp.dirichlet(s0 - mp.mpf(10) ** (-12) / 2, chi)) / (mp.mpf(3) * mp.mpf(10) ** (-12) / 2) / mp.dirichlet(s0, chi)
    cs = mp.euler - r                      # chowlaSelbergConst d
    c1 = -1 - cs                           # re_logDerivMean_one
    CONST[d] = (cs, c1)
    X = 200000
    lam = lamK_table(d, X)
    R = mp.fsum(w * mp.log(p) * (mp.mpf(1) / n - mp.mpf(1) / X) for n, (w, p) in lam.items()) - mp.log(X) - c1
    report("D", "d=%d: L(1,chi)=pi h/sqrt d; L'/L(1,chi)=%s; c_1=%s" % (d, mp.nstr(r, 12), mp.nstr(c1, 12)),
           "diff-quot %.1e, R_1(2e5)=%s" % (abs(num - r), mp.nstr(R, 3)), okL and abs(num - r) < 1e-6 and abs(R) < 5e-3)

# ---- E. the jet identity with constant partner weight -----------------------------------------
#   jetSize(y) - sum_nu lam(nu)(y/nu - kappa)_+  =  - kappa g(log(y/kappa)) + y log(kappa M rd/2pi) + mu(y)
#   g(t) = e^t R_1(e^t),  mu(y) = log y! - y log y + y
worstE = mp.mpf(0); rows = []
for d in (7, 23, 31):
    cs, c1 = CONST[d]
    for (y, kap, M, rd) in [(3000, 30, mp.mpf(1009 * 1013), mp.mpf('57.3')), (20000, 7, mp.mpf(10007 * 10009), mp.mpf('911.25')),
                            (20000, 2500, mp.mpf(101 * 103), mp.mpf('12.5')), (517, 517, mp.mpf(35), mp.mpf('3.75'))]:
        Omega = mp.e ** cs * 2 * mp.pi / rd                      # bigOmega
        jet = mp.log(mp.factorial(y)) + y * mp.log(M / Omega)    # jetSize y
        X = F(y, kap)
        lam = lamK_table(d, y)
        sfin = mp.fsum(w * mp.log(p) * Q(pos(F(y, n) - kap)) for n, (w, p) in lam.items())
        R1 = mp.fsum(w * mp.log(p) * (mp.mpf(1) / n - 1 / Q(X)) for n, (w, p) in lam.items() if n <= X) - mp.log(Q(X)) - c1
        g = Q(X) * R1
        mu = mp.log(mp.factorial(y)) - y * mp.log(y) + y
        lhs = jet - sfin
        rhs = -kap * g + y * mp.log(kap * M * rd / (2 * mp.pi)) + mu
        worstE = max(worstE, abs(lhs - rhs)); rows.append((d, y, kap, lhs, -kap * g, mu))
report("E", "jetSize(y) - s_fin(y;kappa) = -kappa g(log(y/kappa)) + y log(kappa M rd/2pi) + mu(y)", "max|diff| %s" % mp.nstr(worstE, 3), worstE < mp.mpf(10) ** (-30))
for (d, y, kap, lhs, lad, mu) in rows[:4]:
    print("     d=%d y=%d kappa=%d: height %s, ladder term -kappa g = %s, mu(y) = %s" % (d, y, kap, mp.nstr(lhs, 12), mp.nstr(lad, 8), mp.nstr(mu, 8)))

# ---- F. staircase minus ramp; local terms ------------------------------------------------------
#   log y! = sum_nu Lambda(nu) floor(y/nu);  h_p = sum_e [floor(y/p^e) - (1-chi(p^e))(y/p^e - kappa)_+]
for (d, y, kap) in [(7, 3000, 30), (23, 20000, 7)]:
    cs, c1 = CONST[d]
    M, rd = mp.mpf(1009 * 1013), mp.mpf('57.3')
    Omega = mp.e ** cs * 2 * mp.pi / rd
    tot = mp.mpf(0); neg = 0; minloc = (0, None); nprimes = 0; inert_sum = mp.mpf(0); split_sum = mp.mpf(0)
    for p in range(2, y + 1):
        if not is_prime(p): continue
        hp, q, e = F(0), p, 1
        while q <= y:
            hp += y // q - (1 - legendre(p, d) ** e) * pos(F(y, q) - kap)
            q *= p; e += 1
        nprimes += 1
        if hp < 0: neg += 1
        if hp < minloc[0]: minloc = (hp, p)
        tot += Q(hp) * mp.log(p)
        if legendre(p, d) == 1: split_sum += Q(hp) * mp.log(p)
        else: inert_sum += Q(hp) * mp.log(p)
    jet = mp.log(mp.factorial(y)) + y * mp.log(M / Omega)
    lam = lamK_table(d, y)
    sfin = mp.fsum(w * mp.log(p) * Q(pos(F(y, n) - kap)) for n, (w, p) in lam.items())
    diff = abs((tot + y * mp.log(M / Omega)) - (jet - sfin))
    report("F", "d=%d y=%d kappa=%d: sum_p h_p log p + y log(M/Omega) = jetSize - s_fin" % (d, y, kap), "diff %s" % mp.nstr(diff, 3), diff < mp.mpf(10) ** (-30))
    print("     local terms h_p < 0 at %d of %d primes (least: h_%d = %.2f); non-split part %s, split part %s, y log(1/Omega) = %s"
          % (neg, nprimes, minloc[1], float(minloc[0]), mp.nstr(inert_sum, 8), mp.nstr(split_sum, 8), mp.nstr(-y * mp.log(Omega), 8)))

# ---- G. the bookkeeping identity (H) on toy places, with the constants of D ----------------------
def run(d, q0, T, x, x1, b, m, k, step):
    cs, c1 = CONST[d]
    q1 = q0 * T; a = x * b
    units = [u for u in range(q1) if gcd(u, q1) == 1]
    aPl = [u for u in units if u % q0 == 1]
    bPl = [u for u in units if u % q0 == q0 - 1][::step]
    w = {u: (F(a, x) if u in bPl else F(a, x1)) for u in units}
    def place(nu): return nu % q1 if gcd(nu % q1, q1) == 1 else 1
    lam = lamK_table(d, a)
    def primeSum(y, tau):
        return mp.fsum(wt * mp.log(p) * Q(pos(F(y) / n - w[(place(-n) * tau) % q1])) for n, (wt, p) in lam.items())
    def localPS(p, y, tau):
        s, e = F(0), 1
        while p ** e <= 4 * a:
            if in_I(d, p, e): s += pos(F(y) / p ** e - w[(place(-p ** e) * tau) % q1])
            e += 1
        return eps(d, p) * s
    f = len(units)
    M, rd = mp.mpf(1009 * 1013), mp.mpf('57.3')
    Omega = mp.e ** cs * 2 * mp.pi / rd
    jet = lambda j: mp.log(mp.gamma(Q(j) + 1)) + Q(j) * mp.log(M / Omega)
    gain = lambda p: m * (sum(localPS(p, a, t) for t in aPl) + k * sum(localPS(p, w[t], t) for t in units))
    Fin = 2 * mp.fsum(Q(gain(p)) * mp.log(p) for p in range(2, x1) if is_prime(p) and legendre(p, d) != 1)
    SA = mp.fsum(primeSum(a, t) for t in aPl)
    SW = mp.fsum(primeSum(w[t], t) for t in units)
    SJ = mp.fsum(jet(w[t]) for t in units)
    meanlog = mp.fsum(mp.log(Q(w[t])) for t in units) / f
    smain = a * (mp.log(a) - meanlog + c1)
    rem = SA - len(aPl) * smain
    hmain = m * k * (SJ - SW)
    Arch = m * len(aPl) * smain + m * k * SJ
    eH = abs((hmain - m * rem + Fin) - Arch)                                   # (H)
    mu_a = mp.log(mp.factorial(a)) - a * mp.log(a) + a
    eX = abs((jet(a) - smain) - (a * (meanlog + mp.log(M * rd / (2 * mp.pi))) + mu_a))   # equality form of the excess
    # ladder form of the direction amount: only b-places contribute, at the rail log(x1/x)
    lad = mp.fsum(wt * mp.log(p) * Q(F(a, x1) * pos(F(x1, x * n) - 1)) for t in bPl for n, (wt, p) in lam.items()
                  if (place(-n) * t) % q1 not in bPl)
    eD = abs(SW - lad)
    return f, len(aPl), len(bPl), eH, eX, eD, Arch, Fin
for args in [(7, 8, 3, 5, 40, 30, 4, 6, 1), (23, 8, 15, 4, 60, 25, 2, 9, 2), (31, 16, 3, 6, 50, 20, 8, 5, 1)]:
    f, na, nb, eH, eX, eD, Arch, Fin = run(*args)
    report("G", "d=%d q1=%d f=%d #Phi_a=%d #Phi_b=%d: (H); excess equality; ladder form of sum s_fin(kappa_tau,tau)" % (args[0], args[1] * args[2], f, na, nb),
           "%s %s %s" % (mp.nstr(eH, 2), mp.nstr(eX, 2), mp.nstr(eD, 2)), max(eH, eX, eD) < mp.mpf(10) ** (-28) * max(1, abs(Arch)))
    print("     Arch = %s, Fin = %s, Arch - Fin = %s" % (mp.nstr(Arch, 10), mp.nstr(Fin, 10), mp.nstr(Arch - Fin, 10)))

print("\n%d checks, %d failed" % (len(OUT), OUT.count(False)))
