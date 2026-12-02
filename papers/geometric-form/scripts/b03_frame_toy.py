"""Toy check of the frame form of Theorem B (03-theorem-B.md, section 2).
Gamma = Z/n acting on T = C^n by cyclic shift; pr0 = projection on a set of d0 frequencies
(a Gamma-stable subspace); B : C^s -> T with pr0 B an isometry (orthonormal columns in T0).
Checks: (i) ||F||^2 = (1/|G|) sum ||B* rho(g) B||^2 ; (ii) tight-frame deviation bound
||F - (s/d0) pr0||^2 <= 3 eps s^2/d0 ; (iii) Cauchy-Schwarz average over translates;
(iv) spread inequality for adversarial subspaces; (v) greedy count of translates."""
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def run(n, d0, s, conc=None, label="", defect=0.0):
    # Fourier basis: T0 = span of frequencies 0..d0-1 ; work in Fourier coordinates.
    # rho(g) acts diagonally: multiplication by exp(2 pi i g k / n) on frequency k.
    X = rng.normal(size=(d0, s)) + 1j * rng.normal(size=(d0, s))
    if conc is not None:            # concentrate B on the first `conc` frequencies
        X[conc:, :] = 0
    Q, _ = np.linalg.qr(X)          # d0 x s, orthonormal columns: pr0 B isometry
    if defect:                      # spoil the isometry: singular values in [1-defect, 1+defect]
        Q = Q * (1 + defect * (2 * rng.random(s) - 1))[None, :]
    k = np.arange(d0)
    ph = lambda g: np.exp(2j * np.pi * g * k / n)[:, None]
    # frame operator F = (1/n) sum_g rho(g) Q Q* rho(g)^-1  -> diagonal with entries row norms^2
    rows = (np.abs(Q) ** 2).sum(axis=1)
    F2 = (rows ** 2).sum()                     # ||F||_HS^2 (exact: off-diagonal terms average out)
    # (i) direct second moment
    sm = 0.0
    for g in range(n):
        M = Q.conj().T @ (ph(g) * Q)
        sm += (np.abs(M) ** 2).sum()
    id_err = abs(sm / n - F2) / F2
    lam = np.linalg.eigvalsh(Q.conj().T @ Q)
    eps_iso = np.maximum(0, 1 - lam).sum() / s   # exact least defect in IsNearIsometry
    # C-S test on the worst stable subspace: W = the m frequencies with largest F-eigenvalue
    srt = np.sort(rows)[::-1]; cs_stable = max(srt[:m].sum() - s * math.sqrt(m / d0 * (1 + max(eps_iso, d0 * F2 / s**2 - 1))) for m in range(1, d0 + 1))
    eps_mom = d0 * F2 / s ** 2 - 1.0           # smallest eps in hypothesis (5)
    eps = max(eps_iso, eps_mom, 1e-12)
    c = s / d0
    dev = ((rows - c) ** 2).sum()              # ||F - c pr0||^2
    print(f'   eps_iso={eps_iso:.4f} eps_mom={eps_mom:.4f}  max over stable W of [tr(pr_W F) - s sqrt(alpha(1+eps))] = {cs_stable:.4f} (<=0 required)')
    dev_bound = 3 * eps * s ** 2 / d0
    rank_lb = rows.sum() ** 2 / F2             # rank >= (tr F)^2 / tr F^2
    rank = int((rows > 1e-9 * rows.max()).sum())
    # (v) greedy over translates, tracking span; (iii),(iv) on the running span W
    basis = np.zeros((d0, 0), dtype=complex)
    t = 0; worst_cs = -1e9; worst_spread = -1e9
    target = (1 - 16 * eps) * d0
    hist = []
    while 16 * eps < 1 and basis.shape[1] < target - 1e-9 and t < 4000:
        dimW = basis.shape[1]; alpha = dimW / d0
        best = (-1, None)
        tot = 0.0; minpre = s
        cand = range(n) if n <= 400 else rng.choice(n, 400, replace=False)
        for g in cand:
            Bg = ph(g) * Q
            R = Bg - basis @ (basis.conj().T @ Bg)       # component outside W
            sv = np.linalg.svd(R, compute_uv=False)
            new = int((sv > 1e-8).sum())
            tot += s - (sv ** 2).sum()                    # ||pr_W rho(g) B||^2
            minpre = min(minpre, s - new)                 # dim of preimage of W
            if new > best[0]: best = (new, g)
        avg = float((rows * (np.abs(basis) ** 2).sum(axis=1)).sum())   # exact group average = tr(pr_W F)
        worst_cs = max(worst_cs, avg - s * math.sqrt(alpha * (1 + eps)))
        worst_spread = max(worst_spread, minpre - ((1 + alpha) / 2 + 1.5 * eps) * s)
        Bg = ph(best[1]) * Q
        R = Bg - basis @ (basis.conj().T @ Bg)
        U, sv, _ = np.linalg.svd(R, full_matrices=False)
        basis = np.concatenate([basis, U[:, sv > 1e-8]], axis=1)
        t += 1; hist.append(basis.shape[1])
    bound_t = 2.5 * (1 + math.log(1 / (16 * eps))) * d0 / s if 16 * eps < 1 else float('nan')
    print(f"{label} n={n} d0={d0} s={s}: eps={eps:.4f}  identity relerr={id_err:.1e}  "
          f"dev={dev:.4f}<=3eps s^2/d0={dev_bound:.4f}:{dev<=dev_bound+1e-12}  "
          f"rank={rank}>= (trF)^2/trF^2={rank_lb:.1f}  "
          f"CS slack(max avg - s sqrt(alpha(1+eps)))={worst_cs:.3f}  "
          f"spread slack(max)={worst_spread:.2f}  greedy t={t} span={basis.shape[1]} "
          f"target={(1-16*eps)*d0:.1f}  bound on t={bound_t:.1f}")

run(240, 200, 60, label="[generic]")
run(360, 300, 100, label="[generic]")
run(1200, 1000, 200, label="[generic]")
run(1200, 1000, 200, defect=0.05, label="[isometry defect]")
run(600, 500, 20, label="[small source]")
run(240, 200, 60, conc=100, label="[concentrated on half the frequencies: hypothesis (5) fails]")
