"""Velocity identity: H_xx/H_x at a zero of H_0 against 2*sum 1/(x_k - x_j) over the first 10^6 zeros, their mirror
images, and a density tail. Also times mpmath.zetazero at the height of the Csordas-Smith-Varga pair."""
import os, json, time, numpy as np, mpmath as mp, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
g1 = np.load(os.environ['ZEROS_1E6_NPY'])   # first 10^6 zeta zeros as float64 .npy (scripts/README.md, "Input that is not stored")
X = 2*g1; g = hf.Grid(0.0, 2000.0); z = np.load(os.path.join(D, 'zeros_t0.npy'))
rows = []
for k in [0, 9, 99, 399, 600]:
    xk = X[k]; H = g.eval([z[k]], 2)[:, 0]
    v_exact = (H[2]/H[1]).real
    d = np.delete(X, k)
    s = 2*np.sum(1/(xk - d)) + 2*np.sum(1/(xk + X))
    Xm = X[-1] + 0.5*(X[-1]-X[-2])
    tail = float(mp.quad(lambda y: 2*(mp.log(y/(4*mp.pi))/(4*mp.pi))*2*xk/(xk*xk - y*y), [Xm, 10*Xm, mp.inf]))
    rows.append([k+1, float(xk), float(v_exact), float(s), tail, float(s + tail)])
    print(rows[-1])
out = json.load(open(os.path.join(D, 'validate.json'))) if os.path.exists(os.path.join(D, 'validate.json')) else {}
out['velocity_identity_cols'] = 'k, x_k, H_xx/H_x, 2*sum(first 1e6 zeros and mirrors), tail, sum+tail'
out['velocity_identity'] = rows
json.dump(out, open(os.path.join(D, 'validate.json'), 'w'), indent=1)
mp.mp.dps = 20; t0 = time.time(); print(mp.zetazero(1115578), time.time()-t0)
