"""Step 5. Fixed-point replication tests of PREREG.md (no re-scan). usage: 08_replication.py resp_planck resp_hybrid out.json"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
fid, der = pk.load_derivs(); RP = pk.Response(sys.argv[1]); RW = pk.Response(sys.argv[2], lmax=fid.shape[0] - 1)
PTS = {'T': (15.328085122666852, 72.2, 0.0), 'P': (17.228085122666844, 41.425, 0.125), 'J': (16.028085122666848, 40.8, 0.375)}
FOUND = {'T': 'TT', 'P': 'TEEE', 'J': 'TTTEEE'}
P = {w: pk.planck_lite(RP.L, fid, der, w) for w in ('TTTEEE', 'TT', 'TEEE')}
# plik_lite TT restricted to l <= 1500 (for the half-mission comparison)
full = P['TT']; sel = np.where(full.bval <= 1500)[0]
tt1500 = pk.Dataset('Planck_TT_l<=1500', full.data[sel], full.cov[np.ix_(sel, sel)], full.M[sel], fid, list(der) + [fid])
X = {}
for w in ('TTTEEE', 'TEEE', 'TT'):
    X['ACT_' + w] = pk.act_dr6_lite(RW.L, fid, der, w); X['SPT_' + w] = pk.spt3g_d1_lite(RW.L, fid, der, w)
X['HM_TT'] = pk.hm_cross_tt(RW.L, fid, der)
out = {'chi2': {k: dict(N=int(d.N), chi2_raw=d.chi2_raw, chi2_after_projection=d.chi2_proj, dof=int(d.dof)) for k, d in list(X.items()) + [('Planck_TT_l<=1500', tt1500)] + [('Planck_' + k, v) for k, v in P.items()]}, 'points': {}}
def comb(a, b):
    F = a['sigma']**-2 + b['sigma']**-2; return dict(eps=(a['eps']*a['sigma']**-2 + b['eps']*b['sigma']**-2)/F, sigma=F**-0.5)
def verdict(ref, x):
    sgn = np.sign(ref['eps']); zx = sgn*x['eps']/x['sigma']; d = sgn*(ref['eps'] - x['eps'])/np.hypot(ref['sigma'], x['sigma']); ez = abs(ref['eps'])/x['sigma']
    v = 'not constraining' if ez < 2 else 'replicates' if (zx >= 2 and abs(d) <= 2) else 'does not replicate' if (zx < 2 and d > 2) else 'inconclusive'
    return dict(eps=x['eps'], sigma=x['sigma'], z_signed=float(zx), d=float(d), expected_z=float(ez), outcome=v)
for lab, (s, t0, a) in PTS.items():
    pl = {w: pk.point(P[w], RP, s, t0, a)[0] for w in P}; ref = pl[FOUND[lab]]
    r = dict(s=s, t0=t0, a=a, planck=pl, reference=ref, tests={})
    FJ, FT, FP = (pl[w]['sigma']**-2 for w in ('TTTEEE', 'TT', 'TEEE'))
    cond = {'pol_given_TT': dict(eps=(FJ*pl['TTTEEE']['eps'] - FT*pl['TT']['eps'])/(FJ - FT), sigma=(FJ - FT)**-0.5),
            'TT_given_pol': dict(eps=(FJ*pl['TTTEEE']['eps'] - FP*pl['TEEE']['eps'])/(FJ - FP), sigma=(FJ - FP)**-0.5)}
    if lab == 'T': r['tests']['(i) Planck pol given TT'] = verdict(ref, cond['pol_given_TT'])
    if lab == 'P': r['tests']['(i) Planck TT given pol'] = verdict(ref, cond['TT_given_pol'])
    r['conditional_for_record'] = cond
    x = {k: pk.point(d, RW, s, t0, a)[0] for k, d in X.items()}
    for w in ('TTTEEE', 'TEEE', 'TT'):
        x['ACT+SPT_' + w] = comb(x['ACT_' + w], x['SPT_' + w])
    for k in ('ACT_TTTEEE', 'ACT_TEEE', 'ACT_TT', 'SPT_TTTEEE', 'SPT_TEEE', 'SPT_TT', 'ACT+SPT_TTTEEE', 'ACT+SPT_TEEE', 'ACT+SPT_TT'):
        r['tests']['(ii) ' + k] = verdict(ref, x[k])
    hm = x['HM_TT']; p15 = pk.point(tt1500, RP, s, t0, a)[0]
    r['tests']['(iii) HM1xHM2 TT vs plik_lite TT l<=1500'] = dict(eps_HM=hm['eps'], sigma_HM=hm['sigma'], eps_plik_TT_1500=p15['eps'], sigma_plik_TT_1500=p15['sigma'],
        diff_over_max_sigma=float(abs(hm['eps'] - p15['eps'])/max(hm['sigma'], p15['sigma'])), outcome='consistent' if abs(hm['eps'] - p15['eps']) <= 2*max(hm['sigma'], p15['sigma']) else 'systematics flag')
    prim = '(ii) ACT+SPT_TEEE' if lab == 'P' else '(ii) ACT+SPT_TTTEEE'
    keys = [k for k in r['tests'] if k.startswith('(i)')] + [prim]; oc = [r['tests'][k]['outcome'] for k in keys]
    r['primary_tests'] = keys
    r['overall'] = 'replicated' if all(o == 'replicates' for o in oc) else 'not replicated' if any(o == 'does not replicate' for o in oc) else 'inconclusive'
    # everything combined (Planck + ACT + SPT, independent approximation), for the record
    r['all_combined'] = comb(pl['TTTEEE'], x['ACT+SPT_TTTEEE'])
    out['points'][lab] = r
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for k, v in out['chi2'].items(): print(k, v)
for lab, r in out['points'].items():
    print('\n== point', lab, r['s'], r['t0'], r['a'], '| Planck:', {w: (round(v['eps'], 5), round(v['sigma'], 5), round(v['z'], 2)) for w, v in r['planck'].items()})
    print('   conditional:', {k: (round(v['eps'], 5), round(v['sigma'], 5)) for k, v in r['conditional_for_record'].items()})
    for k, v in r['tests'].items(): print('  ', k, {kk: (round(vv, 5) if isinstance(vv, float) else vv) for kk, vv in v.items()})
    print('   OVERALL:', r['overall'], '| primary:', r['primary_tests'], '| all combined:', r['all_combined'])
