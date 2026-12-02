"""Line 2 check P: the archimedean period against the p-adic defects (d = 7, curve 49a1).

(P1) Lean CMLattice.chowla_selberg: area(u Lambda) = pi e^{c_CS} 2 pi / sqrt(d), u making the
     discriminant a unit; scale-invariant form for class number one:
         area(Lambda)^6 |Delta(Lambda)| = (2 pi^2 e^{c_CS} / sqrt(d))^6,
     c_CS = gamma - L'/L(1, chi_{-d})  (Lean chowlaSelbergConst).
     49a1: g2 = 35/4, g3 = 49/8, Delta = -343, Lambda = Omega Z[(1+sqrt(-7))/2].
(P2) c_CS = lim_X ( log X - 1 - sum_{nu <= X} Lam_K(nu) (1/nu - 1/X) ),
     Lam_K(p^e) = Lambda(p^e)(1 - chi(p^e)) = 2 eps_p [e in I_p] log p.
(P3) sum_{e in I_p} eps_p p^{-e} = gamma_p (exact), so the sum in (P2) is the truncated
     sum of 2 gamma_p log p over the non-split primes.
"""
import mpmath as mp, numpy as np, sys
mp.mp.dps = 30
d = 7
chi = lambda n: mp.mpf(0) if n % d == 0 else (mp.mpf(1) if pow(n, (d - 1) // 2, d) == 1 else mp.mpf(-1))
chilist = [int(chi(a)) for a in range(d)]
L1 = mp.dirichlet(1, chilist); dL1 = mp.dirichlet(1, chilist, 1)
cCS = mp.euler - dL1 / L1
print("L(1,chi) =", mp.nstr(L1, 20), " pi/sqrt7 =", mp.nstr(mp.pi / mp.sqrt(7), 20))
print("c_CS = gamma - L'/L(1,chi) =", mp.nstr(cCS, 20))
g2, g3 = mp.mpf(35) / 4, mp.mpf(49) / 8
f = lambda x: 1 / mp.sqrt(4 * x**3 - g2 * x - g3)
Om = 2 * mp.quad(f, [mp.mpf(7) / 4, 2, 4, 16, 256, mp.inf])
area = Om**2 * mp.sqrt(7) / 2
lhs = area**6 * 343
rhs = (2 * mp.pi**2 * mp.e**cCS / mp.sqrt(7))**6
print("real period =", mp.nstr(Om, 20), " area =", mp.nstr(area, 20))
print("P1: area^6 |Delta| =", mp.nstr(lhs, 20), "\n    (2 pi^2 e^c/sqrt d)^6 =", mp.nstr(rhs, 20), " rel.diff =", mp.nstr(abs(lhs / rhs - 1), 5))

X = int(float(sys.argv[1])) if len(sys.argv) > 1 else 2 * 10**7
sieve = np.ones(X + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(X**0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]
qr = {1, 2, 4}
tot = 0.0
res = primes % d
nonsplit = primes[(res != 1) & (res != 2) & (res != 4)]
# e = 1 terms vectorised
w1 = np.where(nonsplit == d, 1.0, 2.0)
tot += float(np.sum(w1 * np.log(nonsplit) * (1.0 / nonsplit - 1.0 / X)))
for p in nonsplit[nonsplit <= int(X**0.5) + 1]:
    p = int(p); e = 2; pe = p * p
    while pe <= X:
        if p == d or e % 2 == 1:
            tot += (1.0 if p == d else 2.0) * np.log(p) * (1.0 / pe - 1.0 / X)
        e += 1; pe *= p
est = np.log(X) - 1 - tot
print(f"P2: X = {X}: log X - 1 - sum = {est:.8f}   c_CS = {float(cCS):.8f}   diff = {est - float(cCS):.2e}")
# P3 exact
from fractions import Fraction as Fr
ok = True
for p in (3, 5, 13, 7):
    eps = Fr(1, 2) if p == d else Fr(1)
    q = p if p == d else p * p
    gam = Fr(1, p - 1) - eps / (q - 1)
    geo = eps * (Fr(1, p - 1) if p == d else Fr(p, p * p - 1))
    ok &= (gam == geo)
print("P3 exact:", ok)
