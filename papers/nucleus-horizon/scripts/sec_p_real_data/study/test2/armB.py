"""Pre-registration 2, Arm B, run as written. usage: armB.py file.mat D_f_GHz label out.json out.npz
tau(f) = -(1/2pi) d arg det S/df (ns, f in GHz), raw finite differences. Gates G1..G4, statistic, fraction tau<0.
Post hoc block (labelled): smoothed extrema counts."""
import sys, json, numpy as np, scipy.io as sio
from scipy.ndimage import gaussian_filter1d
fn, Df, label, outj, outz = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
m = sio.loadmat(fn); f = m['freq'].ravel(); d = m['detS']; df = f[1]-f[0]; span = f[-1]-f[0]
cols = np.arange(0, d.shape[1], 30); NQ = 4
def tau_of(z): return -np.angle(z[1:]*np.conj(z[:-1]))/(2*np.pi*df)
def n_ext(y):
    mx = int(np.sum((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]))); mn = int(np.sum((y[1:-1] < y[:-2]) & (y[1:-1] <= y[2:])))
    return mx, mn
T = np.array([tau_of(d[:, c]) for c in cols])          # (ncol, nf-1)
sign = 1.0 if T.mean() >= 0 else -1.0; T *= sign
res = {'file': fn.split('/')[-1], 'label': label, 'freq_GHz': [float(f[0]), float(f[-1])], 'step_kHz': df*1e6, 'columns_used': cols.tolist(),
       'D_f_MHz': Df*1e3, 'levels_in_band_per_column': span/Df, 'sign_applied': sign}
# ---- G1
mean, rms = T.mean(), T.std()
percol = [(float(t.mean()), float(t.std())) for t in T]
res['G1'] = {'mean_tau_ns': float(mean), 'rms_tau_ns': float(rms), 'ratio_abs_mean_over_rms': float(abs(mean)/rms), 'threshold': 0.2,
             'pass': bool(abs(mean)/rms < 0.2), 'per_column_ratio_min_max': [float(min(abs(a)/b for a, b in percol)), float(max(abs(a)/b for a, b in percol))],
             'mean_tau_times_D_f': float(mean*Df), 'median_tau_ns': float(np.median(T)),
             'robust_ratio_median_over_halfIQR(post hoc)': float(abs(np.median(T))/(0.5*np.subtract(*np.percentile(T, [75, 25]))))}
res['fraction_tau_negative'] = {'pooled': float((T < 0).mean()), 'per_column_min_max': [float((T < 0).mean(1).min()), float((T < 0).mean(1).max())]}
# ---- G2
P = np.zeros(len(f))
for c in cols:
    z = d[:, c]; P += np.abs(np.fft.ifft(z - z.mean()))**2
P /= len(cols); t = np.fft.fftfreq(len(f), df); pos = t > 0; tp, Pp = t[pos], P[pos]
ipk = int(np.argmax(Pp)); Ppk = Pp[ipk]
i1 = ipk + int(np.argmax(Pp[ipk:] < Ppk/2)); i2 = ipk + int(np.argmax(Pp[ipk:] < Ppk/20))
floor = float(np.median(Pp[int(0.75*len(Pp)):]))
def slope(a, b):
    if b - a < 2: return float('nan')
    return float(-np.polyfit(tp[a:b+1], np.log(Pp[a:b+1]), 1)[0])
g = slope(i1, i2); mid = (i1+i2)//2; g_a, g_b = slope(i1, mid), slope(mid, i2)
# wider-range slopes for information: two decades and three decades
i3 = ipk + int(np.argmax(Pp[ipk:] < Ppk/200)); i4 = ipk + int(np.argmax(Pp[ipk:] < Ppk/2000))
okG2 = bool(np.isfinite(g_a) and np.isfinite(g_b) and abs(g_a-g_b)/max(g_a, g_b) <= 0.25 and Pp[i2] >= 3*floor)
g_written = g
# POST HOC fallback/companion fit (the first-crossing window of the operationalisation is fragile on a jagged P(t)):
# straight line to ln P from t_pk to the LAST time with P > P_pk/1000 (three decades), halves compared.
j2 = int(np.nonzero(Pp > Ppk/1000)[0].max()); jm = (ipk+j2)//2
g_ph = slope(ipk, j2); g_ph_a, g_ph_b = slope(ipk, jm), slope(jm, j2)
rms_ph = float(np.std(np.log(Pp[ipk:j2+1]) - np.polyval(np.polyfit(tp[ipk:j2+1], np.log(Pp[ipk:j2+1]), 1), tp[ipk:j2+1])))
gamma_source = 'as operationalised' if okG2 else 'POST HOC three-decade envelope fit'
if not okG2: g = g_ph
Gam_f = g/(2*np.pi)                                    # GHz
res['G2'] = {'t_peak_ns': float(tp[ipk]), 'P_peak': float(Ppk), 'window_ns': [float(tp[i1]), float(tp[i2])], 'points_in_window': int(i2-i1+1),
             'rate_per_ns': g_written, 'rate_first_half': g_a, 'rate_second_half': g_b, 'halves_rel_diff': float(abs(g_a-g_b)/max(g_a, g_b)) if np.isfinite(g_a*g_b) else None,
             'noise_floor': floor, 'P_end_over_floor': float(Pp[i2]/floor), 'rate_second_decade': slope(i2, i3), 'rate_third_decade': slope(i3, i4),
             'pass': okG2, 'Gamma_source_used_downstream': gamma_source, 'Gamma_f_MHz_used': Gam_f*1e3, 'decay_time_ns_used': 1/g,
             'POST_HOC_envelope_fit': {'window_ns': [float(tp[ipk]), float(tp[j2])], 'rate_per_ns': g_ph, 'rate_first_half': g_ph_a, 'rate_second_half': g_ph_b,
                                        'rms_residual_lnP': rms_ph, 'Gamma_f_MHz': g_ph/(2*np.pi)*1e3, 'heisenberg_time_ns': 1/Df, 'decay_time_over_heisenberg_time': (1/g_ph)*Df}}
# ---- G3
kappa = Gam_f/Df
res['G3'] = {'kappa': float(kappa), 'threshold': 2.0, 'pass': bool(kappa >= 2)}
# ---- G4 and statistic, raw trace as written
q = (T.shape[1])//NQ
blocks = []
for t_ in T:
    for j in range(NQ):
        mx, mn = n_ext(t_[j*q:(j+1)*q]); blocks.append((mx, mn))
blocks = np.array(blocks); tot_ext = int(blocks.sum()); band_total = len(cols)*NQ*q*df
rate = blocks.sum(1)/2/(q*df)                          # (max+min)/2 per GHz in each block
stat_blocks = rate*Gam_f
res['G4'] = {'extrema_raw_trace': tot_ext, 'threshold': 300, 'pass': bool(tot_ext >= 300)}
res['statistic_raw_as_written'] = {'value': float(stat_blocks.mean()), 'sem_over_blocks': float(stat_blocks.std(ddof=1)/np.sqrt(len(stat_blocks))),
                                   'n_blocks': len(stat_blocks), 'prediction': 30**.5/(2*np.pi), 'consistent_band': [0.80, 1.00], 'refuted_outside': [0.70, 1.10]}
res['all_gates_pass'] = bool(res['G1']['pass'] and res['G2']['pass'] and res['G3']['pass'] and res['G4']['pass'])
# ---- POST HOC: smoothed extrema counts (Gaussian kernel, sigma in points; FWHM = 2.355 sigma) against kernel width
# (a Savitzky-Golay filter was tried first and discarded: its untapered window leaves point-to-point jitter)
ph = []
for w in (2, 4, 8, 16, 32, 64, 128, 256):
    cnt = []
    for t_ in T:
        s = gaussian_filter1d(t_, w, mode='nearest')
        for j in range(NQ):
            mx, mn = n_ext(s[j*q:(j+1)*q]); cnt.append((mx+mn)/2)
    cnt = np.array(cnt); st = cnt/(q*df)*Gam_f
    ph.append({'sigma_points': w, 'kernel_FWHM_MHz': 2.355*w*df*1e3, 'kernel_FWHM_over_Gamma_f': float(2.355*w*df/Gam_f), 'extrema_total': float(2*cnt.sum()),
               'extrema_one_kind_per_level': float(cnt.sum()/(len(cols)*NQ*q*df/Df)), 'statistic': float(st.mean()), 'sem': float(st.std(ddof=1)/np.sqrt(len(st)))})
res['POST_HOC_smoothed'] = ph
# normalised autocorrelation of tau (post hoc, information): first zero in units of Gamma_f
Tc = T - T.mean(1, keepdims=True); nlag = int(min(6*Gam_f/df, T.shape[1]//4)); ac = np.zeros(nlag)
for t_ in Tc:
    F = np.fft.rfft(t_, 2*len(t_)); a = np.fft.irfft(np.abs(F)**2)[:nlag]; ac += a/a[0]
ac /= len(Tc); zc = np.nonzero(ac < 0)[0]
res['POST_HOC_autocorrelation'] = {'first_zero_MHz': float(zc[0]*df*1e3) if len(zc) else None, 'first_zero_over_Gamma_f': float(zc[0]*df/Gam_f) if len(zc) else None,
                                   'min_value': float(ac.min()), 'argmin_over_Gamma_f': float(np.argmin(ac)*df/Gam_f)}
json.dump(res, open(outj, 'w'), indent=1); print(json.dumps(res, indent=1))
o = np.argsort(t); sel = (t[o] > -150) & (t[o] < 400)
np.savez_compressed(outz, f=f[:-1][::4], tau0=T[0][::4].astype('f4'), tauM=T[len(T)//2][::4].astype('f4'), absd0=np.abs(d[:-1:4, cols[0]]).astype('f4'),
                    t=t[o][sel], P=P[o][sel], ac=ac, lag=np.arange(nlag)*df, fit=np.array([tp[i1], tp[i2], g, Ppk, Gam_f, Df]))
