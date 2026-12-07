"""POST HOC corrected prediction (chosen after seeing the data; formula from the literature, no free parameter):
pair-correlation formula of Bogomolny-Keating / Conrey-Snaith (ratios conjecture) integrated against the Lorentzian gives
  Var tau_a = 4V(a) + 2 <exp(-2aL)> zeta(1-2a) zeta(1+2a) A(2a),   A(e) = prod_p [1 - (1-p^-e)^2/(p-1)^2],
which replaces the registered plateau coefficient 1/(2a^2) by -2 zeta(1-2a) zeta(1+2a) A(2a)."""
import sys, json, numpy as np, mpmath as mp
d = sys.argv[1]; pred = json.load(open(d+'/predict.json')); an = json.load(open(d+'/analysis.json'))
N = 20_000_000; s = np.ones(N+1, bool); s[:2] = False
for i in range(2, int(N**.5)+1):
    if s[i]: s[i*i::i] = False
p = np.nonzero(s)[0].astype(float); out = []
for r in pred['rows']:
    a = r['a']
    if a >= 0.5: continue
    e = 2*a; Aprod = float(np.exp(np.sum(np.log1p(-(1-p**-e)**2/(p-1)**2))))
    zz = float(mp.zeta(1-e)*mp.zeta(1+e)); coef = -2*zz*Aprod
    var_cs = r['fourV'] - r['mean_exp_m2aL']*coef
    m = an['m_a%s' % (('%g' % a))]
    out.append({'a': a, 'zeta_product': zz, 'A': Aprod, 'plateau_coef_registered': 1/(2*a*a), 'plateau_coef_cs': coef, 'var_registered': r['var_pred'],
                'var_cs': var_cs, 'measured': m['var0'], 'err': m['var0_err'], 'dev_registered_sigma': (m['var0']-r['var_pred'])/m['var0_err'],
                'dev_cs_sigma': (m['var0']-var_cs)/m['var0_err'], 'dev_cs_rel': m['var0']/var_cs-1})
    print(out[-1])
chi_reg = sum(o['dev_registered_sigma']**2 for o in out); chi_cs = sum(o['dev_cs_sigma']**2 for o in out)
from scipy.stats import chi2
res = {'rows': out, 'chi2_registered_3rows': chi_reg, 'p_registered': float(chi2.sf(chi_reg, 3)), 'chi2_cs_3rows': chi_cs, 'p_cs': float(chi2.sf(chi_cs, 3))}
print(res['chi2_registered_3rows'], res['p_registered'], res['chi2_cs_3rows'], res['p_cs'])
json.dump(res, open(d+'/posthoc_cs.json', 'w'), indent=1)
