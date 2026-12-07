"""POST HOC (after the gates were evaluated): per-column extrema counts on the Gaussian-smoothed delay (sigma = 32 and 64 points),
column-to-column correlation of the smoothed delay, effective number of independent columns, clustered error.
usage: posthoc.py file.mat armB_json out.json"""
import sys, json, numpy as np, scipy.io as sio
from scipy.ndimage import gaussian_filter1d
m = sio.loadmat(sys.argv[1]); r = json.load(open(sys.argv[2])); f = m['freq'].ravel(); d = m['detS']; df = f[1]-f[0]
Gam = r['G2']['Gamma_f_MHz_used']/1e3; Df = r['D_f_MHz']/1e3; cols = np.array(r['columns_used']); span = (len(f)-1)*df
g = r['G2']['POST_HOC_envelope_fit']; Gam_lo, Gam_hi = sorted((g['rate_first_half'], g['rate_second_half'])); Gam_lo /= 2*np.pi; Gam_hi /= 2*np.pi
def next_(y): return (np.sum((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])) + np.sum((y[1:-1] < y[:-2]) & (y[1:-1] <= y[2:])))/2
out = {'file': r['file'], 'Gamma_f_MHz_fit': Gam*1e3, 'Gamma_f_MHz_range_from_half_fits': [Gam_lo*1e3, Gam_hi*1e3], 'kappa_range': [Gam_lo/Df, Gam_hi/Df]}
for sg in (32, 64):
    S = np.array([gaussian_filter1d(-np.angle(d[1:, c]*np.conj(d[:-1, c]))/(2*np.pi*df), sg, mode='nearest') for c in cols])
    n = np.array([next_(s) for s in S]); Sc = S - S.mean(1, keepdims=True)
    C = np.corrcoef(Sc); lagc = [float(np.mean(np.diag(C, k))) for k in range(1, len(cols))]
    # effective number of independent columns: n_eff = N / (1 + 2 sum_k (1-k/N) rho_k^2)   (rho^2: counts are quadratic-like statistics)
    N = len(cols); neff = N/(1 + 2*sum((1-k/N)*lagc[k-1]**2 for k in range(1, N)))
    per_level = n/(span/Df); mean = per_level.mean(); sem_naive = per_level.std(ddof=1)/np.sqrt(N); sem_cl = per_level.std(ddof=1)/np.sqrt(max(neff, 1))
    out['sigma_%d' % sg] = {'extrema_one_kind_total': float(n.sum()), 'per_level_mean': float(mean), 'per_level_sd_over_columns': float(per_level.std(ddof=1)),
                            'sem_naive': float(sem_naive), 'n_eff_columns': float(neff), 'sem_clustered': float(sem_cl),
                            'column_correlation_at_separation_30_60_90_steps': lagc[:3],
                            'statistic_T': float(mean*Gam/Df), 'T_err_stat_clustered': float(sem_cl*Gam/Df),
                            'T_range_from_Gamma_fit_ambiguity': [float(mean*Gam_lo/Df), float(mean*Gam_hi/Df)]}
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps(out, indent=1))
