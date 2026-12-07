"""Step 3 input. Fiducial lensed C_l and two-sided derivatives with respect to the six LCDM parameters (full CAMB runs,
non-linear lensing recomputed). usage: 02_camb_derivs.py lmax_calc lmax_out out.npz"""
import sys, time, numpy as np, camb
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl
lmax, lout, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def run(**over):
    p = cl.camb_params(lmax, lsb=2, **over); r = camb.get_results(p)
    return r.get_cmb_power_spectra(lmax=lout, CMB_unit='muK', raw_cl=True)['total'][:, [0, 1, 3]], r.get_derived_params()
res = {}; t = time.time()
f, der = run(); res['fid'] = f; print('fid', der['rstar'], der['thetastar'], r'H0', camb.get_results(cl.camb_params(100)).Params.H0, time.time() - t, flush=True)
import json; res['derived'] = json.dumps({k: float(v) for k, v in der.items()})
for k in cl.PARAMS:
    h = cl.STEPS[k]; up, _ = run(**{k: cl.FID[k] + h}); dn, _ = run(**{k: cl.FID[k] - h})
    res['d_' + k] = (up - dn)/(2*h); res['d2_' + k] = (up + dn - 2*f)/h**2; print(k, time.time() - t, flush=True)
np.savez(out, **res)
