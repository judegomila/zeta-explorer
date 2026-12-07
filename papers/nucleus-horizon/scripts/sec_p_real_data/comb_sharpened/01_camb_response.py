"""Step 1. Linear response of lensed and unlensed C_l^{TT,EE,TE} to a log-oscillation of the primordial spectrum,
R(omega, l) = dC_l / d delta for P = P0 [1 + delta exp(i omega ln(k/k*))]  (real part: cos, imaginary part: sin),
from CAMB (transfer functions computed once at every l; lensing recomputed for each modulated spectrum; central
differences +-delta so the term quadratic in delta from lensing cancels). usage: 01_camb_response.py lmax_calc lmax_out w_lo w_hi dw out.npz"""
import sys, time, numpy as np, camb
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl
lmax, lout, wlo, whi, dw, out = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
ws = np.arange(wlo, whi + 1e-9, dw); D = 0.02
LSB = int(sys.argv[7]) if len(sys.argv) > 7 else 50
t = time.time(); p = cl.camb_params(lmax, lsb=LSB); r = camb.get_transfer_functions(p); print('transfer', time.time() - t, flush=True)
def spec(mod):
    r.power_spectra_from_transfer(cl.splined_power(mod), silent=True)
    c = r.get_cmb_power_spectra(lmax=lout, CMB_unit='muK', raw_cl=True)
    return c['lensed_scalar'][:, [0, 1, 3]], c['unlensed_scalar'][:, [0, 1, 3]]
f0 = spec(lambda x: 0*x)
RL = np.zeros((len(ws), lout + 1, 3), complex); RU = np.zeros_like(RL)
for i, w in enumerate(ws):
    o = [spec(lambda x, sg=sg, ph=ph: sg*D*np.cos(w*x - ph)) for sg in (1, -1) for ph in (0, np.pi/2)]
    RL[i] = (o[0][0] - o[2][0])/(2*D) + 1j*(o[1][0] - o[3][0])/(2*D)
    RU[i] = (o[0][1] - o[2][1])/(2*D) + 1j*(o[1][1] - o[3][1])/(2*D)
    if i % 20 == 0: print(i, len(ws), w, round(time.time() - t, 1), flush=True)
np.savez(out, ws=ws, RL=RL, RU=RU, fid_lensed=f0[0], fid_unlensed=f0[1], lmax_calc=lmax, delta=D, lSampleBoost=LSB)
print('done', time.time() - t)
