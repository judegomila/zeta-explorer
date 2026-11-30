"""Spectral comparison: U-238 s-wave resonances, zeta zeros, GOE/GUE ensembles, bridge zeros (A_a, B_a).
Usage: analyze.py <zeros1e6.npy> ; writes data/s05_nucleus/spectra/results.json
(zeros1e6.npy: first 10^6 zeta zeros, float64; see scripts/common/make_zeros.py)"""
import sys, os, json, math, glob, numpy as np
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import speclib as S
ZF = sys.argv[1]; DN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'data', 's05_nucleus'); DS = os.path.join(DN, 'spectra')
R = {}; LS = np.arange(1, 31).astype(float); LX = np.arange(0.5, 100.01, 0.5); LD = np.array(list(range(1, 31)) + [40, 60, 80, 100], float)
TAU = np.arange(0.005, 2.5001, 0.005)
rng = np.random.default_rng(2026)
def tolist(a): return [float(v) for v in np.asarray(a).ravel()]

# ---------------- reference ensembles ----------------
ens = {k: np.load(os.path.join(DS, k.lower() + '.npz'))['x'] for k in ('GOE', 'GUE')}
ens['Poisson'] = np.cumsum(rng.exponential(size=(200, 1000)), axis=1)
refsp = {}
for k, X in ens.items():
    sp = np.diff(X, axis=1).ravel(); refsp[k] = sp
    rs = np.array([S.ratios(x).mean() for x in X])
    s2 = np.array([S.sigma2(x, LS) for x in X]); d3 = np.array([S.delta3(x, LS, maxwin=40, seed=i) for i, x in enumerate(X)])
    Ks = np.array([S.form_factor(x, TAU, M=500) for x in X])
    h, _ = np.histogram(sp, bins=np.linspace(0, 4, 41), density=True)
    R[k] = dict(n_samples=len(X), n_levels=X.shape[1], r=float(rs.mean()), r_err=float(rs.std(ddof=1)/math.sqrt(len(X))),
                spacing_mean=float(sp.mean()), spacing_var=float(sp.var()), hist=tolist(h),
                KS_GOE_surmise=float(stats.kstest(sp, S.wig_goe_cdf).statistic), KS_GUE_surmise=float(stats.kstest(sp, S.wig_gue_cdf).statistic),
                sigma2=tolist(s2.mean(0)), sigma2_err=tolist(s2.std(0, ddof=1)/math.sqrt(len(X))),
                delta3=tolist(d3.mean(0)), delta3_err=tolist(d3.std(0, ddof=1)/math.sqrt(len(X))),
                K=tolist(Ks.mean(0)), K_bands=S.band_means(TAU, Ks.mean(0)))
    print(k, R[k]['r'], R[k]['r_err'], R[k]['spacing_var'], flush=True)
R['theory'] = dict(L=tolist(LS), sigma2_GOE=tolist(S.sigma2_goe(LS)), sigma2_GUE=tolist(S.sigma2_gue(LS)),
                   delta3_GOE=[S.delta3_from_sigma2(S.sigma2_goe, L) for L in LS], delta3_GUE=[S.delta3_from_sigma2(S.sigma2_gue, L) for L in LS],
                   delta3_Poisson=tolist(LS/15), tau=tolist(TAU), K_GOE=tolist(S.K_goe(TAU)), K_GUE=tolist(S.K_gue(TAU)),
                   K_bands_GOE=S.band_means(TAU, S.K_goe(TAU)), K_bands_GUE=S.band_means(TAU, S.K_gue(TAU)),
                   bands=[[0.1, 0.3], [0.3, 0.6], [0.6, 1.0], [1.0, 1.5], [1.5, 2.5]])

# ---------------- U-238 ----------------
rows = [l.strip().split(',') for l in open(os.path.join(DN, 'u238_resonances.csv')) if not l.startswith('#')][1:]
E = np.array([float(r[0]) for r in rows]); Lw = np.array([int(r[1]) for r in rows])
def short_stats(y, deg=1):
    """y: raw ordered positions; fit polynomial staircase of degree deg; return (unfolded x, stats dict)."""
    n = len(y); idx = np.arange(1, n + 1) - 0.5; yc = (y - y.mean())/(y.max() - y.min())
    x = np.polyval(np.polyfit(yc, idx, deg), yc)
    s = np.diff(x); taus = np.arange(0.2, 1.0001, 0.02); K = S.form_factor(x, taus)
    d = dict(r=float(S.ratios(x).mean()), svar=float(s.var()/s.mean()**2), KSd_GOE=float(stats.kstest(s/s.mean(), S.wig_goe_cdf).statistic),
             KSd_GUE=float(stats.kstest(s/s.mean(), S.wig_gue_cdf).statistic), frac_lt_0p25=float((s < 0.25).mean()),
             lag1=float(np.corrcoef(s[:-1], s[1:])[0, 1]), sigma2_2=float(S.sigma2(x, [2.0], step=0.25)[0]), sigma2_5=float(S.sigma2(x, [5.0], step=0.25)[0]),
             sigma2_10=float(S.sigma2(x, [10.0], step=0.25)[0]), d3_10=float(S.delta3(x, [10.0])[0]), d3_20=float(S.delta3(x, [20.0])[0]),
             K_0p2_0p6=float(K[taus < 0.6].mean()), K_0p6_1p0=float(K[taus >= 0.6].mean()))
    return x, d
R['U238'] = {}
NMC = 1000
for name, lo, hi in (('0-2.5keV', 0., 2500.), ('0-10keV', 0., 1e4), ('2.5-10keV', 2500., 1e4), ('0-20keV', 0., 2e4)):
    e = np.sort(E[(Lw == 0) & (E > lo) & (E <= hi)]); n = len(e)
    x, d = short_stats(e, 1); x3, d3c = short_stats(e, 3)
    idx = np.arange(1, n + 1) - 0.5; p1 = np.polyfit(e, idx, 1); p2 = np.polyfit(e - e.mean(), idx, 2)
    u = dict(N=n, fit='N(E) = c0 + c1*E (least squares on the staircase midpoints)', D_fit_eV=float(1/p1[0]),
             D_raw_eV=float((e[-1] - e[0])/(n - 1)), quad_term_rel=float(p2[0]*(hi - lo)/p2[1]), stats=d, stats_cubic_unfold=d3c)
    u['staircase_rms_residual_linear'] = float(np.sqrt(np.mean((np.polyval(p1, e) - idx)**2)))
    rr = S.r_stat(x); u['r'] = rr[0]; u['r_boot_err'] = rr[1]
    u['nnsd'] = S.nnsd_summary(x/np.diff(x).mean(), {k: refsp[k] for k in ('GOE', 'GUE')})
    Lmax = 30 if n > 200 else 25
    u['L'] = tolist(LS[LS <= Lmax]); u['sigma2'] = tolist(S.sigma2(x, LS[LS <= Lmax], step=0.25)); u['delta3'] = tolist(S.delta3(x, LS[LS <= Lmax]))
    tk = np.arange(0.02, 2.5001, 0.02); K = S.form_factor(x, tk); ker = np.ones(11)/11
    u['K_tau'] = tolist(tk); u['K_raw'] = tolist(K); u['K_smooth'] = tolist(np.convolve(K, ker, mode='same'))
    # Monte Carlo: same N, same linear refit, drawn from each reference ensemble
    mc = {}; curves = {}
    for k, X in ens.items():
        acc = {}; s2c = []; d3c_ = []
        for i in range(NMC):
            row = X[rng.integers(len(X))]; st = rng.integers(0, len(row) - n + 1); seg = row[st:st + n]
            xs, dd = short_stats(seg, 1)
            for kk, vv in dd.items(): acc.setdefault(kk, []).append(vv)
            if i < 200:
                s2c.append(S.sigma2(xs, LS[LS <= Lmax], step=0.25)); d3c_.append(S.delta3(xs, LS[LS <= Lmax], maxwin=60))
        mc[k] = {}
        for kk, vv in acc.items():
            vv = np.array(vv); obs = d[kk]; pl = float((vv <= obs).mean()); ph = float((vv >= obs).mean())
            mc[k][kk] = dict(mean=float(vv.mean()), std=float(vv.std(ddof=1)), z=float((obs - vv.mean())/vv.std(ddof=1)), p_two_sided=float(min(1.0, 2*min(pl, ph))))
        s2c = np.array(s2c); d3c_ = np.array(d3c_)
        curves[k] = dict(sigma2_mean=tolist(s2c.mean(0)), sigma2_std=tolist(s2c.std(0, ddof=1)), delta3_mean=tolist(d3c_.mean(0)), delta3_std=tolist(d3c_.std(0, ddof=1)))
    u['mc'] = mc; u['mc_curves'] = curves; R['U238'][name] = u
    print('U238', name, n, d['r'], {k: (round(mc[k]['r']['z'], 2), mc[k]['r']['p_two_sided']) for k in mc}, flush=True)

# ---------------- zeta zeros ----------------
t = np.load(ZF).astype(float).ravel(); assert len(t) == 1_000_000, len(t)
xz = S.unfold_zeros(t)
Z = {}
rr = S.r_stat(xz)
Z['all_1e6'] = dict(N=len(t), t_min=float(t[0]), t_max=float(t[-1]), unfolding='x = theta(t)/pi + 1, theta = (t/2)log(t/(2 pi e)) - pi/8 + 1/(48 t) + 7/(5760 t^3)',
                    r=rr[0], r_boot_err=rr[1], nnsd=S.nnsd_summary(xz, {k: refsp[k] for k in ('GOE', 'GUE')}),
                    staircase_check_max_abs_x_minus_n_plus_half=float(np.max(np.abs(xz - (np.arange(1, len(t) + 1) - 0.5)))))
blocks = {'n=1..1e5': (xz[:100000], float(np.exp(np.mean(np.log(t[:100000]))))), 'n=9e5..1e6': (xz[900000:], float(np.exp(np.mean(np.log(t[900000:])))))}
for nm, f in (('n=1e12+1..1e12+1e4', 'zeros3'), ('n=1e21+1..1e21+1e4', 'zeros4'), ('n=1e22+1..1e22+1e4', 'zeros5')):
    base, off = S.load_odlyzko_block(os.path.join(DN, 'odlyzko', f)); assert len(off) == 10000, len(off)
    xb, t0 = S.unfold_block(base, off); blocks[nm] = (xb, t0)
for nm, (xb, Eh) in blocks.items():
    lE = math.log(Eh/(2*math.pi)); ts = min(0.5, math.log(2e6)/lE)
    rr = S.r_stat(xb); rg = np.arange(0.05, 100.001, 0.05); sb = S.sigma2_berry(rg, Eh, ts)
    d3b = [float(2/L**4*np.trapezoid((L**3 - 2*L*L*rg[rg <= L] + rg[rg <= L]**3)*sb[rg <= L], rg[rg <= L])) for L in LD]
    K = S.form_factor(xb, TAU, M=1000)
    z = dict(N=len(xb), E=Eh, logE2pi=lE, mean_spacing_unfolded=float(np.diff(xb).mean()), r=rr[0], r_boot_err=rr[1],
             nnsd=S.nnsd_summary(xb, {k: refsp[k] for k in ('GOE', 'GUE')}),
             LX=tolist(LX), sigma2_X=tolist(S.sigma2(xb, LX, step=0.25)), sigma2=tolist(S.sigma2(xb, LS, step=0.25)),
             LD=tolist(LD), delta3=tolist(S.delta3(xb, LD, maxwin=3000)),
             berry_tau_star=ts, sigma2_berry_X=tolist(S.sigma2_berry(LX, Eh, ts)), sigma2_berry=tolist(S.sigma2_berry(LS, Eh, ts)), delta3_berry=d3b,
             sigma2_gue_X=tolist(S.sigma2_gue(LX)), delta3_gue=[S.delta3_from_sigma2(S.sigma2_gue, L) for L in LD],
             L_max_berry=lE/math.log(2), sigma2_sat_berry=float((math.log(lE) + 1.4009)/math.pi**2),
             K=tolist(K), K_bands=S.band_means(TAU, K), tau_prime_2=math.log(2)/lE, tau_prime_3=math.log(3)/lE)
    # block errors on sigma2 at selected L: 10 sub-blocks
    sub = np.array_split(xb, 10); z['sigma2_blockerr'] = tolist(np.std([S.sigma2(sb_, LS, step=0.25) for sb_ in sub], axis=0, ddof=1)/math.sqrt(10))
    if '1e12' in nm or '9e5' in nm:
        xs = xb[:10000]; tf = np.arange(0.002, 0.2500001, 2e-5); z['K_fine_tau'] = tolist(tf); z['K_fine'] = tolist(S.form_factor(xs, tf))
    Z[nm] = z; print('zeros', nm, z['r'], z['r_boot_err'], z['sigma2'][9], z['sigma2'][29], flush=True)
R['zeros'] = Z

# ---------------- bridge spectra ----------------
Bd = {}
for f in sorted(glob.glob(os.path.join(DS, 'bridge_a*_*.npz'))):
    d = np.load(f); info = json.loads(str(d['info'])); a = info['a']; win = 'hi' if info['T0'] > 1e5 else 'lo'
    tmin = 5000.0 if win == 'lo' else info['T0']
    zA, zB, xA, xB = d['zA'], d['zB'], d['xA'], d['xB']
    lab = np.concatenate([np.zeros(len(zA), int), np.ones(len(zB), int)]); allz = np.concatenate([zA, zB]); o = np.argsort(allz)
    alternates = bool(np.all(np.diff(lab[o]) != 0))
    mA, mB = zA >= tmin, zB >= tmin
    lE = math.log(np.median(zA[mA])/(2*math.pi)); out = dict(a=a, window=win, t_range=[float(tmin), info['T1']], grid=info, interlace_strict_alternation=alternates,
               logE2pi_median=lE, a_in_mean_spacings=a*lE/(2*math.pi))
    xa = xA[mA]; xb_ = xB[mB]
    # position of each B zero inside its A gap (unfolded)
    j = np.searchsorted(xa, xb_); ok = (j > 0) & (j < len(xa)); frac = (xb_[ok] - xa[j[ok] - 1])/(xa[j[ok]] - xa[j[ok] - 1])
    out['B_in_A_gap_fraction'] = dict(mean=float(frac.mean()), std=float(frac.std()), min=float(frac.min()), max=float(frac.max()))
    qs = np.log(np.quantile(zA[mA], np.linspace(0.025, 0.975, 20))/(2*math.pi)) if win == 'lo' else np.array([lE])
    pr = [S.sigma2_bridge_pred(LS, a, q) for q in qs]; v = np.mean([p_[0] for p_ in pr], axis=0); s2p = np.mean([p_[1] for p_ in pr], axis=0)
    out['pred'] = dict(v=tolist(v), sigma2=tolist(s2p), spacing_var=float(v[0]))
    lg, wt = S.prime_power_terms(2e6, 1 + 2*a); out['pred']['v_inf'] = float(wt.sum()/math.pi**2)
    for nm, x in (('A', xa), ('B', xb_)):
        rr = S.r_stat(x); s = np.diff(x); K = S.form_factor(x, TAU, M=1000)
        out[nm] = dict(N=len(x), r=rr[0], r_boot_err=rr[1], mean_spacing=float(s.mean()), spacing_var=float(s.var()), spacing_min=float(s.min()), spacing_max=float(s.max()),
                       nnsd=S.nnsd_summary(x, {k: refsp[k] for k in ('GOE', 'GUE')}), sigma2=tolist(S.sigma2(x, LS, step=0.25)), delta3=tolist(S.delta3(x, LS)),
                       K=tolist(K), K_bands=S.band_means(TAU, K), drift_x_minus_index=float((x[-1] - x[0]) - (len(x) - 1)))
    Bd[f'a={a:g}_{win}'] = out
    print('bridge', a, win, alternates, out['A']['r'], out['B']['r'], out['A']['spacing_var'], v[0], out['A']['sigma2'][9], s2p[9], flush=True)
# a = 0 reference in the lo window: the zeta zeros themselves
m = (t >= 5000) & (t <= 20100); x0 = xz[m]; rr = S.r_stat(x0); s = np.diff(x0)
Bd['a=0_lo'] = dict(a=0, window='lo', A=dict(N=int(m.sum()), r=rr[0], r_boot_err=rr[1], spacing_var=float(s.var()), sigma2=tolist(S.sigma2(x0, LS, step=0.25)), delta3=tolist(S.delta3(x0, LS)),
                    K=tolist(S.form_factor(x0, TAU, M=1000)), nnsd=S.nnsd_summary(x0)))
R['bridge'] = Bd
json.dump(R, open(os.path.join(DS, 'results.json'), 'w'))
print('written')
