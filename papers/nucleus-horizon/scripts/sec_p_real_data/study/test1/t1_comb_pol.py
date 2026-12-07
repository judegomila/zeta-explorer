"""Test 1 (prereg-1.md, candidate X1, kind C TEMPLATE): prime-power comb in Planck 2018 TE/EE (and TT+TE+EE).
Written independently of prereg/pB_comb.py and cosmo/scripts/comb_scan_tt.py (same definitions, own code).
usage: t1_comb_pol.py <datadir> <outprefix> <nsims> <rescale 0|1> <seed>
rescale=0: as pre-registered (white Gaussian simulations, tabulated errors).
rescale=1 (POST HOC): errors of each spectrum multiplied by sqrt(chi2/N) of its own residual.
rescale=2 (POST HOC): data untouched; null simulations are Gaussian with the empirical autocovariance (lags 0..10) of each
spectrum's whitened residual, instead of white unit-variance noise."""
import sys, json, time, numpy as np
from scipy.special import loggamma
dd, outp, NS, RESC, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(SEED)
th = np.loadtxt(dd + '/COM_PowerSpect_CMB-base-plikHM-TTTEEE-lowl-lowE-lensing-minimum-theory_R3.01.txt')
LSTAR = 694.0; WMAX = 100.0; A_LIST = (0.25, 0.5, 1.0)
def T(w):  # thin-shell transfer, Gamma(1-iw/2)Gamma(1/2)/(2 Gamma(3/2-iw/2))
    return np.exp(loggamma(1 - 0.5j*w) - loggamma(1.5 - 0.5j*w))*np.sqrt(np.pi)/2
def prime_powers(N):  # (n, Lambda(n)) by sieve
    out = []
    isp = np.ones(N+1, bool); isp[:2] = False
    for p in range(2, N+1):
        if isp[p]:
            isp[2*p::p] = False
            q = p
            while q <= N: out.append((q, float(np.log(p)))); q *= p
    return sorted(out)
PP = prime_powers(97)
res = {'args': sys.argv[1:], 'n_prime_powers_le_97': len(PP)}
res['c_n'] = {str(a): {str(n): 2*L*n**(-0.5-a) for n, L in PP if n <= 13} for a in A_LIST}
# ---------------- data ----------------
ch = {}
for name, col, f in (('TT', 1, 'COM_PowerSpect_CMB-TT-full_R3.01.txt'), ('TE', 2, 'COM_PowerSpect_CMB-TE-full_R3.01.txt'), ('EE', 3, 'COM_PowerSpect_CMB-EE-full_R3.01.txt')):
    d = np.loadtxt(dd + '/' + f); m = d[:, 0] >= 30
    l = d[m, 0]; D = d[m, 1]; sig = 0.5*(d[m, 2] + d[m, 3]); thD = np.interp(l, th[:, 0], th[:, col])
    r0 = (D - thD)/sig; chi2 = float(r0 @ r0); f_err = 1.0
    if RESC == 1: f_err = float(np.sqrt(chi2/len(l)))
    sig = sig*f_err; r0 = r0/f_err
    g = thD/sig; x = np.log(l/LSTAR)
    Q, _ = np.linalg.qr(np.stack([g*x**k for k in range(4)], 1))
    r = r0 - Q @ (Q.T @ r0)
    sims = rng.standard_normal((len(l), NS))
    acov = np.array([float(np.mean(r[:len(r)-k]*r[k:])) for k in range(21)])
    if RESC == 2:  # colour the simulations: power spectrum = FT of the autocovariance truncated at lag 10
        M = 8192; c = np.zeros(M); c[0] = acov[0]; c[1:11] = acov[1:11]; c[-10:] = acov[1:11][::-1]
        Pk = np.clip(np.fft.rfft(c).real, 0.05, None)
        big = rng.standard_normal((M, NS)); sims = np.fft.irfft(np.fft.rfft(big, axis=0)*np.sqrt(Pk)[:, None], n=M, axis=0)[:len(l)]
        res['sim_colour_' + name] = {'P_at_zero_freq': float(Pk[0]), 'P_min': float(Pk.min()), 'P_max': float(Pk.max()), 'sim_var': float(sims.var())}
    sims -= Q @ (Q.T @ sims)
    # lag-1 autocorrelation of the whitened residual (test of the diagonal-error assumption)
    ac = [float(np.corrcoef(r[:-k], r[k:])[0, 1]) for k in (1, 2, 3)]
    ch[name] = dict(l=l, g=g, x=x, Q=Q, r=r, sims=sims)
    res['data_' + name] = {'n_l': int(len(l)), 'l_min': float(l[0]), 'l_max': float(l[-1]), 'chi2_raw': chi2, 'chi2_per_point_raw': chi2/len(l),
                 'err_rescale_applied': f_err, 'chi2_after_poly': float(r @ r), 'autocorr_lag123': ac, 'autocov_lag0_20': [float(v) for v in acov],
                 'skew': float(np.mean(r0**3)/np.mean(r0**2)**1.5), 'excess_kurtosis': float(np.mean(r0**4)/np.mean(r0**2)**2 - 3)}
print(json.dumps({k: res['data_' + k] for k in ('TT', 'TE', 'EE')}, indent=1), flush=True)
def basis(name, w):
    c = ch[name]; B = c['g'][:, None]*np.concatenate([np.cos(np.outer(c['x'], w)), np.sin(np.outer(c['x'], w))], 1)
    return B - c['Q'] @ (c['Q'].T @ B)
def setup(s):
    teeth = [(n, L) for n, L in PP if s*np.log(n) <= WMAX]
    ns = np.array([n for n, _ in teeth], float); Ls = np.array([L for _, L in teeth]); w = s*np.log(ns); Tw = T(w)
    G = {}; b = {}; bs = {}
    for name in ch:
        B = basis(name, w); G[name] = B.T @ B; b[name] = B.T @ ch[name]['r']; bs[name] = B.T @ ch[name]['sims']
    return ns, Ls, w, Tw, G, b, bs
t0s = np.arange(0.0, 100.0, 0.025)
def Umat(ns, Ls, Tw, a):
    ph = np.outer(t0s, np.log(ns)) + np.angle(Tw)[None, :]; wt = -2*Ls*ns**(-0.5-a)*np.abs(Tw)
    return np.concatenate([wt*np.cos(ph), -wt*np.sin(ph)], 1)
COMBOS = {'blind_TE+EE': ('TE', 'EE'), 'joint_TT+TE+EE': ('TT', 'TE', 'EE'), 'TT': ('TT',), 'TE': ('TE',), 'EE': ('EE',)}
SIMC = ('blind_TE+EE', 'joint_TT+TE+EE')
# ---------------- S-blind, S-joint ----------------
ss = np.arange(3.0/np.log(2), 60.0/np.log(2), 0.1)
zmax = {k: np.zeros((len(A_LIST), len(ss))) for k in COMBOS}; sigmed = {k: np.zeros((len(A_LIST), len(ss))) for k in COMBOS}
best = {k: (0.0, None) for k in COMBOS}
simmax = {k: np.zeros((len(A_LIST), NS)) for k in SIMC}; simmax_s = {k: np.zeros((len(ss), NS), np.float32) for k in SIMC}
nteeth = np.zeros(len(ss), int); tic = time.time()
z2d = {k: 0.0 for k in COMBOS}; z2s = {k: 0.0 for k in SIMC}; ncell = 0
for i, s in enumerate(ss):
    ns, Ls, w, Tw, G, b, bs = setup(s); nteeth[i] = len(ns)
    for ia, a in enumerate(A_LIST):
        U = Umat(ns, Ls, Tw, a)
        for k, members in COMBOS.items():
            Gk = sum(G[m] for m in members); bk = sum(b[m] for m in members)
            den = np.einsum('ti,ti->t', U @ Gk, U); num = U @ bk; z = num/np.sqrt(den)
            z2d[k] += float((z**2).sum())
            j = int(np.argmax(np.abs(z))); zmax[k][ia, i] = abs(z[j]); sigmed[k][ia, i] = np.median(den**-0.5)
            if abs(z[j]) > best[k][0]:
                best[k] = (float(abs(z[j])), {'a': a, 's': float(s), 't0': float(t0s[j]), 'eps_hat': float(num[j]/den[j]), 'sigma_eps': float(den[j]**-0.5), 'z': float(z[j]), 'n_teeth': int(len(ns))})
            if k in SIMC:
                bsk = sum(bs[m] for m in members)
                Zs = np.abs(U @ bsk)/np.sqrt(den)[:, None]; zs = Zs.max(0); z2s[k] += float((Zs[:, :50]**2).mean())*len(t0s)
                simmax[k][ia] = np.maximum(simmax[k][ia], zs); simmax_s[k][i] = np.maximum(simmax_s[k][i], zs)
    ncell += len(t0s)*len(A_LIST)
    if i % 50 == 0: print(i, len(ss), round(s, 2), len(ns), round(time.time() - tic, 1), 's', flush=True)
res['grid'] = {'s': [float(ss[0]), float(ss[-1]), 0.1, len(ss)], 't0': [0, 100, 0.025, len(t0s)], 'a': list(A_LIST), 'n_sims': NS, 'seed': SEED, 'n_teeth_min_max': [int(nteeth.min()), int(nteeth.max())]}
for k in COMBOS:
    res[k] = {'obs_max_absz': best[k][0], 'best': best[k][1],
              'max_absz_per_a': {str(a): float(zmax[k][ia].max()) for ia, a in enumerate(A_LIST)}}
    res[k]['mean_z2_over_grid_data'] = z2d[k]/ncell
    if k in SIMC:
        res[k]['mean_z2_over_grid_sims'] = z2s[k]/ncell
        allmax = simmax[k].max(0); n_ge = int((allmax >= best[k][0]).sum())
        res[k].update({'p_global': n_ge/NS, 'n_sims_ge_obs': n_ge, 'p_global_binomial_1sigma': float(np.sqrt(max(n_ge, 1)*(1 - n_ge/NS))/NS),
                       'null_max_absz_quantiles_5_50_95_99.73': [float(q) for q in np.quantile(allmax, [0.05, 0.5, 0.95, 0.9973])],
                       'p_global_per_a': {str(a): float((simmax[k][ia] >= zmax[k][ia].max()).mean()) for ia, a in enumerate(A_LIST)}})
# limits from S-joint: local 95% |eps| < 2 sigma_eps(s,a) (median over t0)
res['joint_limits_2sigma_eps'] = {str(a): {'min_over_s': float(2*sigmed['joint_TT+TE+EE'][ia].min()), 'max_over_s': float(2*sigmed['joint_TT+TE+EE'][ia].max()),
      'at_s': {str(sv): float(2*sigmed['joint_TT+TE+EE'][ia][np.argmin(abs(ss - sv))]) for sv in (5, 10, 20, 40, 80)}} for ia, a in enumerate(A_LIST)}
res['blind_sigma_eps_at_s'] = {str(a): {str(sv): float(sigmed['blind_TE+EE'][ia][np.argmin(abs(ss - sv))]) for sv in (5, 20, 40, 80)} for ia, a in enumerate(A_LIST)}
# per-tooth Delta chi2 at the S-blind best point (candidate criterion of Section 5)
def tooth_table(members, s, a, t0):
    ns, Ls, w, Tw, G, b, bs = setup(s); K = len(ns); rows = []
    Gk = sum(G[m] for m in members); bk = sum(b[m] for m in members)
    for q in range(K):
        idx = [q, K + q]; Gq = Gk[np.ix_(idx, idx)]; bq = bk[idx]; free = float(bq @ np.linalg.solve(Gq, bq))
        ph = t0*np.log(ns[q]) + np.angle(Tw[q]); u = -2*Ls[q]*ns[q]**(-0.5-a)*abs(Tw[q])*np.array([np.cos(ph), -np.sin(ph)])
        zq = float(u @ bq/np.sqrt(u @ Gq @ u))
        rows.append({'n': int(ns[q]), 'omega': float(w[q]), 'dchi2_free_phase_2dof': free, 'z_at_template_phase': zq, 'eps_n_hat': float(u @ bq/(u @ Gq @ u))})
    return rows
bb = best['blind_TE+EE'][1]; tt_ = tooth_table(('TE', 'EE'), bb['s'], bb['a'], bb['t0'])
res['blind_TE+EE']['teeth_at_best'] = tt_
res['blind_TE+EE']['n_teeth_dchi2_ge4_template_phase_positive'] = int(sum(1 for q in tt_ if q['z_at_template_phase']*np.sign(bb['z']) >= 2))
# ---------------- S-rep ----------------
EPS_TT = {0.25: (0.0239, 0.0059), 0.5: (0.0321, 0.0080), 1.0: (0.0528, 0.0133)}
rep = {}; repsim = np.full(NS, -np.inf); repobs = -np.inf; curves = {}
for a in A_LIST:
    s = 46.528 if a < 1 else 46.428
    ns, Ls, w, Tw, G, b, bs = setup(s); U = Umat(ns, Ls, Tw, a)
    Gk = G['TE'] + G['EE']; bk = b['TE'] + b['EE']; den = np.einsum('ti,ti->t', U @ Gk, U); num = U @ bk; z = num/np.sqrt(den)
    j = int(np.argmax(z)); eh = num/den; se = den**-0.5; eTT, sTT = EPS_TT[a]
    zs = ((U @ (bs['TE'] + bs['EE']))/np.sqrt(den)[:, None]).max(0); repsim = np.maximum(repsim, zs); repobs = max(repobs, float(z[j]))
    # TT at the same s, each t0 (already-seen data; record)
    denT = np.einsum('ti,ti->t', U @ G['TT'], U); zT = (U @ b['TT'])/np.sqrt(denT); jT = int(np.argmax(np.abs(zT)))
    rep[str(a)] = {'s': s, 'n_teeth': int(len(ns)), 'teeth_omega': {str(int(n)): float(v) for n, v in zip(ns, w)},
                   'z_max_signed': float(z[j]), 't0_at_max': float(t0s[j]), 'eps_hat_at_max': float(eh[j]), 'sigma_eps_at_max': float(se[j]),
                   'z_min_signed': float(z.min()), 'p_this_a': float((zs >= z[j]).mean()),
                   'eps_TT': eTT, 'sigma_TT': sTT, 'diff_in_combined_sigma': float((eh[j] - eTT)/np.hypot(se[j], sTT)),
                   'max_over_t0_of_eps_hat_plus_2sigma': float((eh + 2*se).max()), 'refute_threshold_eps_TT_minus_2sigmaTT': eTT - 2*sTT,
                   'refuted_at_every_t0': bool((eh + 2*se).max() < eTT - 2*sTT),
                   'TT_recheck': {'max_absz': float(abs(zT[jT])), 't0': float(t0s[jT]), 'eps_hat': float((U @ b['TT'])[jT]/denT[jT]), 'sigma': float(denT[jT]**-0.5)},
                   'pol_at_TT_t0': {'z': float(z[jT]), 'eps_hat': float(eh[jT]), 'sigma_eps': float(se[jT])}}
    curves[str(a)] = np.stack([z, eh, se, zT])
res['S_rep'] = {'per_a': rep, 'obs_max_z': repobs, 'p_global_over_t0_a': float((repsim >= repobs).mean()), 'null_max_z_quantiles_5_50_95': [float(q) for q in np.quantile(repsim, [0.05, 0.5, 0.95])]}
# ---------------- injection recovery in TE+EE (a=1/2, s=20, t0=37.3, 5 sigma) ----------------
s = float(ss[np.argmin(abs(ss - 20.0))]); a = 0.5
ns, Ls, w, Tw, G, b, bs = setup(s); U = Umat(ns, Ls, Tw, a); jt = int(np.argmin(abs(t0s - 37.3)))
Gk = G['TE'] + G['EE']; den = np.einsum('ti,ti->t', U @ Gk, U); e_in = 5/np.sqrt(den[jt])
bk = b['TE'] + b['EE'] + e_in*(Gk @ U[jt]); num = U @ bk; j = int(np.argmax(np.abs(num)/np.sqrt(den)))
res['injection_TE+EE'] = {'s': s, 'a': a, 't0_in': float(t0s[jt]), 'eps_in': float(e_in), 't0_rec': float(t0s[j]), 'eps_rec': float(num[j]/den[j]), 'z_rec': float(num[j]/np.sqrt(den[j])), 'z_data_only_same_point': float((U @ (b['TE'] + b['EE']))[jt]/np.sqrt(den[jt]))}
res['runtime_s'] = time.time() - tic
json.dump(res, open(outp + '.json', 'w'), indent=1)
np.savez_compressed(outp + '.npz', ss=ss, t0s=t0s, nteeth=nteeth, **{'zmax_' + k: v for k, v in zmax.items()}, **{'sig_' + k: v for k, v in sigmed.items()},
                    **{'simmax_' + k: v for k, v in simmax.items()}, **{'simq_' + k: np.quantile(simmax_s[k], [0.5, 0.95], axis=1) for k in SIMC},
                    repsim=repsim, **{'rep_' + k: v for k, v in curves.items()})
print(json.dumps({k: v for k, v in res.items() if k not in ('c_n',)}, indent=1))
