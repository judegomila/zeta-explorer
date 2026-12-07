"""Step 1 tables. How much of a log-oscillation / of the comb TEMPLATE survives projection, lensing and binning; error of the
first-look projection (thin shell, no acoustic transfer, no lensing); effective number of teeth as a function of s.
usage: 04_transfer_report.py <resp_planck.npz> <resp_wide.npz> <out.json>"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl, pk_lib as pk
fid, der = pk.load_derivs(); out = {}
RL = pk.Response(sys.argv[1], lensed=True); RU = pk.Response(sys.argv[1], lensed=False); RW = pk.Response(sys.argv[2], lmax=RL.L - 1)
L = RL.L; l = np.arange(L); ds = pk.planck_lite(L, fid, der, 'TTTEEE'); dtt = pk.planck_lite(L, fid, der, 'TT'); dpol = pk.planck_lite(L, fid, der, 'TEEE')
out['fid_check_rel_TT_30_2500'] = float(np.abs(RL.fid[30:2501, 0]/fid[30:2501, 0] - 1).max())
norm = np.stack([RL.fid[:, 0], RL.fid[:, 1], np.sqrt(RL.fid[:, 0]*RL.fid[:, 1])], 1)      # TE normalised by sqrt(TT EE)
normU = np.stack([RU.fid[:, 0], RU.fid[:, 1], np.sqrt(RU.fid[:, 0]*RU.fid[:, 1])], 1)
ws = np.array([1, 3, 5, 10, 15, 20, 30, 40, 50, 60, 80, 100.0]); rows = []
rng_l = {'30-500': (30, 500), '500-1200': (500, 1200), '1200-2500': (1200, 2500)}
aL, aU, aC = RL(ws), RU(ws), pk.crude_response(ws, RL.fid)
wn = lambda d, R: np.linalg.norm(d.tmpl(R), axis=0)/np.sqrt(2)         # rms over phase of the whitened norm = SNR per unit amplitude
def canon(d, Ra, Rb):   # largest canonical correlation between the 2-d (cos, sin) subspaces of two responses, whitened and nuisance-projected
    o = []
    for k in range(Ra.shape[0]):
        A = d.tmpl(Ra[k:k + 1]); B = d.tmpl(Rb[k:k + 1]); A = np.stack([A[:, 0].real, A[:, 0].imag], 1); B = np.stack([B[:, 0].real, B[:, 0].imag], 1)
        qa, _ = np.linalg.qr(A); qb, _ = np.linalg.qr(B); o.append(np.linalg.svd(qa.T @ qb, compute_uv=False))
    return np.array(o)
snL, snU, snC, snW = wn(ds, aL), wn(ds, aU), wn(ds, aC), wn(ds, RW(ws)); cc = canon(ds, aL, aC)
snTT, snPol = wn(dtt, aL), wn(dpol, aL)
for i, w in enumerate(ws):
    r = dict(omega=float(w), crude_absT=float(np.abs(aC[i, 1000, 0]/RL.fid[1000, 0])))
    for nm, (lo, hi) in rng_l.items():
        for j, sp in enumerate(('TT', 'EE', 'TE')):
            r[f'unl_{sp}_{nm}'] = float(np.sqrt(np.mean(np.abs(aU[i, lo:hi, j]/normU[lo:hi, j])**2)))
            r[f'len_{sp}_{nm}'] = float(np.sqrt(np.mean(np.abs(aL[i, lo:hi, j]/norm[lo:hi, j])**2)))
    r.update(snr_unit_amp_lensed=float(snL[i]), snr_unit_amp_unlensed=float(snU[i]), snr_unit_amp_crude=float(snC[i]), lensing_survival_info=float(snL[i]/snU[i]),
             amp_ratio_camb_over_crude=float(snL[i]/snC[i]), match_crude_min=float(cc[i].min()), match_crude_max=float(cc[i].max()),
             sigma_tone_planck=float(1/snL[i]), sigma_tone_TT=float(1/snTT[i]), sigma_tone_pol=float(1/snPol[i]), wide_vs_planck_response_rel=float(abs(snW[i]/snL[i] - 1)),
             wide_vs_planck_vec_rel=float(np.linalg.norm(ds.tmpl(RW(ws[i:i + 1])) - ds.tmpl(aL[i:i + 1]))/np.linalg.norm(ds.tmpl(aL[i:i + 1]))))
    # binning: amplitude of the binned fractional response relative to the unbinned one, TT, 500-1200
    rows.append(r)
out['tone_table'] = rows
# binning survival: Fisher information of the binned data with the true window versus a delta-function window at the bin centre is not
# available without an unbinned covariance; instead: rms amplitude of binned fractional TT response / unbinned, same multipole range
Mtt = ds.M_full[:215, :L]; bfid = Mtt @ RL.fid[:, 0]; lb = (Mtt @ l)/Mtt.sum(1)
for i, w in enumerate(ws):
    b = (Mtt @ aL[i, :, 0])/bfid
    for nm, (lo, hi) in rng_l.items():
        m = (lb >= lo) & (lb < hi); rows[i][f'binned_TT_{nm}'] = float(np.sqrt(np.mean(np.abs(b[m])**2)))
# effective number of teeth
teeth_tab = []
for s in (4.33, 6, 8, 10, 15, 20, 30, 40, 50, 60, 70, 80, 86.5):
    ns, Ls, B = pk.basis(ds, RL, s); K = len(ns); pw = 0.5*(np.sum(B[:, :K]**2, 0) + np.sum(B[:, K:]**2, 0))
    Bu = ds.tmpl(RU(s*np.log(ns))); pwu = 0.5*np.sum(np.abs(Bu)**2, 0)
    for a in (0.0, 0.25, 0.5, 1.0):
        c2 = (2*Ls*ns**(-0.5 - a))**2; F = c2*pw; Fu = c2*pwu; o = np.argsort(F)[::-1]; cum = np.cumsum(F[o])/F.sum()
        teeth_tab.append(dict(s=s, a=a, teeth_in_band=int(K), n_eff=float(F.sum()**2/np.sum(F**2)), n90=int(np.searchsorted(cum, 0.9) + 1), n99=int(np.searchsorted(cum, 0.99) + 1),
                              top=[int(ns[j]) for j in o[:6]], top_share=[round(float(F[j]/F.sum()), 3) for j in o[:6]],
                              n_eff_unlensed=float(Fu.sum()**2/np.sum(Fu**2)), share_n_gt_16=float(F[ns > 16].sum()/F.sum()), omega_2=float(s*np.log(2)), omega_max=float(s*np.log(ns[-1]))))
out['teeth_table'] = teeth_tab
# crude versus CAMB for the comb: efficiency of the first-look filter on a true comb (best over a t0 shift), Planck TTTEEE
eff = []
t0s = np.arange(0, 100, 0.025)
for s in (5, 10, 20, 46.528, 80):
    ns, Ls, B = pk.basis(ds, RL, s); K = len(ns); Rc = ds.tmpl(pk.crude_response(s*np.log(ns), RL.fid)); Bc = np.concatenate([Rc.real, Rc.imag], 1)
    for a in (0.25, 0.5):
        U = pk.Umat(ns, Ls, a, t0s); Ttrue = B @ U[::400].T; Tcr = Bc @ U.T
        nt = np.linalg.norm(Ttrue, axis=0); nc = np.linalg.norm(Tcr, axis=0); C = (Ttrue.T @ Tcr)/np.outer(nt, nc)
        eff.append(dict(s=s, a=a, match_same_t0=float(np.median(np.abs(np.diag(C[:, ::400])))), match_best_t0_shift=float(np.median(np.abs(C).max(1))),
                        sigma_true_median=float(np.median(1/nt)), sigma_crude_claimed_same_cov=float(np.median(1/nc))))
out['comb_crude_vs_camb'] = eff
json.dump(out, open(sys.argv[3], 'w'), indent=1)
np.savez(sys.argv[3].replace('.json', '_examples.npz'), l=l, fid=RL.fid, ws=ws, lensed=aL, unlensed=aU, crude=aC)
for r in rows: print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if 'TE' not in k})
for r in teeth_tab: print(r)
for r in eff: print(r)
