"""Sensitivities for PREREG.md. Uses ONLY covariances, windows and the template (no data residual of any second dataset is
computed into the output: only sigma_eps = (m^T P m)^(-1/2)). usage: 07_prereg_sens.py resp_planck resp_wide out.json  s,t0,a,eps,label ..."""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
fid, der = pk.load_derivs(); RP = pk.Response(sys.argv[1]); RW = pk.Response(sys.argv[2], lmax=fid.shape[0] - 1)
sig = lambda d, R, s, t0, a: float(1/np.linalg.norm(pk.point(d, R, s, t0, a)[1]))
P = {w: pk.planck_lite(RP.L, fid, der, w) for w in ('TTTEEE', 'TT', 'TEEE')}
X = {}
for w in ('TTTEEE', 'TEEE', 'TT'):
    X['ACT_' + w] = pk.act_dr6_lite(RW.L, fid, der, w); X['SPT_' + w] = pk.spt3g_d1_lite(RW.L, fid, der, w)
X['HM_TT'] = pk.hm_cross_tt(RW.L, fid, der); dtt1500 = None
out = {'n_bands': {k: int(v.N) for k, v in X.items()}, 'points': []}
for arg in sys.argv[4:]:
    s, t0, a, eps, lab = arg.split(','); s, t0, a, eps = float(s), float(t0), float(a), float(eps)
    r = dict(label=lab, s=s, t0=t0, a=a, eps=eps)
    sJ, sT, sPp = (sig(P[w], RP, s, t0, a) for w in ('TTTEEE', 'TT', 'TEEE'))
    r.update(sigma_planck_joint=sJ, sigma_planck_TT=sT, sigma_planck_pol=sPp, sigma_pol_given_TT=(sJ**-2 - sT**-2)**-0.5, sigma_TT_given_pol=(sJ**-2 - sPp**-2)**-0.5)
    for k, d in X.items(): r['sigma_' + k] = sig(d, RW, s, t0, a)
    r['sigma_ACT+SPT_TTTEEE'] = (r['sigma_ACT_TTTEEE']**-2 + r['sigma_SPT_TTTEEE']**-2)**-0.5
    r['sigma_ACT+SPT_TEEE'] = (r['sigma_ACT_TEEE']**-2 + r['sigma_SPT_TEEE']**-2)**-0.5
    r['expected_z'] = {k[6:]: abs(eps)/v for k, v in r.items() if k.startswith('sigma_')}
    out['points'].append(r); print(json.dumps(r, indent=1))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
