"""Spectral statistics of the ENDF/B-VIII.0 U-238+n s-wave sequence. Usage: stats_u238.py csv out.json"""
import sys, json, math
import numpy as np
from scipy import stats, optimize, special
rows = [l.strip().split(',') for l in open(sys.argv[1]) if not l.startswith('#')][1:]
E = np.array([float(r[0]) for r in rows]); L = np.array([int(r[1]) for r in rows])
Gn = np.array([float(r[3]) for r in rows]); Gg = np.array([float(r[4]) for r in rows])
J = np.array([float(r[2]) for r in rows])
out = {}
s_all = np.sort(E[(L == 0)]); out['n_swave_total'] = int(len(s_all))
out['n_swave_negative'] = int((s_all < 0).sum()); out['n_swave_above_20keV'] = int((s_all > 2e4).sum())
out['n_pwave_total'] = int((L == 1).sum())
out['first_swave_eV'] = [float(x) for x in s_all[s_all > 0][:6]]
def delta3(x, Lw):
    """mean Dyson-Mehta Delta_3(L) on unfolded levels x (unit mean spacing), overlapping windows step L/4"""
    vals = []; a = x[0]
    while a + Lw <= x[-1]:
        xi = x[(x >= a) & (x < a + Lw)] - (a + Lw / 2.0); n = len(xi)
        if n > 0:
            i = np.arange(1, n + 1)
            d = n*n/16.0 - (xi.sum()**2)/Lw**2 + 1.5*n*(xi**2).sum()/Lw**2 - 3.0*((xi**2).sum()**2)/Lw**4 + ((n - 2*i + 1)*xi).sum()/Lw
        else: d = 0.0
        vals.append(d); a += Lw/4.0
    return float(np.mean(vals)), len(vals)
g = 0.5772156649
d3_goe = lambda Lw: (math.log(2*math.pi*Lw) + g - 1.25 - math.pi**2/8)/math.pi**2
d3_gue = lambda Lw: (math.log(2*math.pi*Lw) + g - 1.25)/(2*math.pi**2)
wig_cdf = lambda s: 1 - np.exp(-math.pi*s**2/4)
gue_pdf = lambda s: 32/math.pi**2*s**2*np.exp(-4*s**2/math.pi)
def gue_cdf(s):
    s = np.asarray(s, float); return special.erf(2*s/math.sqrt(math.pi)) - 4*s/math.pi*np.exp(-4*s**2/math.pi)
res = {}
for Emax in (500., 1000., 2500., 5000., 10000., 20000.):
    m = (L == 0) & (E > 0) & (E <= Emax); e = np.sort(E[m]); n = len(e)
    gn0 = (Gn[m]/np.sqrt(E[m]))[np.argsort(E[m])]
    r = {'N': n, 'D0_raw_eV': float((e[-1] - e[0])/(n - 1))}
    # staircase fits
    idx = np.arange(1, n + 1)
    p1 = np.polyfit(e, idx, 1); r['D0_linfit_eV'] = float(1/p1[0])
    p2 = np.polyfit(e, idx, 2); r['staircase_quadratic_coeff_rel'] = float(p2[0]*Emax/p2[1])
    x = np.polyval(p1, e)            # unfolded with linear staircase
    s = np.diff(x); s = s/s.mean()
    r['spacing_var'] = float(s.var()); r['frac_s_lt_0.25'] = float((s < 0.25).mean())
    r['KS_wigner_GOE'] = [float(v) for v in stats.kstest(s, wig_cdf)]
    r['KS_wigner_GUE'] = [float(v) for v in stats.kstest(s, gue_cdf)]
    r['KS_poisson'] = [float(v) for v in stats.kstest(s, 'expon')]
    r['adjacent_spacing_corr'] = float(np.corrcoef(s[:-1], s[1:])[0, 1])
    rat = np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:]); r['mean_ratio_r'] = float(rat.mean())
    r['delta3'] = {}
    for Lw in (10, 20, 40, 80):
        if n > 3*Lw:
            d, nw = delta3(x, float(Lw)); r['delta3'][str(Lw)] = {'data': d, 'windows': nw, 'GOE': d3_goe(Lw), 'GUE': d3_gue(Lw), 'Poisson': Lw/15.0}
    # widths
    xw = gn0/gn0.mean()
    r['mean_gn0_meV'] = float(1e3*gn0.mean()); r['S0_1e-4'] = float(1e4*gn0.sum()/(e[-1]-e[0]+ (e[-1]-e[0])/(n-1)))
    nll = lambda nu: -np.sum(stats.gamma.logpdf(xw, a=nu/2, scale=2/nu))
    o = optimize.minimize_scalar(nll, bounds=(0.2, 5), method='bounded'); r['PT_nu_ML'] = float(o.x)
    r['KS_PorterThomas_nu1'] = [float(v) for v in stats.kstest(xw, lambda t: stats.chi2.cdf(t, 1))]
    r['frac_width_lt_0.01mean'] = float((xw < 0.01).mean()); r['PT_expected_frac_lt_0.01'] = float(stats.chi2.cdf(0.01, 1))
    r['frac_width_lt_0.1mean'] = float((xw < 0.1).mean()); r['PT_expected_frac_lt_0.1'] = float(stats.chi2.cdf(0.1, 1))
    r['mean_Gamma_gamma_meV'] = float(1e3*Gg[m].mean()); r['std_Gamma_gamma_meV'] = float(1e3*Gg[m].std())
    r['n_pwave_in_window'] = int(((L == 1) & (E > 0) & (E <= Emax)).sum())
    res[str(int(Emax))] = r
out['windows'] = res
out['reference'] = {'wigner_GOE_spacing_var': 4/math.pi - 1, 'GUE_surmise_spacing_var': 3*math.pi/8 - 1, 'poisson_var': 1.0,
                    'mean_r_GOE': 0.5307, 'mean_r_GUE': 0.5996, 'mean_r_Poisson': 0.3863, 'adjacent_corr_GOE': -0.27}
# local density in 1 keV bins (missing-level diagnostic)
e = np.sort(E[(L == 0) & (E > 0) & (E <= 2e4)])
out['swave_counts_per_keV_bin'] = [int(((e > 1000*k) & (e <= 1000*(k+1))).sum()) for k in range(20)]
ep = np.sort(E[(L == 1) & (E > 0) & (E <= 2e4)])
out['pwave_counts_per_keV_bin'] = [int(((ep > 1000*k) & (ep <= 1000*(k+1))).sum()) for k in range(20)]
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(json.dumps(out, indent=1))
