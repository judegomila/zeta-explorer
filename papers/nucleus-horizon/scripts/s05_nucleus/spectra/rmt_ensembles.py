"""GOE / GUE reference ensembles. Usage: rmt_ensembles.py GOE|GUE N nsamp seed out.npz
Keeps the central half of each spectrum, unfolded with the semicircle staircase."""
import sys, numpy as np
kind, N, ns, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = np.random.default_rng(seed)
def stair(x):  # semicircle on [-2,2], cumulative fraction
    x = np.clip(x, -2, 2); return 0.5 + x*np.sqrt(4 - x*x)/(4*np.pi) + np.arcsin(x/2)/np.pi
res = []
for k in range(ns):
    if kind == 'GOE':
        A = rng.standard_normal((N, N)); H = (A + A.T)/np.sqrt(2*N)
    else:
        A = rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)); H = (A + A.conj().T)/np.sqrt(4*N)
    ev = np.linalg.eigvalsh(H)
    x = N*stair(ev)
    res.append(x[N//4: N//4 + N//2])
np.savez(out, x=np.array(res), kind=kind, N=N)
print(kind, 'done', np.mean(np.diff(np.array(res), axis=1)))
