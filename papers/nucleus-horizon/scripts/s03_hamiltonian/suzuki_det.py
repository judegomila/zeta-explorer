"""Route (S): Suzuki's formula gamma_a(t) = (det(1+K_a[t])/det(1-K_a[t]))^2 for a = 2 (theorem range a > 1),
K_a[t] = integral operator on (-t,t) with kernel K_a(x+y) 1_{x+y>0}.
Discretisation: piecewise-polynomial collocation with product integration. Panels break at the points where
the eigenfunctions lose smoothness (x = log n - t and the second generation log n - log m + t); for every
collocation point the y-integral is split at the kernel kinks y = log n - x and at panel boundaries, so every
quadrature piece has a smooth integrand.  Double precision.
usage: suzuki_det.py [out.json]
"""
import os
import sys, json, math, numpy as np
from numpy.polynomial.legendre import leggauss
A = 2.0
def c_table(N, a):
    c = np.arange(N + 1, dtype=float) ** a
    sieve = np.ones(N + 1, bool)
    for p in range(2, N + 1):
        if sieve[p]:
            sieve[2 * p::p] = False
            c[p::p] *= (1 - p ** (-2 * a))
    return c
C = c_table(200, A)
def g2(x): return 2 * np.pi ** 2 * (1 - x) * (5 * x - 3)
def K(u, nmax_only=None):
    """K_2(u) for u>0 (array). nmax_only=1 gives the gamma-factor kernel (n=1 term only)."""
    u = np.asarray(u, float); eu = np.exp(-u); acc = np.zeros_like(u)
    nmax = int(math.floor(math.exp(u.max() + 1e-12))) if u.size else 0
    if nmax_only: nmax = min(nmax, nmax_only)
    for n in range(1, nmax + 1):
        x = n * eu; msk = x < 1
        acc[msk] += C[n] * g2(x[msk])
    return np.exp(-u / 2) * acc

def lagr(nodes, y):
    """Lagrange basis values L_j(y) for all j (nodes: (q,), y: (m,)) -> (m,q)"""
    q = len(nodes); out = np.ones((len(y), q))
    for j in range(q):
        for k in range(q):
            if k != j:
                out[:, j] *= (y - nodes[k]) / (nodes[j] - nodes[k])
    return out

def build(t, q=10, hmax=0.1, qq=14, nmax_only=None):
    cs = [0.0] + [math.log(n) for n in range(2, int(math.exp(2 * t)) + 1)]
    cs = [c for c in cs if c < 2 * t]
    br = {-t, t}
    gen1 = [c - t for c in cs if -t < c - t < t]
    br.update(gen1)
    br.update(c / 2 for c in cs if c / 2 < t)   # kinks of the kernel diagonal K(2x) (needed for the traces)
    for yb in gen1:
        for c in cs:
            x = c - yb
            if -t < x < t: br.add(x)
    br = sorted(br)
    # merge near-duplicates, subdivide
    edges = [br[0]]
    for b in br[1:]:
        if b - edges[-1] > 1e-9: edges.append(b)
    fine = [edges[0]]
    for i in range(len(edges) - 1):
        n = max(1, int(math.ceil((edges[i + 1] - edges[i]) / hmax)))
        for k in range(1, n + 1):
            fine.append(edges[i] + (edges[i + 1] - edges[i]) * k / n)
    edges = fine
    gx, gw = leggauss(q); hx, hw = leggauss(qq)
    P = len(edges) - 1
    nodes = [0.5 * (edges[p] + edges[p + 1]) + 0.5 * (edges[p + 1] - edges[p]) * gx for p in range(P)]
    n = P * q
    M = np.zeros((n, n))
    for pi in range(P):
        for i in range(q):
            xi = nodes[pi][i]; row = pi * q + i
            lo = -xi
            cuts = sorted(set([c - xi for c in cs if lo < c - xi < t] + [e for e in edges if lo < e < t] + [max(lo, -t), t]))
            for s in range(len(cuts) - 1):
                y0, y1 = cuts[s], cuts[s + 1]
                if y1 - y0 < 1e-14: continue
                ym = 0.5 * (y0 + y1)
                p = max(0, min(P - 1, int(np.searchsorted(edges, ym) - 1)))
                y = ym + 0.5 * (y1 - y0) * hx; w = 0.5 * (y1 - y0) * hw
                kv = K(xi + y, nmax_only)
                M[row, p * q:(p + 1) * q] += (w * kv) @ lagr(nodes[p], y)
    return M, n

def gamma_of_t(t, **kw):
    M, n = build(t, **kw)
    ev = np.linalg.eigvals(M)
    sp, lp = np.linalg.slogdet(np.eye(n) + M); sm, lm = np.linalg.slogdet(np.eye(n) - M)
    return {"t": t, "n": n, "log_gamma": 2 * (lp - lm), "sign_det_plus": sp, "sign_det_minus": sm,
            "top_eig": float(np.max(ev.real)), "bottom_eig": float(np.min(ev.real)), "max_imag_eig": float(np.max(np.abs(ev.imag)))}

if __name__ == "__main__":
    out = {"a": A, "rows": []}
    ts = [0.01 * k for k in range(1, 81)]
    for t in ts:
        r1 = gamma_of_t(t, q=8, hmax=0.1, qq=12)
        r2 = gamma_of_t(t, q=12, hmax=0.05, qq=16)
        r2["log_gamma_coarse"] = r1["log_gamma"]; r2["gamma"] = math.exp(r2["log_gamma"])
        r2["rel_change_gamma"] = math.expm1(r1["log_gamma"] - r2["log_gamma"])
        if t < math.log(2) / 2 + 0.2:
            r3 = gamma_of_t(t, q=12, hmax=0.05, qq=16, nmax_only=1)
            r2["log_gamma_archimedean_only"] = r3["log_gamma"]
        out["rows"].append(r2)
        print("t=%.2f n=%d gamma=%.10g relchg=%.1e 1-top=%.3e 1+bot=%.3e arch-only ratio=%s" % (t, r2["n"], r2["gamma"], r2["rel_change_gamma"],
              1 - r2["top_eig"], 1 + r2["bottom_eig"], ("%.6g" % math.exp(r2["log_gamma"] - r2["log_gamma_archimedean_only"])) if "log_gamma_archimedean_only" in r2 else "-"), flush=True)
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s03_hamiltonian"), "suzuki_det_a2.json"), "w"), indent=1)
