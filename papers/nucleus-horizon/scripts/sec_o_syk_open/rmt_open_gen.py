"""Gaussian-ensemble control in the format of syk_open_gen.py.  Usage: rmt_open_gen.py beta n nreal seed out.npz [--M 100] [--nA 30]
beta = 1: real symmetric matrix, real Gaussian channel vectors;  beta = 2: complex Hermitian, complex channel vectors.
Realisation r: matrix from default_rng([seed, r, 0]), channel vectors from default_rng([seed, r, 1])."""
import sys, math, time
import numpy as np, cupy as cp
beta, n, nreal, seed = (int(x) for x in sys.argv[1:5]); out = sys.argv[5]
def opt(name, default): return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
M = opt('--M', 100); nA = min(opt('--nA', 30), nreal)
E = np.empty((nreal, n)); WG = np.empty((nreal, n, 4)); A = np.empty((nA, n, M), np.complex64); t0 = time.time()
for r in range(nreal):
    rg = np.random.default_rng([seed, r, 0]); rc = np.random.default_rng([seed, r, 1])
    if beta == 1:
        X = rg.normal(size=(n, n)); H = cp.asarray((X + X.T)/math.sqrt(2*n)); C = rc.normal(size=(n, M))/math.sqrt(n)
    else:
        X = rg.normal(size=(n, n)) + 1j*rg.normal(size=(n, n)); H = cp.asarray((X + X.conj().T)/math.sqrt(4*n)); C = (rc.normal(size=(n, M)) + 1j*rc.normal(size=(n, M)))/math.sqrt(2*n)
    w, V = cp.linalg.eigh(H); a = V.conj().T @ cp.asarray(C)
    E[r] = cp.asnumpy(w); WG[r] = cp.asnumpy(abs(a[:, :4])**2)
    if r < nA: A[r] = cp.asnumpy(a).astype(np.complex64)
np.savez(out, E=E, WG=WG, A=A, seed=seed, N=0, D=n, M=M, label={1: 'GOE', 2: 'GUE'}[beta])
print('done', beta, n, nreal, time.time() - t0, 's')
