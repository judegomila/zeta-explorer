# Spacing statistics: Regge/Veneziano ladder, prime-power rungs, zeta zeros, reference ensembles.
import numpy as np, math
from mpmath import mp, zetazero, log, pi
from sympy import primerange
def stats(sp):
    sp = np.asarray(sp, float); sp = sp/sp.mean()
    r = np.minimum(sp[1:], sp[:-1])/np.maximum(sp[1:], sp[:-1])
    return sp.var(), r.mean(), (sp < 0.25).mean(), len(sp)
rows = []
# 1. Veneziano / exact linear Regge ladder: poles at alpha(s)=n
rows.append(("Veneziano pole ladder alpha(s)=n (exact)",) + stats(np.ones(1000)))
# 2. rho-a2 trajectory, PDG masses (GeV), J=1..6, spacings in M^2
M = np.array([0.77526, 1.3182, 1.6888, 1.967, 2.330, 2.450])
rows.append(("rho/a2 leading trajectory, M^2, J=1..6 (5 spacings)",) + stats(np.diff(M**2)))
# 3. prime-power rungs m log p in windows; unfolded by the local density e^x/x of rungs (x=log q)
def rungs(lo, hi):
    ps = list(primerange(2, hi+1)); q = []
    for p in ps:
        v = p
        while v <= hi:
            if v >= lo: q.append(v)
            v *= p
    q = np.array(sorted(q), float)
    return q
for lo, hi in [(10**5, 2*10**5), (10**6, 2*10**6), (10**7, 2*10**7)]:
    q = rungs(lo, hi)
    sp = np.diff(q)/np.log(q[:-1])      # rung spacing in x=log q is dq/q; density of rungs in x is q/log q
    rows.append(("prime-power rungs, q in [%.0e,%.0e]" % (lo, hi),) + stats(sp))
# 3b. one prime's own ladder: m log p, equal spacing
rows.append(("single prime ladder m log p (exact)",) + stats(np.ones(1000)))
# 4. zeta zeros 1..N (unfolded with the smooth counting function)
mp.dps = 20
N = 1200
g = np.array([float(zetazero(n).imag) for n in range(1, N+1)])
unf = g/(2*np.pi)*np.log(g/(2*np.pi*np.e))+7/8
rows.append(("zeta zeros 1..%d" % N,) + stats(np.diff(unf)))
# 5. reference ensembles (Monte Carlo, bulk of 400x400 matrices)
rng = np.random.default_rng(1)
def ens(kind, n=400, reps=60):
    sp = []
    for _ in range(reps):
        if kind == 'GOE':
            A = rng.normal(size=(n, n)); H = (A+A.T)/2
        else:
            A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); H = (A+A.conj().T)/2
        e = np.linalg.eigvalsh(H)/math.sqrt(n)
        e = e[n//4:3*n//4]
        # unfold with the semicircle (radius depends on normalisation: fit locally)
        s = np.diff(e); k = 20
        loc = np.convolve(s, np.ones(k)/k, mode='same')
        sp.extend((s/loc)[k:-k])
    return np.array(sp)
for kind in ('GOE', 'GUE'):
    rows.append((kind+" (Monte Carlo)",) + stats(ens(kind)))
rows.append(("Poisson (Monte Carlo)",) + stats(rng.exponential(size=200000)))
print("%-52s %10s %8s %10s %8s" % ("sequence", "var(s)", "<r>", "P(s<1/4)", "n"))
for r in rows: print("%-52s %10.4f %8.4f %10.4f %8d" % r)
print("reference: Poisson var 1, <r>=0.3863, P(s<1/4)=0.2212; GOE 0.273 (Wigner surmise) / <r>=0.5307; GUE 0.178 / <r>=0.5996; picket fence 0 / 1")
