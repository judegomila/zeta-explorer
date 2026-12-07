"""Steps 4b (calibration of the comb-specificity statistics on injected single tones and combs) and 6 (injection and recovery
with exact CAMB comb spectra). Planck TTTEEE. usage: 06_injection.py resp_planck exact_comb.npz scan_planck_TTTEEE.json nsim seed outprefix"""
import sys, json, time, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
rfile, exf, sj, NS, SEED, outp = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
fid, der = pk.load_derivs(); resp = pk.Response(rfile); ds = pk.planck_lite(resp.L, fid, der, 'TTTEEE')
rng = np.random.default_rng(SEED); Y = rng.standard_normal((ds.N, NS)).astype(np.float32); log = open(outp + '.log', 'w')
tb = sj['tone_best']; w0 = tb['omega']; sig_tone = 1/np.linalg.norm(pk.tone_vec(ds, resp, w0, 1.0, tb['phase']))
s0 = w0/np.log(2); J = sj['best']
sets, meta = {}, {}
def add(name, v, n, **m): sets[name] = (v, slice(0, n)); meta[name] = dict(m, n=n, injected_snr=float(np.linalg.norm(v)))
add('tone_data_size', pk.tone_vec(ds, resp, w0, tb['amp'], tb['phase']), NS, kind='tone', omega=w0, amp=tb['amp'])
add('tone_6sigma', pk.tone_vec(ds, resp, w0, 6*sig_tone, tb['phase']), NS, kind='tone', omega=w0, amp=6*sig_tone)
pc, mc = pk.point(ds, resp, s0, 30.0, 0.25); add('comb_6sigma', 6*pc['sigma']*mc, NS, kind='comb', s=s0, t0=30.0, a=0.25, eps=6*pc['sigma'])
pj, mj = pk.point(ds, resp, J['s'], J['t0'], J['a']); add('comb_at_J_data_size', J['eps']*mj, NS, kind='comb', s=J['s'], t0=J['t0'], a=J['a'], eps=J['eps'])
ex = np.load(exf); NE = min(500, NS); lin = []
for i, (s, t0, a, eps) in enumerate(ex['points']):
    v = ds.tmpl(ex[f'd_{i}'][None])[:, 0]; p_, m_ = pk.point(ds, resp, s, t0, a)
    add(f'exact_{i}', v, NE, kind='exact CAMB comb', s=float(s), t0=float(t0), a=float(a), eps=float(eps))
    e_hat = (m_ @ (Y[:, :NE].astype(float) + v[:, None]))*p_['sigma']**2
    meta[f'exact_{i}'].update(sigma=p_['sigma'], eps_hat_noiseless=float((m_ @ v)*p_['sigma']**2), eps_hat_mean=float(e_hat.mean()), eps_hat_sd=float(e_hat.std()),
                              bias_in_sigma_of_mean=float((e_hat.mean() - eps)/(p_['sigma']/np.sqrt(NE))), rel_vec_diff_exact_vs_linear=float(np.linalg.norm(v - eps*m_)/np.linalg.norm(eps*m_)),
                              cos_exact_linear=float(v @ m_/np.linalg.norm(v)/np.linalg.norm(m_)))
R = pk.scan(ds, resp, Y, inj=sets, log=log, want_limits=False)
WS = np.arange(3.0, 100.0001, 0.05); out = {}
_, t_null = pk.tone_scan(ds, resp, WS, Y); S = R['sims']
zn = S['null']['zmax_a'].max(0); d2n = zn.astype(float)**2 - t_null.max(0); d1n = S['null']['d1']
thr = dict(z95=float(np.quantile(zn, 0.95)), d1_95=float(np.quantile(d1n, 0.95)), d2_95=float(np.quantile(d2n, 0.95)), tone95=float(np.quantile(t_null.max(0), 0.95)))
q = lambda x: [float(v) for v in np.quantile(x, [0.05, 0.5, 0.95])]
out['null'] = dict(n=NS, maxabsz_q=q(zn), D1_q=q(d1n), D2_q=q(d2n), tone_q=q(t_null.max(0)), thresholds_95=thr)
arrs = dict(null_z=zn, null_d1=d1n, null_d2=d2n, null_tone=t_null.max(0))
for k, (v, sl) in sets.items():
    _, ts = pk.tone_scan(ds, resp, WS, Y[:, sl] + v[:, None].astype(np.float32)); z = S[k]['zmax_a'].max(0); d2 = z.astype(float)**2 - ts.max(0); d1 = S[k]['d1']
    o = dict(meta[k], maxabsz_q=q(z), D1_q=q(d1), D2_q=q(d2), tone_q=q(ts.max(0)), frac_z_above_null95=float(np.mean(z > thr['z95'])), frac_tone_above_null95=float(np.mean(ts.max(0) > thr['tone95'])),
             frac_D1_above_null95=float(np.mean(d1 > thr['d1_95'])), frac_D2_above_null95=float(np.mean(d2 > thr['d2_95'])))
    if 's' in meta[k]:
        arg = S[k]['arg']; o.update(frac_s_within_0p3=float(np.mean(np.abs(arg[0] - meta[k]['s']) < 0.3)), frac_a_within_0p25=float(np.mean(np.abs(arg[2] - meta[k]['a']) <= 0.25)),
                                    recovered_s_q=q(arg[0]), recovered_a_mean=float(arg[2].mean()))
    out[k] = o; arrs[k + '_z'] = z; arrs[k + '_d1'] = d1; arrs[k + '_d2'] = d2
json.dump(out, open(outp + '.json', 'w'), indent=1); np.savez(outp + '.npz', **arrs)
for k, v in out.items(): print(k, json.dumps(v), file=log, flush=True)
