#!/usr/bin/env python
"""Statistics of the reduced widths of m_a (files out/widths_a*_T*.json) and of the U-238 s-wave
reduced neutron widths (data/s05_nucleus/u238_resonances.csv). Output data/s04_coupled/widths_stats.json"""
import json, glob, os, math, csv
import numpy as np
from scipy import stats
here = os.path.dirname(os.path.abspath(__file__))
def V_pred(a, N=5_000_000):
    sieve = np.ones(N+1, bool); sieve[:2] = False
    for i in range(2, int(N**0.5)+1):
        if sieve[i]: sieve[i*i::i] = False
    p = np.nonzero(sieve)[0].astype(float); lp = np.log(p)
    s = np.sum(lp**2/(p**(1+2*a) - 1))
    tail = (math.log(N)**2/(2*a) + 2*math.log(N)/(2*a)**2 + 2/(2*a)**3)*N**(-2*a)/1.0   # int_N^inf log(x) x^{-1-2a} dx * ... (PNT: sum log^2 p f(p) ~ int log x f(x) dx)
    tail = (math.log(N)/(2*a) + 1/(2*a)**2)*N**(-2*a)
    return 0.5*(s + tail)
def describe(y):
    y = np.asarray(y); y = y/y.mean()
    k, loc, sc = stats.gamma.fit(y, floc=0)
    ks1 = stats.kstest(y, 'chi2', args=(1,))
    ac = np.corrcoef(y[:-1], y[1:])[0, 1]
    return dict(n=int(len(y)), var=float(y.var()), skew=float(stats.skew(y)), min=float(y.min()), max=float(y.max()),
                nu_eff_2_over_var=float(2/y.var()), nu_ML_gamma_fit=float(2*k), KS_D_vs_PT=float(ks1.statistic), KS_p_vs_PT=float(ks1.pvalue),
                frac_below_0p1=float((y < 0.1).mean()), lag1_autocorr=float(ac))
out = {'zeta': [], 'u238': {}, 'V_pred': {}}
for a in [0.1, 0.25, 0.5, 1.0, 2.0]: out['V_pred'][str(a)] = V_pred(a)
for f in sorted(glob.glob(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a*_T*.json'))):
    d = json.load(open(f)); P = np.array(d['poles'])
    a = d['a']; t = P[:, 0]; dG = P[:, 1]; dz = P[:, 2]; dphi = dG + dz
    wins = [(d['T0'], d['T1'])]
    if d['T0'] == 0: wins = [(0, 1000), (1000, 3000), (3000, 10000), (9000, 10000)]
    for lo, hi in wins:
        k = (t >= lo) & (t < hi)
        if k.sum() < 50: continue
        g2 = 1/dphi[k]; x = g2*dG[k]
        sp = np.diff(t[k])*0.5*(dG[k][1:] + dG[k][:-1])/math.pi
        rec = dict(a=a, T0=lo, T1=hi, mean_smooth_dphi=float(dG[k].mean()), mean_gamma2=float(g2.mean()), mean_x_gamma2_times_smooth=float(x.mean()),
                   min_dphi_at_poles=float(dphi[k].min()), Gamma_over_D=float(2*a*dG[k].mean()/math.pi),
                   pole_spacing_mean=float(sp.mean()), pole_spacing_var=float(sp.var()), pole_spacing_min=float(sp.min()),
                   var_pred_from_V=out['V_pred'][str(a)]/float(dG[k].mean())**2, **describe(x))
        if (lo, hi) == (d['T0'], d['T1']):
            rec.update(grid_var_dzeta=d['grid_var_dzeta'], grid_mean_dzeta=d['grid_mean_dzeta'], grid_min_dphi=d['grid_min_dphi'], grid_min_dphi_t=d['grid_min_dphi_t'], V_pred=out['V_pred'][str(a)])
        out['zeta'].append(rec)
rows = [r for r in csv.reader(l for l in open(os.path.join(here, '..', '..', 'data', 's05_nucleus', 'u238_resonances.csv')) if not l.startswith('#'))]
hdr = rows[0]; R = np.array([[float(v) for v in r] for r in rows[1:]])
E = R[:, 0]; l = R[:, 1]; g0 = R[:, 7]
for lo, hi in [(0, 2500), (0, 10000), (0, 20000)]:
    k = (l == 0) & (E > lo) & (E <= hi)
    o = np.argsort(E[k]); y = g0[k][o]; e = np.sort(E[k]); sp = np.diff(e); sp = sp/sp.mean()
    out['u238']['%g-%g eV' % (lo, hi)] = dict(mean_gn0_eV=float(y.mean()), D_eV=float((e[-1]-e[0])/(len(e)-1)), spacing_var=float(sp.var()), **describe(y))
# reference: exact Porter-Thomas sample of the same sizes (Monte Carlo spread of the estimators)
rng = np.random.default_rng(1); ref = {}
for n in [114, 464, 5000]:
    vs = [describe(rng.chisquare(1, n)) for _ in range(300)]
    ref[str(n)] = dict(var_mean=float(np.mean([v['var'] for v in vs])), var_sd=float(np.std([v['var'] for v in vs])), nuML_mean=float(np.mean([v['nu_ML_gamma_fit'] for v in vs])), nuML_sd=float(np.std([v['nu_ML_gamma_fit'] for v in vs])))
out['porter_thomas_reference'] = ref
json.dump(out, open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_stats.json'), 'w'), indent=1)
print('V_pred', out['V_pred'])
print('%5s %9s %6s %7s %7s %8s %8s %8s %8s %7s %7s %7s %7s' % ('a', 'T0', 'n', 'phis', 'G/D', 'var(x)', 'predV', 'nuML', 'KS_D', 'min', 'max', 'spvar', 'ac1'))
for r in sorted(out['zeta'], key=lambda r: (r['a'], r['T0'], r['T1'])):
    print('%5g %9.3g %6d %7.3f %7.3f %8.5f %8.5f %8.1f %8.3f %7.3f %7.3f %7.4f %7.3f' % (r['a'], r['T0'], r['n'], r['mean_smooth_dphi'], r['Gamma_over_D'], r['var'], r['var_pred_from_V'], r['nu_ML_gamma_fit'], r['KS_D_vs_PT'], r['min'], r['max'], r['pole_spacing_var'], r['lag1_autocorr']), ('gridvar %.4f' % r['grid_var_dzeta']) if 'grid_var_dzeta' in r else '')
for k, v in out['u238'].items(): print(k, json.dumps(v))
print(json.dumps(ref))
