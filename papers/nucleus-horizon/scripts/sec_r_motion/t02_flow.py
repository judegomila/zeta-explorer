"""Snapshots of the real zeros of H_t for 0 < x <= 2010 (649 zeros at t = 0), forward and backward in t,
and the statistics used in NOTE.md Part 1: drift, counts, gap statistics, local energies.
usage: t02_flow.py fwd | bwd      (two processes)"""
import os, sys, json, numpy as np, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mode = sys.argv[1]
TS = {'fwd': [0.0, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0], 'bwd': [-0.005, -0.01, -0.02, -0.05, -0.1, -0.2, -0.5, -1.0]}[mode]
X1 = 2010.0
res = {}; arrs = {}
def Nsmooth(x, t): return x/(4*np.pi)*np.log(x/(4*np.pi)) - x/(4*np.pi) + 7/8 + t/16*np.log(x/(4*np.pi))
def rho(x, t): return np.log(x/(4*np.pi))/(4*np.pi) + t/(16*x)
for t in TS:
    z = hf.real_zeros(t, 1.0, X1, dx=0.02)
    arrs['t%g' % t] = z
    zz = z[(z > 200)]          # statistics away from the lowest zeros
    gaps = np.diff(zz); s = gaps*rho(0.5*(zz[1:]+zz[:-1]), t)
    r = dict(t=t, n_real=int(len(z)), n_real_le_2000=int((z <= 2000).sum()), Nsmooth_2000=float(Nsmooth(2000.0, t)),
             mean_s=float(s.mean()), var_s=float(s.var()), min_s=float(s.min()), max_s=float(s.max()),
             mean_inv_s2=float((1/s**2).mean()), min_gap_x=float(np.diff(z).min()))
    res['t%g' % t] = r; print(r, flush=True)
np.savez(os.path.join(D, 'flow_%s.npz' % mode), **arrs)
json.dump(res, open(os.path.join(D, 'flow_%s.json' % mode), 'w'), indent=1)
