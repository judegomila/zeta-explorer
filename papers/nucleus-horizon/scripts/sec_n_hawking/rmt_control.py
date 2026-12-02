"""Gaussian ensemble control spectra on the GPU (same pipeline as syk_ed.py). Usage: rmt_control.py beta D nreal seed out.npy
beta = 1 (GOE, real symmetric), 2 (GUE, complex Hermitian). Output (nreal, D) sorted eigenvalues, scaled to semicircle radius 2."""
import sys, time, numpy as np, cupy as cp
beta = int(sys.argv[1]); D = int(sys.argv[2]); nreal = int(sys.argv[3]); seed = int(sys.argv[4]); out = sys.argv[5]
cp.random.seed(seed); E = np.empty((nreal, D)); t0 = time.time()
for r in range(nreal):
    A = cp.random.standard_normal((D, D))
    if beta == 2: A = A + 1j*cp.random.standard_normal((D, D))
    H = (A + A.conj().T)/np.sqrt(2*beta*D); del A
    E[r] = np.sort(cp.asnumpy(cp.linalg.eigvalsh(H))); del H; cp.get_default_memory_pool().free_all_blocks()
    print(f'beta {beta} D {D} real {r+1}/{nreal} elapsed {time.time()-t0:.0f}s', flush=True)
    np.save(out, E[:r + 1])
