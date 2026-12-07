"""POST HOC: block-by-block residuals. The registered error (scatter of 20 block variances) contains the deterministic drift of
exp(-2aL) across the window; here each block is compared with the prediction evaluated with that block's own <exp(-2aL)>."""
import sys, json, numpy as np
from scipy.stats import chi2
d = sys.argv[1]; pr = {r['a']: r for r in json.load(open(d+'/predict.json'))['rows']}; cs = {r['a']: r for r in json.load(open(d+'/posthoc_cs.json'))['rows']}
out = []
for a in (0.05, 0.1, 0.25, 0.5, 1.0):
    J = json.load(open(d+'/m_a%g.json' % a))['blocks'] if a != 1.0 else json.load(open(d+'/m_a1.0.json'))['blocks']
    n = np.array([b['n'] for b in J], float); m2 = np.array([b['s2'] for b in J])/n; e = np.array([b['sum_exp_m2aL'] for b in J])/n
    row = {'a': a, 'block_sd_raw': float(m2.std(ddof=1)), 'se_raw': float(m2.std(ddof=1)/np.sqrt(20))}
    for name, coef in (('registered', 1/(2*a*a)), ('cs', cs[a]['plateau_coef_cs'] if a in cs else None)):
        if coef is None: continue
        r = m2 - (pr[a]['fourV'] - e*coef); se = r.std(ddof=1)/np.sqrt(20)
        row[name] = {'mean_resid': float(r.mean()), 'se_detrended': float(se), 'sigma': float(r.mean()/se), 'rel': float(r.mean()/pr[a]['var_pred']),
                     'slope_vs_block_per_se': float(np.polyfit(np.arange(20), r, 1)[0]/(r.std(ddof=1)/np.sqrt(20*33.25)))}
    # coefficient fitted from the data (one number per a): least squares of (4V - m2_b) on e_b through the origin
    cfit = float(np.sum((pr[a]['fourV']-m2)*e)/np.sum(e*e)); res = (pr[a]['fourV']-m2) - cfit*e
    row['coef_fit'] = cfit; row['coef_fit_err'] = float(np.sqrt(np.sum(res**2)/19/np.sum(e*e)))
    out.append(row); print(json.dumps(row))
json.dump(out, open(d+'/posthoc_detrend.json', 'w'), indent=1)
