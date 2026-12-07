"""POST HOC (not in PREREG.md): anatomy of the polarisation fluctuation P and of J; single-tone limits for the comparison with
published log-oscillation limits; sensitivity table against the first look. usage: 09_posthoc.py resp_planck resp_hybrid out.json"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
fid, der = pk.load_derivs(); RP = pk.Response(sys.argv[1]); RW = pk.Response(sys.argv[2], lmax=fid.shape[0] - 1); out = {}
PTS = {'T': (15.328085122666852, 72.2, 0.0), 'P': (17.228085122666844, 41.425, 0.125), 'J': (16.028085122666848, 40.8, 0.375)}
P = {w: pk.planck_lite(RP.L, fid, der, w) for w in ('TTTEEE', 'TT', 'TEEE', 'TE', 'EE')}
full = P['TTTEEE']
def sub(name, sel, nuis_pol=True):
    nt = list(der) + [fid] + ([pk.blockmask(fid, [2]), pk.blockmask(fid, [1])] if nuis_pol else [])
    return pk.Dataset(name, full.X_full[sel], full.cov_full[np.ix_(sel, sel)], full.M_full[sel], fid, nt)
bv = np.loadtxt(pk.ROOT + '/data/pliklite_dl/cl_cmb_plik_v22.dat')[:, 0]; idx = np.arange(613)
cuts = {'TE+EE l<800': idx[(idx >= 215) & (bv < 800)], 'TE+EE l>=800': idx[(idx >= 215) & (bv >= 800)], 'TE+EE l<400': idx[(idx >= 215) & (bv < 400)], 'TE+EE 400<=l<800': idx[(idx >= 215) & (bv >= 400) & (bv < 800)]}
for lab, (s, t0, a) in PTS.items():
    r = {w: pk.point(P[w], RP, s, t0, a)[0] for w in P}
    for k, sel in cuts.items(): r[k] = pk.point(sub(k, sel), RP, s, t0, a)[0]
    out['anatomy_' + lab] = r; print(lab, {k: (round(v['eps'], 5), round(v['sigma'], 5), round(v['z'], 2)) for k, v in r.items()})
# residual and template at P for the figure (binned, in units of sigma_diag)
s, t0, a = PTS['P']; ns, Ls, _ = pk.basis(full, RP, s); R = RP(s*np.log(ns)); c = 2*Ls*ns**(-0.5 - a)
dC = np.real(np.sum((-c*np.exp(1j*t0*np.log(ns)))[:, None, None]*R, 0))            # response per unit eps, theory space
mraw = full.M_full @ dC.T.reshape(-1); res = full.X_full - full.M_full @ fid[:RP.L].T.reshape(-1); sd = np.sqrt(np.diag(full.cov_full))
np.savez(sys.argv[3].replace('.json', '_P_fig.npz'), bval=bv, resid=res, sd=sd, tmpl=mraw, eps_pol=-0.01582874, dC=dC, fid=fid[:RP.L])
# single-tone limits per frequency
ws = np.arange(3.0, 100.01, 0.25); X = {'Planck': full, 'Planck+ACT+SPT': pk.Joint([pk.planck_lite(RW.L, fid, der, 'TTTEEE'), pk.act_dr6_lite(RW.L, fid, der), pk.spt3g_d1_lite(RW.L, fid, der)]),
                                        'ACT+SPT': pk.Joint([pk.act_dr6_lite(RW.L, fid, der), pk.spt3g_d1_lite(RW.L, fid, der)])}
tl = {'omega': ws.tolist()}
for k, d in X.items():
    resp = RP if k == 'Planck' else RW; t, _ = pk.tone_scan(d, resp, ws); Rb = d.tmpl(resp(ws)); sA = 1/np.sqrt(0.5*np.sum(np.abs(Rb)**2, 0))
    ul = t[:, 1] + 1.645*sA; tl[k] = dict(sigma_A=sA.tolist(), A_hat=t[:, 1].tolist(), UL95=ul.tolist())
    for lo, hi in ((3, 10), (10, 30), (30, 60), (60, 100), (3, 100)):
        m = (ws >= lo) & (ws <= hi); print(k, f'omega {lo}-{hi}: median 95% UL on A_log {np.median(ul[m]):.4f}, max {ul[m].max():.4f}, median 2 sigma {np.median(2*sA[m]):.4f}')
out['tone_limits'] = tl
json.dump(out, open(sys.argv[3], 'w'), indent=1)
