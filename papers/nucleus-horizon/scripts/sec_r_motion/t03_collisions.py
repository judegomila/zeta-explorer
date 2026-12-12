"""Collision times of adjacent real zeros of H_t under the backward flow, from the exact H_t:
solve H_t(x) = d_x H_t(x) = 0 for (x, t), t < 0, starting from every adjacent pair of the first 649 zeros.
Also the two-body time -(dx)^2/8, and the Csordas-Smith-Varga quantities from the first 10^6 zeros."""
import os, json, numpy as np, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
g1 = np.load(os.environ['ZEROS_1E6_NPY'])   # first 10^6 zeta zeros as float64 .npy (scripts/README.md, "Input that is not stored")
X = 2*g1
z0 = np.load(os.path.join(D, 'zeros_t0.npy'))
def csv(k):
    """Csordas-Smith-Varga g_K and lambda_K for the pair (x_k, x_{k+1}) (0-based k), all zeros incl. mirror images."""
    a, b = X[k], X[k+1]; oth = np.delete(X, [k, k+1])
    gK = np.sum(1/(a-oth)**2 + 1/(b-oth)**2) + np.sum(1/(a+X)**2 + 1/(b+X)**2)
    d2g = (b-a)**2*gK
    lam = ((1 - 1.25*d2g)**0.8 - 1)/(8*gK) if d2g < 0.8 else None
    return float(gK), float(d2g), (float(lam) if lam is not None else None)
rows = []
for k in range(len(z0)-1):
    a, b = z0[k], z0[k+1]; g = b - a
    two = -g*g/8
    if two < -0.6: continue
    best = None
    for c in (1.3, 1.1, 1.6, 2.0):
        try:
            x, t, err = hf.double_zero(0.5*(a+b) - 0.785*c*two, c*two, xmax=2100)
        except Exception as e:
            continue
        if err < 1e-9 and t < 0 and a - g < x < b + g + 1.0:
            best = (x, t, err); break
    gK, d2g, lam = csv(k)
    rows.append(dict(k=k+1, gamma_k=float(g1[k]), gamma_k1=float(g1[k+1]), dgamma=float(g1[k+1]-g1[k]),
                     s_norm=float((g1[k+1]-g1[k])*np.log(g1[k]/(2*np.pi))/(2*np.pi)), two_body=float(two),
                     x_c=(best[0] if best else None), t_c=(best[1] if best else None), gK=gK, d2g=d2g, lam_CSV=lam))
    print(rows[-1], flush=True)
json.dump(rows, open(os.path.join(D, 'collisions_low.json'), 'w'), indent=1)
