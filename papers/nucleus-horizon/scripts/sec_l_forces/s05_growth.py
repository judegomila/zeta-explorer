# Growth laws of level densities: Bethe (Fermi gas), partitions / string oscillators, primon gas, zeros.
from mpmath import mp, mpf, exp, sqrt, pi, log, nstr, li
import math
mp.dps = 30
# exact partition numbers by Euler's pentagonal recurrence
N = 6000
p = [0]*(N+1); p[0] = 1
for n in range(1, N+1):
    tot = 0; k = 1
    while True:
        g1 = k*(3*k-1)//2; g2 = k*(3*k+1)//2
        if g1 > n: break
        sgn = 1 if k % 2 else -1
        tot += sgn*p[n-g1]
        if g2 <= n: tot += sgn*p[n-g2]
        k += 1
    p[n] = tot
print("== 1. One fermion species on an equidistant ladder (spacing d): number of excitations of energy n d is p(n).")
print("   Bethe one-component formula rho(U)=exp(2 sqrt(aU))/(sqrt(48) U), a=pi^2/(6d), U=nd  ==  Hardy-Ramanujan")
# brute-force check of the fermion count for small n: particle-hole excitations of a filled Fermi sea
def fermi_count(n, depth=None):
    # number of ways to choose distinct levels (Maya diagrams) with total excitation n == partitions of n
    from functools import lru_cache
    @lru_cache(None)
    def part(n, m):   # partitions of n with parts <= m
        if n == 0: return 1
        if m == 0: return 0
        return part(n, m-1)+(part(n-m, m) if n >= m else 0)
    return part(n, n)
import itertools
def fermi_brute(n, L=14):
    # levels -L..L-1 ; ground state fills -L..-1; count configurations with L particles and energy excess n
    lev = list(range(-L, L)); E0 = sum(range(-L, 0)); cnt = 0
    for occ in itertools.combinations(lev, L):
        if sum(occ)-E0 == n: cnt += 1
    return cnt
print("   brute-force fermion configurations (28 levels, 14 particles):", [fermi_brute(n, 9) for n in range(0, 9)], " p(n):", p[:9])
for n in [10, 100, 1000, 6000]:
    hr = exp(pi*sqrt(mpf(2)*n/3))/(4*sqrt(3)*n)
    print("   n=%5d  p(n)=%s  Bethe/HR=%s  ratio=%s" % (n, nstr(mpf(p[n]), 12), nstr(hr, 12), nstr(hr/p[n], 8)))
print("\n== 2. U-239 at S_n in string variables (a_LD=A/8 MeV^-1)")
aLD = mpf(239)/8; U = mpf('4.806')
S = 2*sqrt(aLD*U)
g = 6*aLD/pi**2
print("   2 sqrt(aU)=%s ; single-particle density g=6a/pi^2=%s MeV^-1 ; level number N=gU=%s ; 2 pi sqrt(N/6)=%s" %
      (nstr(S, 6), nstr(g, 5), nstr(g*U, 5), nstr(2*pi*sqrt(g*U/6), 6)))
print("   bosonic string (24 transverse oscillators) has the same entropy 4 pi sqrt(N) at N=%s" % nstr((S/(4*pi))**2, 4))
print("\n== 3. Growth-law table: log of the number of states below E, local exponent d log S / d log E")
import numpy as np
print("   system                         S(E)=log N(<E)                exponent")
print("   nucleus (Bethe)                2 sqrt(aU)                    1/2")
print("   string, in level N             4 pi sqrt(N)                  1/2")
print("   string / hadrons, in mass M    4 pi sqrt(alpha') M ; M/T_H   1")
print("   integers (primon gas)          E                             1")
print("   prime-power rungs              E - log E                     1")
print("   zeta zeros                     log(T/2pi * log(T/2pi e))     0 (logarithmic)")
print("   black hole (formal)            4 pi G M^2                    2")
for T in [1e2, 1e4, 1e6, 1e12]:
    NT = T/(2*math.pi)*math.log(T/(2*math.pi*math.e))+7/8
    print("   zeros: T=%.0e  N(T)=%.4e  log N=%.3f  d log N/d log T=%.4f" %
          (T, NT, math.log(NT), (T/(2*math.pi))*math.log(T/(2*math.pi))/NT))
