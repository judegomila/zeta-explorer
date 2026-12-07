"""Step 4. Matched-filter scan of the comb TEMPLATE (no physical derivation) over (s, t0, a) on one dataset, with Gaussian
simulations drawn from the covariance (whitened space) for the look-elsewhere correction, the single-tone scan, and the
comb-specificity statistics D1 (comb minus tone at its own fundamental) and D2 (best comb minus best tone anywhere).
usage: 03_scan.py <dataset> <which> <response.npz> <nsim> <seed> <outprefix>     dataset in planck|act|spt|hm|actspt|all"""
import sys, json, time, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
dsn, which, rfile, NS, SEED, outp = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
fid, der = pk.load_derivs(); resp = pk.Response(rfile, lmax=fid.shape[0] - 1)
def get(n):
    if n == 'planck': return pk.planck_lite(resp.L, fid, der, which)
    if n == 'act': return pk.act_dr6_lite(resp.L, fid, der, which)
    if n == 'spt': return pk.spt3g_d1_lite(resp.L, fid, der, which)
    if n == 'hm': return pk.hm_cross_tt(resp.L, fid, der)
    if n == 'actspt': return pk.Joint([get('act'), get('spt')])
    if n == 'all': return pk.Joint([get('planck'), get('act'), get('spt')])
ds = get(dsn); rng = np.random.default_rng(SEED); Y = rng.standard_normal((ds.N, NS)).astype(np.float32)
log = open(outp + '.log', 'w'); t = time.time()
print(f'{ds.name}: N={ds.N} chi2 raw={ds.chi2_raw:.2f} chi2 after nuisance projection={ds.chi2_proj:.2f} dof={ds.dof}', file=log, flush=True)
R = pk.scan(ds, resp, Y, log=log)
WS = np.arange(3.0, 100.0001, 0.05); tone, tsim = pk.tone_scan(ds, resp, WS, Y)
S = R['sims']['null']; simmax = S['zmax_a'].max(0); obs = abs(R['best']['z'])
it = int(np.argmax(tone[:, 0])); d2 = obs**2 - tone[it, 0]; d2s = simmax.astype(float)**2 - tsim.max(0)
d1 = R['best_d1']['d1']
pv = lambda arr, x: float((np.sum(arr >= x) + 1)/(len(arr) + 1))
q = lambda arr: [float(v) for v in np.quantile(arr, [0.05, 0.5, 0.95, 0.9973])]
res = dict(dataset=ds.name, N=ds.N, chi2_raw=ds.chi2_raw, chi2_proj=ds.chi2_proj, dof=ds.dof, nsim=NS, seed=SEED, response=rfile,
           grid=dict(s=[float(pk.S_GRID[0]), float(pk.S_GRID[-1]), 0.1, len(pk.S_GRID)], t0=[0, 100, 0.025, len(pk.T0_GRID)], a=list(pk.A_GRID), wmax=cl.WMAX),
           best=R['best'], p_global_maxabsz=pv(simmax, obs), null_maxabsz_q_5_50_95_9973=q(simmax),
           p_global_per_a={str(a): pv(S['zmax_a'][ia], float(np.abs(R['zmax'][ia]).max())) for ia, a in enumerate(pk.A_GRID)},
           maxabsz_per_a={str(a): float(np.abs(R['zmax'][ia]).max()) for ia, a in enumerate(pk.A_GRID)},
           tone_best=dict(omega=float(WS[it]), dchi2=float(tone[it, 0]), amp=float(tone[it, 1]), phase=float(tone[it, 2])),
           p_global_tone=pv(tsim.max(0), tone[it, 0]), null_tone_dchi2_q=q(tsim.max(0)),
           D1=dict(value=float(d1), at=R['best_d1'], p=pv(S['d1'], d1), null_q=q(S['d1'])),
           D2=dict(value=float(d2), p=pv(d2s, d2), null_q=q(d2s)),
           mean_z2_grid_data=float(R['z2mean'].mean()), time_s=time.time() - t)
json.dump(res, open(outp + '.json', 'w'), indent=1)
np.savez(outp + '.npz', zmax=R['zmax'], t0best=R['t0best'], epsbest=R['epsbest'], sigbest=R['sigbest'], sigmed=R['sigmed'], lim95=R['lim95'], limmed=R['limmed'], limmax=R['limmax'], sigmax=R['sigmax'],
         tone_dchi2_fund=R['tone_dchi2'], nteeth=R['nteeth'], d1map=R['d1'], s_grid=pk.S_GRID, a_grid=np.array(pk.A_GRID),
         sim_zmax_a=S['zmax_a'], sim_zmax_s_q=np.quantile(S['zmax_s'], [0.5, 0.95, 0.9973], axis=1), sim_d1=S['d1'], sim_arg=S['arg'], sim_d2=d2s,
         tone_ws=WS, tone=tone, tone_sim_max=tsim.max(0), tone_sim_q=np.quantile(tsim, [0.5, 0.95, 0.9973], axis=1))
print(json.dumps(res, indent=1), file=log, flush=True)
