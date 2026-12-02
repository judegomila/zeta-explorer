"""Figures and the comparison table for 04-statistics.md. Reads ../data/*.json and the paper's results.json (read only). Writes ../figs/*.png, ../data/comparison_table.json"""
import sys, os, json, glob, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = HERE + '/../../data/sec_n_hawking/'; FIG = DATA + 'fig/'; os.makedirs(FIG, exist_ok=True)
P = HERE + '/../../'
sys.path.insert(0, P + 'scripts/s05_nucleus/spectra'); import speclib as S
from scipy import special
paper = json.load(open(P + 'data/s05_nucleus/spectra/results.json'))
nuc = json.load(open(DATA + 'nuclei_stats.json')); zl = json.load(open(DATA + 'zeros_longrange.json'))
syk = {}
for f in sorted(glob.glob(DATA + 'syk*_stats.json')):
    d = json.load(open(f)); syk[int(d['label'][3:])] = d
ctl = {os.path.basename(f)[:-11]: json.load(open(f)) for f in sorted(glob.glob(DATA + 'g[ou]e*_stats.json'))}
REF = {'Poisson': 0.3863, 'GOE': 0.5307, 'GUE': 0.5996, 'GSE': 0.6744}; CL = {1: 'GOE', 2: 'GUE', 4: 'GSE'}
COL = {'GOE': '#1f77b4', 'GUE': '#d62728', 'GSE': '#2ca02c', 'Poisson': '#7f7f7f'}
def gse_pdf(s): return 2**18/(3**6*math.pi**3)*s**4*np.exp(-64*s*s/(9*math.pi))
def s2_rmt(beta, L):
    L = np.asarray(L, float)
    if beta == 1: return S.sigma2_goe(L)
    if beta == 2: return S.sigma2_gue(L)
    si, _ = special.sici(2*math.pi*L); return 0.5*S.sigma2_gue(2*L) + (si/(2*math.pi))**2
table = []
# ------------------------------------------------ fig 1: <r>
fig, ax = plt.subplots(figsize=(11, 4.6)); xs = []; lab = []; k = 0
def pt(name, r, e, cls, marker):
    global k
    ax.errorbar(k, r, yerr=e, fmt=marker, color=COL.get(cls, 'k'), ms=6, capsize=3); xs.append(k); lab.append(name); k += 1
zr = paper['zeros']
for key, nm in (('n=9e5..1e6', 'zeros n~1e6'), ('n=1e12+1..1e12+1e4', 'zeros n~1e12'), ('n=1e21+1..1e21+1e4', 'zeros n~1e21'), ('n=1e22+1..1e22+1e4', 'zeros n~1e22')):
    d = zr[key]; r = d.get('r'); e = d.get('r_err') or d.get('r_boot_err')
    if isinstance(r, list): r, e = r[0], r[1]
    pt(nm, r, e, 'GUE', 'o'); table.append(dict(system=nm, n=d.get('N') or d.get('n'), r=r, r_err=e))
k += 0.5
for key in sorted(nuc):
    if not key.startswith('n-'): continue
    d = nuc[key].get('first_half') or nuc[key].get('full')
    if not d: continue
    nm = key[6:].replace('_', '-'); pt(nm, d['r'], d['r_GOE_mc'][1], 'GOE', 's')
    table.append(dict(system=nm + (' lower half' if nuc[key].get('first_half') else ' all'), n=d['N'], r=d['r'], r_err=d['r_GOE_mc'][1], svar=d['svar'], width_relvar=d['width_relvar']))
d = nuc['pooled_transuranium_lower_halves']; pt('Pu,Cm,Cf pooled', d['r'], d['r_err'], 'GOE', 'D'); table.append(dict(system='Pu, Cm, Cf pooled', n=d['n_ratios'], r=d['r'], r_err=d['r_err']))
k += 0.5
for N in sorted(syk):
    d = syk[N]; pt('SYK N=%d' % N, d['r'], d['r_err'], CL[d['beta']], '^')
    table.append(dict(system='SYK N=%d (N mod 8 = %d)' % (N, N % 8), cls=CL[d['beta']], n='%d x %d' % (d['n_real'], d['n_levels']), r=d['r'], r_err=d['r_err'], svar=d['svar']))
for nm, v in REF.items(): ax.axhline(v, color=COL[nm], lw=1, ls='--'); ax.text(k - 0.3, v + 0.004, nm + ' %.4f' % v, color=COL[nm], fontsize=8, ha='right')
ax.set_xticks(xs); ax.set_xticklabels(lab, rotation=60, ha='right', fontsize=8); ax.set_ylabel('mean spacing ratio <r>'); ax.set_ylim(0.36, 0.72)
ax.set_title('Spacing ratio: zeta zeros (circles), s-wave neutron resonances (squares), SYK q=4 (triangles)'); fig.tight_layout(); fig.savefig(FIG + 'fig1_spacing_ratio.png', dpi=140); plt.close(fig)
# ------------------------------------------------ fig 2: spacing distributions
fig, axs = plt.subplots(1, 3, figsize=(13, 4)); s = np.linspace(0, 3, 301)
base, off = S.load_odlyzko_block(P + 'data/s05_nucleus/odlyzko/zeros3'); xb, _ = S.unfold_block(base, off)
axs[0].hist(np.diff(xb), bins=40, range=(0, 3), density=True, color='#f4b6b6', label='zeros n = 1e12 + (1..1e4)')
axs[0].plot(s, S.wig_gue_pdf(s), color=COL['GUE'], label='GUE surmise'); axs[0].plot(s, S.wig_goe_pdf(s), color=COL['GOE'], ls=':', label='GOE surmise'); axs[0].set_title('zeta zeros')
sp = []; META = json.load(open(DATA + 'endf_mf2/meta.json'))
for f in sorted(glob.glob(DATA + 'endf_mf2/*.csv')):
    a = np.loadtxt(f, delimiter=',', skiprows=2, ndmin=2); EH = META[os.path.basename(f)[:-4]]['EH']; E = np.sort(a[(a[:, 1] == 0) & (a[:, 0] > 0) & (a[:, 0] <= EH), 0])
    if len(E) < 15: continue
    E = E[:max(len(E)//2, min(len(E), 60))]; c = np.polyfit(E, np.arange(len(E)), 1); d = np.diff(np.polyval(c, E)); sp.append(d/d.mean())
sp = np.concatenate(sp)
axs[1].hist(sp, bins=30, range=(0, 3), density=True, color='#b6cdf4', label='Th, U, Pu, Cm, Cf: %d spacings' % len(sp))
axs[1].plot(s, S.wig_goe_pdf(s), color=COL['GOE'], label='GOE surmise'); axs[1].plot(s, S.wig_gue_pdf(s), color=COL['GUE'], ls=':', label='GUE surmise'); axs[1].set_title('s-wave neutron resonances (lower halves)')
for N in sorted(syk):
    d = syk[N]; c = 0.5*(np.array(d['nnsd_edges'][1:]) + np.array(d['nnsd_edges'][:-1])); axs[2].plot(c, d['nnsd_hist'], '.', ms=3, color=COL[CL[d['beta']]])
axs[2].plot(s, S.wig_goe_pdf(s), color=COL['GOE'], lw=0.8, label='GOE (N mod 8 = 0)'); axs[2].plot(s, S.wig_gue_pdf(s), color=COL['GUE'], lw=0.8, label='GUE (N mod 8 = 2, 6)')
axs[2].plot(s, gse_pdf(s), color=COL['GSE'], lw=0.8, label='GSE (N mod 8 = 4)'); axs[2].set_title('SYK q=4, N = %s (points)' % ', '.join(map(str, sorted(syk))))
for a in axs: a.set_xlabel('spacing s (mean 1)'); a.legend(fontsize=7)
axs[0].set_ylabel('P(s)'); fig.tight_layout(); fig.savefig(FIG + 'fig2_spacing_distributions.png', dpi=140); plt.close(fig)
# ------------------------------------------------ fig 3: number variance
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6)); Lg = np.geomspace(0.5, 5000, 300)
ax = axs[0]
for nm, c in (('n=9e5..1e6 (t~5.7e5)', '#ff9896'), ('n=1e12', '#d62728'), ('n=1e22', '#8c1010')):
    d = zl[nm]; ax.plot(d['L'], d['sigma2'], '.', ms=4, color=c, label='zeros %s' % nm.split(' ')[0]); ax.plot(d['L'], d['berry'], '-', lw=0.6, color=c)
    ax.axvline(d['L_sat'], color=c, lw=0.5, ls=':')
ax.plot(Lg, S.sigma2_gue(Lg), 'k--', lw=1, label='GUE'); ax.set_title('zeta zeros: saturation (lines: Berry prime sum; dotted: log2(E/2pi))'); ax.set_ylim(0, 1.3)
ax = axs[1]; cm = plt.cm.viridis
Ns = sorted(syk)
for i, N in enumerate(Ns):
    d = syk[N]; L = np.array(d['L']); ax.plot(L, np.array(d['sigma2_E'])/np.array(d['sigma2_rmt']), '-', color=cm(i/max(1, len(Ns) - 1)), label='SYK N=%d %s' % (N, CL[d['beta']]))
    ax.plot(L, np.array(d['sigma2_S1'])/np.array(d['sigma2_rmt']), ':', color=cm(i/max(1, len(Ns) - 1)))
for nm, c in (('n=1e12', '#d62728'), ('n=1e22', '#8c1010')):
    d = zl[nm]; ax.plot(d['L'], np.array(d['sigma2'])/np.array(d['gue']), '.', ms=3, color=c, label='zeros %s / GUE' % nm)
ax.axhline(1, color='k', lw=0.6); ax.set_yscale('log'); ax.set_ylim(0.3, 30); ax.set_ylabel('Sigma^2 / Sigma^2 of the class')
ax.set_title('ratio to random-matrix value (solid: ensemble unfolding;\ndotted: per-sample scale removed)', fontsize=9)
ax = axs[2]
for N in [n for n in (30, 32, 28) if n in syk]:
    d = syk[N]; L = np.array(d['L']); c = COL[CL[d['beta']]]
    ax.plot(L, d['sigma2_E'], '-', color=c, label='SYK N=%d ensemble unfolding' % N); ax.plot(L, d['sigma2_S1'], '--', color=c, label='N=%d scale removed' % N)
    ax.plot(L, d['sigma2_S8'], ':', color=c, label='N=%d degree-8 refit' % N); ax.plot(L, d['sigma2_rmt'], '-', color='k', lw=0.5)
d = zl['n=1e12']; ax.plot(d['L'], d['sigma2'], '.', ms=3, color='#ff9896', label='zeros n=1e12')
ax.set_ylim(0, 3); ax.set_title('SYK against its class (thin black) and the zeros', fontsize=9)
for a in axs: a.set_xscale('log'); a.set_xlabel('L (mean spacings)'); a.legend(fontsize=6.5)
axs[0].set_ylabel('number variance Sigma^2(L)'); fig.tight_layout(); fig.savefig(FIG + 'fig3_number_variance.png', dpi=140); plt.close(fig)
# ------------------------------------------------ fig 4: form factor
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
ax = axs[0]
for N in [n for n in (24, 26, 28, 30, 32) if n in syk]:
    g = syk[N]['g_t']; ax.loglog(g['t'], g['g'], color=COL[CL[syk[N]['beta']]], lw=1, alpha=0.4 + 0.12*(N - 24)/2, label='N=%d (%s)' % (N, CL[syk[N]['beta']]))
ax.set_xlabel('t (units of 1/half-bandwidth)'); ax.set_ylabel('g(t) = <|Tr exp(-iHt)|^2>/D^2, beta = 0'); ax.set_title('SYK: slope, dip, ramp, plateau'); ax.legend(fontsize=7)
ax = axs[1]
def binned(t, K, nb=45, tmin=None):
    t = np.array(t); K = np.array(K); e = np.geomspace(tmin or t[0], t[-1], nb + 1); c = []; v = []
    for a, b in zip(e[:-1], e[1:]):
        m = (t >= a) & (t < b)
        if m.any(): c.append(np.sqrt(a*b)); v.append(K[m].mean())
    return np.array(c), np.array(v)
for N in [n for n in (22, 30) if n in syk]:
    d = syk[N]; c, v = binned(d['tau'], d['K_conn_E']); ax.loglog(c, v, '-', label='SYK N=%d ensemble unfolding' % N, color=plt.cm.Reds(0.5 + 0.02*(N - 22)*2))
    c, v = binned(d['tau'], d['K_conn_S1']); ax.loglog(c, v, ':', label='SYK N=%d scale removed' % N, color=plt.cm.Reds(0.5 + 0.02*(N - 22)*2))
d = zl['n=1e12']; ax.loglog(d['tau'], d['K'], '-', lw=0.5, color='gray', label='zeros n=1e12 (10 blocks of 1000)')
tt = np.geomspace(1e-4, 2.5, 200); ax.loglog(tt, S.K_gue(tt), 'k--', lw=1, label='GUE')
for p in (2, 3, 5, 7): ax.axvline(math.log(p)/d['logE'], color='gray', lw=0.4, ls=':')
ax.set_ylim(1e-4, 5); ax.set_xlabel('tau (Heisenberg time = 1)'); ax.set_ylabel('connected form factor K(tau)'); ax.set_title('unitary class: SYK N mod 8 = 2, 6 and zeros\n(dotted: tau = log p / log(E/2pi), p = 2, 3, 5, 7)', fontsize=9); ax.legend(fontsize=7)
ax = axs[2]
for N in [n for n in (24, 32) if n in syk]:
    d = syk[N]; c, v = binned(d['tau'], d['K_conn_E']); ax.loglog(c, v, '-', label='SYK N=%d (GOE class) ensemble unfolding' % N)
    c, v = binned(d['tau'], d['K_conn_S1']); ax.loglog(c, v, ':', label='SYK N=%d scale removed' % N)
for N in [n for n in (28,) if n in syk]:
    d = syk[N]; c, v = binned(d['tau'], d['K_conn_S1']); ax.loglog(c, v, '-.', color=COL['GSE'], label='SYK N=28 (GSE class) scale removed')
    ax.loglog(tt, np.array([float(x) for x in np.interp(tt, d['tau'], d['K_rmt'])]), color=COL['GSE'], lw=0.6, ls='--')
u = paper['U238']['0-10keV']; ax.loglog(u['K_tau'], u['K_smooth'], '-', color='#7f7f7f', lw=0.8, label='U-238 s-wave 0-10 keV (smoothed)')
ax.loglog(tt, S.K_goe(tt), 'k--', lw=1, label='GOE'); ax.set_ylim(1e-4, 5); ax.set_xlabel('tau'); ax.set_title('orthogonal and symplectic classes', fontsize=9); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(FIG + 'fig4_form_factor.png', dpi=140); plt.close(fig)
# ------------------------------------------------ long-range summary numbers
summ = {'zeros': {}, 'syk': {}, 'controls': {}}
for nm, d in zl.items():
    L = np.array(d['L']); s2 = np.array(d['sigma2']); g = np.array(d['gue'])
    dev = np.nonzero(np.abs(s2/g - 1) > 0.1)[0]
    summ['zeros'][nm] = dict(L_sat=d['L_sat'], tau_p2=d['tau_p2'], sat_mean=d['sat_measured_mean'], sat_berry=d['sat_berry_mean'],
                             L_first_10pct_below_GUE=float(L[dev[0]]) if len(dev) else None, ratio_at_100=float(np.interp(100, L, s2/g)), ratio_at_1000=float(np.interp(1000, L, s2/g)))
def summarise(d, N=None):
    L = np.array(d['L']); rm = np.array(d['sigma2_rmt']); o = {}
    for tag in ('E', 'S1', 'S8'):
        ratio = np.array(d['sigma2_' + tag])/rm; up = np.nonzero(ratio > 2)[0]; dn = np.nonzero(ratio < 0.8)[0]; m10 = np.nonzero(np.abs(ratio - 1) > 0.1)[0]
        o['L_ratio_gt_2_' + tag] = float(L[up[0]]) if len(up) else None; o['L_ratio_lt_0p8_' + tag] = float(L[dn[0]]) if len(dn) else None
        o['L_first_10pct_dev_' + tag] = float(L[m10[0]]) if len(m10) else None
        o['ratio_at_100_' + tag] = float(np.interp(100, L, ratio)) if L[-1] >= 100 else None; o['ratio_at_Lmax_' + tag] = float(ratio[-1])
    o['L_max'] = float(L[-1]); o['scale_var'] = d['sample_scale_var']
    m = L >= 20; exc = np.array(d['sigma2_E'])[m] - np.array(d['sigma2_S1'])[m]; o['quadratic_coeff_fit'] = float(np.sum(exc*L[m]**2)/np.sum(L[m]**4))
    if N: o['scale_var_pred_1_over_2C(N,4)'] = 1/(2*math.comb(N, 4)); o['L_E_pred_sqrt(2C*Sigma2)'] = None
    t = np.array(d['tau']); kc = np.array(d['K_conn_E']); kr = np.array(d['K_rmt']); c, v = binned(t, kc/np.maximum(kr, 1e-12), nb=40)
    bad = np.nonzero((v > 1.5) & (c < 0.5))[0]; o['tau_ramp_onset_E'] = float(c[bad[-1]]) if len(bad) else None
    c, v = binned(t, np.array(d['K_conn_S1'])/np.maximum(kr, 1e-12), nb=40); bad = np.nonzero((v > 1.5) & (c < 0.5))[0]; o['tau_ramp_onset_S1'] = float(c[bad[-1]]) if len(bad) else None
    o['tau_min_resolved'] = float(t[0]); return o
for N, d in syk.items():
    summ['syk'][N] = summarise(d, N); g = d['g_t']; t = np.array(g['t']); gg = np.array(g['g']); m = t > 2
    gs = np.exp(np.convolve(np.log(gg), np.ones(7)/7, mode='same')); i = int(np.argmin(np.where(m & (t < t[-4]), gs, np.inf)))
    pl = float(np.mean(gg[-15:])); after = np.nonzero((np.arange(len(t)) > i) & (gs >= 0.9*pl))[0]
    summ['syk'][N].update(t_dip=float(t[i]), g_dip=float(gs[i]), g_plateau=pl, g_plateau_expected=g['plateau'], t_plateau=float(t[after[0]]) if len(after) else None,
                          heisenberg_time_centre=None)
for nm, d in ctl.items(): summ['controls'][nm] = dict(summarise(d), r=d['r'], r_err=d['r_err'], svar=d['svar'], n='%d x %d' % (d['n_real'], d['n_levels']))
json.dump(dict(table=table, long_range=summ), open(DATA + 'comparison_table.json', 'w'), indent=1)
for t in table: print(t)
print(json.dumps(summ, indent=1))
