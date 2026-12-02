# Freund-Witten adelic product and the local (Gel'fand-Graev / Tate) gamma factors.
# All zeta values by Euler-Maclaurin summation (no functional equation used).
from mpmath import mp, mpf, mpc, gamma, pi, beta, bernoulli, factorial, log, zeta, nstr, primepi
import itertools, json, sys
mp.dps = 50

def zeta_em(s, N=80, K=45):
    s = mpc(s)
    tot = sum(mpf(n)**(-s) for n in range(1, N))
    tot += mpf(N)**(1-s)/(s-1) + mpf(N)**(-s)/2
    poch = s
    for k in range(1, K+1):
        tot += bernoulli(2*k)/factorial(2*k)*poch*mpf(N)**(-s-2*k+1)
        poch *= (s+2*k-1)*(s+2*k)
    return tot

def G_inf(s):   # zeta_inf(s)/zeta_inf(1-s), zeta_inf = pi^{-s/2} Gamma(s/2)
    return pi**(-s/2)*gamma(s/2)/(pi**(-(1-s)/2)*gamma((1-s)/2))
def G_p(p, s):  # zeta_p(s)/zeta_p(1-s)
    return (1-mpf(p)**(s-1))/(1-mpf(p)**(-s))

out = {}
print("== 0. Euler-Maclaurin zeta against mpmath.zeta (sanity; mpmath uses the functional equation for Re s<0)")
for s in [mpc(2), mpc(0.5, 14.134725), mpc(-1.3, 2.2), mpc(-3.5), mpc(0.2, -40)]:
    print("  s=", nstr(s, 8), " |diff| =", nstr(abs(zeta_em(s)-zeta(s)), 3))

pts = [(mpf(1)/3, mpf(1)/3), (mpf('0.3'), mpf('0.45')), (mpc('0.2', '0.7'), mpc('0.5', '-1.1')),
       (mpc('-0.6', '2.0'), mpc('1.9', '0.3')), (mpc('0.5', '3.0'), mpc('0.5', '-5.0')),
       (mpf('-1.5'), mpf('-2.2')), (mpc('0.5', '14.0'), mpc('0.25', '-9.0'))]

print("\n== 1. Real place: B(a,b)+B(b,c)+B(c,a) = G_inf(a) G_inf(b) G_inf(c),  a+b+c=1")
print("   (three-channel Veneziano amplitude; a=-alpha(s), b=-alpha(t), c=-alpha(u))")
for a, b in pts:
    c = 1-a-b
    lhs = beta(a, b)+beta(b, c)+beta(c, a)
    rhs = G_inf(a)*G_inf(b)*G_inf(c)
    print("  a=%s b=%s  A_inf=%s  rel.diff=%s" % (nstr(a, 6), nstr(b, 6), nstr(rhs, 22), nstr(abs(lhs/rhs-1), 3)))

print("\n== 2. p-adic place: integral over Q_p of |x|^{a-1}|1-x|^{b-1} by exhaustive residue sum")
def padic_brute(p, n, a, b):
    c = 1-a-b
    q = mpf(p)
    def ball(a_, b_):  # integral over Z_p of |x|^{a_-1}|1-x|^{b_-1}; residues mod p^n, exact tails at x=0,1
        tot = mpf(0)
        M = p**n
        cnt = {}
        for x in range(M):
            if x == 0 or x == 1: continue
            vx = 0; y = x
            while y % p == 0: y //= p; vx += 1
            v1 = 0; y = (x-1)
            while y % p == 0: y //= p; v1 += 1
            cnt[(vx, v1)] = cnt.get((vx, v1), 0)+1
        for (vx, v1), k in cnt.items():
            tot += k*q**(-n)*q**(-vx*(a_-1))*q**(-v1*(b_-1))
        # tails: x in p^n Z_p and x in 1+p^n Z_p
        tot += (1-1/q)*q**(-n*a_)/(1-q**(-a_))
        tot += (1-1/q)*q**(-n*b_)/(1-q**(-b_))
        return tot
    inner = ball(a, b)
    # |x|>1: y=1/x gives integral over pZ_p of |y|^{c-1}|1-y|^{b-1} = (1-1/p) p^{-c}/(1-p^{-c})
    outer = (1-1/q)*q**(-c)/(1-q**(-c))
    return inner+outer
for p, n in [(2, 12), (3, 8), (5, 5), (7, 4)]:
    for a, b in [(mpf(1)/3, mpf(1)/3), (mpc('0.2', '0.7'), mpc('0.5', '-1.1'))]:
        c = 1-a-b
        lhs = padic_brute(p, n, a, b)
        rhs = G_p(p, a)*G_p(p, b)*G_p(p, c)
        q = mpf(p)
        three = sum((1-1/q)*q**(-x)/(1-q**(-x)) for x in (a, b, c))+(q-2)/q
        print("  p=%d n=%d a=%s: A_p=%s  brute rel.diff=%s  3-ladder form rel.diff=%s" %
              (p, n, nstr(a, 4), nstr(rhs, 20), nstr(abs(lhs/rhs-1), 3), nstr(abs(three/rhs-1), 3)))

print("\n== 3. Adelic product A_inf * prod_p A_p = 1, prod_p G_p(s) continued as zeta(s)/zeta(1-s) (Euler-Maclaurin)")
res = []
for a, b in pts:
    c = 1-a-b
    Ainf = G_inf(a)*G_inf(b)*G_inf(c)
    Afin = mpf(1)
    for x in (a, b, c):
        Afin *= zeta_em(x)/zeta_em(1-x)
    prod = Ainf*Afin
    res.append((nstr(a, 6), nstr(b, 6), nstr(Ainf, 25), nstr(abs(prod-1), 3)))
    print("  a=%s b=%s  A_inf=%s  |A_inf*A_fin-1|=%s" % res[-1])

print("\n== 4. Partial products prod_{p<=P} A_p * A_inf at a=b=c=1/3 (no convergence)")
from sympy import primerange
a = b = c = mpf(1)/3
Ainf = G_inf(a)**3
part = mpf(1); marks = [10, 100, 1000, 10**4, 10**5, 10**6]; mi = 0
for p in primerange(2, 10**6+1):
    while mi < len(marks) and p > marks[mi]:
        print("  P=%d  A_inf*prod = %s" % (marks[mi], nstr(Ainf*part, 12))); mi += 1
    part *= G_p(p, a)**3
print("  P=%d  A_inf*prod = %s" % (marks[-1], nstr(Ainf*part, 12)))

print("\n== 5. Prime-power ladder inside the p-adic amplitude")
print("   s-channel term of A_p: (1-1/p) sum_{m>=1} p^{-m a};  sum_p log p/(1-1/p) * term = -zeta'/zeta(a)")
from mpmath import diff
for a in [mpf(4), mpc(3, 2)]:
    tot = mpc(0)
    for p in primerange(2, 10**6+1):
        q = mpf(p); tot += log(q)*q**(-a)/(1-q**(-a))
    ref = -diff(zeta, a)/zeta(a)
    print("  a=%s  sum=%s  -zeta'/zeta=%s  diff=%s" % (nstr(a, 4), nstr(tot, 15), nstr(ref, 15), nstr(abs(tot-ref), 3)))
print("   poles of the s-channel term: a = 2 pi i k/log p; spacing 2pi/log p =",
      [(p, nstr(2*pi/log(p), 8)) for p in (2, 3, 5, 7)])
