"""Step 6 input. Exact CAMB lensed spectra for the full comb in P(k) (all teeth n<=97 with s log n <= 100, no interpolation in
omega, no linearisation in eps), at chosen points: C_l(eps) - C_l(0). usage: 06a_camb_exact_comb.py out.npz  s,t0,a,eps ..."""
import sys, time, numpy as np, camb
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl
out = sys.argv[1]; t = time.time(); p = cl.camb_params(3300); r = camb.get_transfer_functions(p); print('transfer', time.time() - t, flush=True)
def spec(mod):
    r.power_spectra_from_transfer(cl.splined_power(mod), silent=True)
    return r.get_cmb_power_spectra(lmax=2600, CMB_unit='muK', raw_cl=True)['lensed_scalar'][:, [0, 1, 3]]
f0 = spec(lambda x: 0*x); res = {'fid': f0, 'points': []}
for i, arg in enumerate(sys.argv[2:]):
    s, t0, a, eps = map(float, arg.split(','))
    def D(x):
        o = np.zeros_like(x)
        for n, L in cl.PP:
            if s*np.log(n) <= cl.WMAX: o += -2*L*n**(-0.5 - a)*np.cos((s*x + t0)*np.log(n))
        return o
    res[f'd_{i}'] = spec(lambda x: eps*D(x)) - f0; res['points'].append([s, t0, a, eps]); print(arg, time.time() - t, flush=True)
res['points'] = np.array(res['points']); np.savez(out, **res)
