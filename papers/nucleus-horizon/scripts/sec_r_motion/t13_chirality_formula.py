"""Chirality formula: tau_a(t; chi) - tau_a(-t; chi) = -4 sum_n Lambda(n) Im chi(n) n^(-1/2-a) sin(t log n)
(absolutely convergent for a > 1/2). Check for chi mod 5, chi(2) = i, at a = 1 and a = 3/2."""
import os, json, numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 25
chi = [0, 1, 1j, -1j, -1]
Lf = lambda s: mp.dirichlet(s, chi)
def tau(a, t):
    s = mp.mpf(1)/2 + a + 1j*mp.mpf(t)
    return 2*mp.re(mp.log(mp.mpf(5)/mp.pi)/2 + mp.digamma((s+1)/2)/2 + mp.diff(Lf, s)/Lf(s))
N = 2000000
sieve = np.ones(N+1, bool); sieve[:2] = False
for p in range(2, int(N**0.5)+1):
    if sieve[p]: sieve[p*p::p] = False
primes = np.nonzero(sieve)[0]
ns, lam = [], []
for p in primes:
    q = int(p)
    while q <= N: ns.append(q); lam.append(np.log(p)); q *= int(p)
ns = np.array(ns); lam = np.array(lam); imchi = np.array([0, 0, 1, -1, 0])[ns % 5]
rows = []
for a in [1.0, 1.5]:
    for t in [3.3, 10.0, 27.1]:
        lhs = float(tau(a, t) - tau(a, -t)); rhs = float(-4*np.sum(lam*imchi*ns**(-0.5-a)*np.sin(t*np.log(ns))))
        rows.append(dict(a=a, t=t, lhs=lhs, rhs=rhs, diff=lhs-rhs, tail_bound=float(4*N**(0.5-a)/(a-0.5))))
        print(rows[-1])
json.dump(rows, open(os.path.join(D, 'chirality_formula.json'), 'w'), indent=1)
