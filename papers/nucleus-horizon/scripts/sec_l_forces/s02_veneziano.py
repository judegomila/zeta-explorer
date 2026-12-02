# Veneziano amplitude: pole ladder, residues, zeta-value expansion, spectral zeta of a Regge ladder.
from mpmath import mp, mpf, mpc, gamma, beta, zeta, binomial, nsum, inf, exp, log, nstr, rf, factorial, hurwitz
mp.dps = 40
print("== 1. Pole ladder: B(a,b) = sum_{n>=0} (-1)^n C(b-1,n)/(a+n)   (Re b>0); a=-alpha(s), b=-alpha(t)")
def ladder(a, b, N=40000):
    tot = mpc(0); coef = mpf(1)   # coef = (-1)^n C(b-1,n)
    for n in range(N):
        tot += coef/(a+n)
        coef *= -(b-1-n)/(n+1)
    return tot
for a, b in [(mpf('0.37'), mpf('8.6')), (mpc('-2.3', '0.4'), mpf('9.5')), (mpc('0.1', '3'), mpc('10.2', '-0.7'))]:
    ser = ladder(a, b)
    print("  a=%s b=%s  B=%s  rel.diff=%s" % (nstr(a, 5), nstr(b, 5), nstr(beta(a, b), 20), nstr(abs(ser/beta(a, b)-1), 3)))
print("   residue at alpha(s)=n is a polynomial of degree n in alpha(t): rf(alpha_t+1,n)/n!")
for n in range(0, 5):
    at = mpf('0.83'); b = -at
    res = (-1)**n*binomial(b-1, n)
    print("   n=%d residue=%s  rf(alpha_t+1,n)/n!=%s" % (n, nstr(res, 15), nstr(rf(at+1, n)/factorial(n), 15)))
print("\n== 2. Zeta values as expansion coefficients:")
print("   Gamma(1-a)Gamma(1-b)/Gamma(1-a-b) = exp( sum_{k>=2} zeta(k)/k (a^k+b^k-(a+b)^k) ),  |a|,|b|,|a+b|<1")
for a, b in [(mpf('0.2'), mpf('0.3')), (mpc('0.1', '0.25'), mpc('-0.3', '0.1')), (mpf('-0.45'), mpf('0.4'))]:
    lhs = gamma(1-a)*gamma(1-b)/gamma(1-a-b)
    rhs = exp(nsum(lambda k: zeta(k)/k*(a**k+b**k-(a+b)**k), [2, inf]))
    print("  a=%s b=%s  value=%s  rel.diff=%s" % (nstr(a, 4), nstr(b, 4), nstr(lhs, 20), nstr(abs(lhs/rhs-1), 3)))
print("   (zeta(k) = sum over the integer pole ladder n^-k: power sums of the Regge rungs)")
print("\n== 3. Spectral zeta of a linear trajectory M_n^2=(n-alpha0)/alpha', n>=1:")
print("   sum_n (alpha' M_n^2)^-s = zeta_Hurwitz(s,1-alpha0); at alpha0=1/2 it is (2^s-1) zeta(s)")
for s in [mpf(2), mpc(3, 1), mpf('1.5'), mpc('0.5', '14.134725141734693790457251983562')]:
    direct = zeta(s, mpf(1)/2)
    print("  s=%s direct=%s (2^s-1)zeta=%s diff=%s" % (nstr(s, 4), nstr(direct, 18), nstr((2**s-1)*zeta(s), 18),
                                                     nstr(abs(direct-(2**s-1)*zeta(s)), 3)))
for a0 in ['0.47', '0.5', '0.55', '1', '0']:
    a0 = mpf(a0)
    print("  alpha0=%s: zeta_H(2,1-alpha0)=%s ; zeta-regularised sum of rungs zeta_H(-1,1-alpha0)=%s" %
          (nstr(a0, 3), nstr(hurwitz(2, 1-a0), 12) if a0 != 1 else 'pole (n=1 massless)', nstr(hurwitz(-1, 1-a0), 12)))
