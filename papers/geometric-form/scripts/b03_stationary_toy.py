"""Check: the stationary frame of IsStationary (mu v_a = v_{a+1}; Gram v* J v zero except
(d,d) entry = +-1) is the Krylov frame of the divided-difference vector on 2d+1 nodes with
alternating signs (IsSteep (2),(4))."""
import mpmath as mp
mp.mp.dps = 40
for d in (1, 2, 4, 7):
    M = 2 * d + 1
    mu = [mp.mpf(-10 - 3 * i) - mp.mpf((i * i) % 5) / 2 for i in range(M)]   # strictly decreasing
    w = [1 / mp.fprod(mu[i] - mu[j] for j in range(M) if j != i) for i in range(M)]
    signs = [int(mp.sign(x)) for x in w]
    eps = [(-1) ** i for i in range(M)]
    c = [mp.sqrt(abs(x)) for x in w]                                 # v_0 = (c_i)
    gram = [[mp.fsum(eps[i] * c[i] ** 2 * mu[i] ** (a + b) for i in range(M)) for b in range(d + 1)] for a in range(d + 1)]
    off = max(abs(gram[a][b]) for a in range(d + 1) for b in range(d + 1) if (a, b) != (d, d))
    print(f"d={d}: sign(w_i) = {signs[:5]}..  equals eps_i*sign(w_0): {all(signs[i]==signs[0]*eps[i] for i in range(M))}; "
          f"max |Gram entry off (d,d)| = {mp.nstr(off,3)}; Gram(d,d) = {mp.nstr(gram[d][d],12)}")
