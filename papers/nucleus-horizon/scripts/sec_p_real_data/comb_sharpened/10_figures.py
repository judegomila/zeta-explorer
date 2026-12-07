"""Figures (PNG) and summary tables (out/summary_tables.json) from the saved products. usage: 10_figures.py"""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import pk_lib as pk
R = pk.ROOT; O = R + '/out/'; F = R + '/fig/'
C = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2']; INK, MUT = '#191919', '#666666'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': MUT, 'axes.labelcolor': INK, 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': '#e6e6e6', 'grid.linewidth': 0.6, 'legend.frameon': False, 'lines.linewidth': 1.6, 'figure.dpi': 140, 'savefig.bbox': 'tight'})
J = lambda f: json.load(open(O + f)); tab = {}
# ---- fig1: response examples
ex = np.load(O + 'transfer_report_examples.npz'); l = ex['l']; fid = ex['fid']; fig, ax = plt.subplots(3, 2, figsize=(10, 7), sharex=True)
for r, w in enumerate((10.0, 30.0, 60.0)):
    i = int(np.argmin(abs(ex['ws'] - w)))
    for c, (j, nm) in enumerate(((0, 'TT'), (1, 'EE'))):
        a = ax[r, c]; m = slice(30, 2501)
        a.plot(l[m], (ex['crude'][i, m, j]/fid[m, j]).real, color=C[3], lw=1, label='first look (thin shell)')
        a.plot(l[m], (ex['unlensed'][i, m, j]/fid[m, j]).real, color=C[1], lw=1, label='CAMB, unlensed')
        a.plot(l[m], (ex['lensed'][i, m, j]/fid[m, j]).real, color=C[0], lw=1.3, label='CAMB, lensed')
        a.set_xscale('log'); a.set_title(f'{nm}: response to cos({w:.0f} ln k/k*), per unit amplitude', fontsize=9, color=INK); a.set_ylim(-1.2 if w == 10 else -0.8, 1.2 if w == 10 else 0.8)
        if r == 2: a.set_xlabel('multipole l')
        if c == 0: a.set_ylabel('dC_l / C_l')
ax[0, 0].legend(fontsize=8, ncol=3, loc='upper left'); fig.savefig(F + 'fig1_response.png'); plt.close(fig)
# ---- fig2: survival and effective teeth
tr = J('transfer_report.json'); tt = tr['tone_table']; w = [r['omega'] for r in tt]; fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
a = ax[0]; a.plot(w, [r['crude_absT'] for r in tt], color=C[3], label='first look |T(omega)|')
for k, (nm, col) in enumerate((('500-1200', C[0]), ('1200-2500', C[1]))):
    a.plot(w, [r['unl_TT_' + nm] for r in tt], color=col, ls='--', label=f'TT unlensed, l {nm}'); a.plot(w, [r['len_TT_' + nm] for r in tt], color=col, label=f'TT lensed, l {nm}')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('log-frequency omega'); a.set_ylabel('rms |dC_l| / C_l per unit primordial amplitude'); a.legend(fontsize=7); a.set_title('TT: surviving amplitude', fontsize=9)
a = ax[1]; a.plot(w, [r['crude_absT'] for r in tt], color=C[3], label='first look |T(omega)|')
for k, (nm, col) in enumerate((('500-1200', C[0]), ('1200-2500', C[1]))):
    a.plot(w, [r['unl_EE_' + nm] for r in tt], color=col, ls='--', label=f'EE unlensed, l {nm}'); a.plot(w, [r['len_EE_' + nm] for r in tt], color=col, label=f'EE lensed, l {nm}')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('log-frequency omega'); a.legend(fontsize=7); a.set_title('EE: surviving amplitude', fontsize=9)
a = ax[2]; te = tr['teeth_table']
for k, av in enumerate((0.0, 0.25, 0.5, 1.0)):
    rr = [r for r in te if r['a'] == av]; a.plot([r['s'] for r in rr], [r['n_eff'] for r in rr], color=C[k], marker='o', ms=3, label=f'a = {av}')
rr = [r for r in te if r['a'] == 0.0]; a.plot([r['s'] for r in rr], [r['teeth_in_band'] for r in rr], color=MUT, ls=':', label='teeth with omega_n <= 100')
a.set_xlabel('scale s'); a.set_ylabel('effective number of teeth'); a.set_yscale('log'); a.legend(fontsize=7); a.set_title('Planck TTTEEE: effective number of teeth', fontsize=9)
fig.savefig(F + 'fig2_survival_teeth.png'); plt.close(fig)
# ---- fig3: scans
names = (('scan_planck_TT', 'Planck TT'), ('scan_planck_TEEE', 'Planck TE+EE'), ('scan_planck_TTTEEE', 'Planck TT+TE+EE (primary)'), ('scan_actspt_TTTEEE', 'ACT DR6 + SPT-3G D1'), ('scan_all_TTTEEE', 'Planck + ACT + SPT'))
fig, ax = plt.subplots(len(names), 1, figsize=(10, 11), sharex=True); tab['scans'] = {}
for a, (f, nm) in zip(ax, names):
    z = np.load(O + f + '.npz'); j = J(f + '.json'); s = z['s_grid']; q = z['sim_zmax_s_q']
    a.fill_between(s, q[0], q[1], color='#d9d9d9', lw=0, label='null, per-s median to 95 %'); a.plot(s, q[2], color=MUT, lw=0.8, ls=':', label='null, per-s 99.73 %')
    a.plot(s, np.abs(z['zmax']).max(0), color=C[0], lw=1.1, label='data, max over t0 and a')
    g = j['null_maxabsz_q_5_50_95_9973']; a.axhline(g[2], color=C[1], lw=0.9, ls='--', label='null of the global maximum, 95 %')
    a.set_ylabel('max |z|'); a.set_ylim(1.5, 6); a.set_title(f"{nm}: max |z| = {abs(j['best']['z']):.2f} at s = {j['best']['s']:.2f}, global p = {j['p_global_maxabsz']:.3f}", fontsize=9, loc='left')
    tab['scans'][nm] = dict(N=j['N'], chi2=j['chi2_raw'], chi2_proj=j['chi2_proj'], dof=j['dof'], best=j['best'], p_global=j['p_global_maxabsz'], null_q=g, tone_best=j['tone_best'], p_tone=j['p_global_tone'],
                            D1=j['D1']['value'], p_D1=j['D1']['p'], D2=j['D2']['value'], p_D2=j['D2']['p'], mean_z2=j['mean_z2_grid_data'], D1_null_q=j['D1']['null_q'], D2_null_q=j['D2']['null_q'])
ax[0].legend(fontsize=7, ncol=4, loc='upper right'); ax[-1].set_xlabel('scale s'); fig.savefig(F + 'fig3_scans.png'); plt.close(fig)
# ---- fig4: null distributions and comb-specificity
inj = np.load(O + 'injection.npz'); zs = np.load(O + 'scan_planck_TTTEEE.npz'); jp = J('scan_planck_TTTEEE.json'); fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
def hist(a, x, col, lab, bins): a.hist(x, bins=bins, histtype='step', color=col, lw=1.4, density=True, label=lab)
b = np.linspace(2.5, 9, 60); a = ax[0]; hist(a, zs['sim_zmax_a'].max(0), MUT, 'null (5000)', b); hist(a, inj['tone_6sigma_z'], C[1], 'injected 6 sigma tone', b); hist(a, inj['comb_6sigma_z'], C[2], 'injected 6 sigma comb', b)
a.axvline(abs(jp['best']['z']), color=C[0], lw=2); a.text(abs(jp['best']['z']) + 0.05, a.get_ylim()[1]*0.9, 'Planck data', color=INK, fontsize=8); a.set_xlabel('max |z| of the comb scan'); a.set_ylabel('density'); a.legend(fontsize=7)
b = np.linspace(0, 60, 60); a = ax[1]; hist(a, zs['sim_d1'], MUT, 'null', b); hist(a, inj['tone_6sigma_d1'], C[1], 'injected 6 sigma tone', b); hist(a, inj['comb_6sigma_d1'], C[2], 'injected 6 sigma comb', b)
a.axvline(jp['D1']['value'], color=C[0], lw=2); a.set_xlabel('D1: comb minus tone at its own fundamental'); a.legend(fontsize=7); a.set_title('D1 responds to a single tone (not specific)', fontsize=9)
b = np.linspace(-20, 45, 60); a = ax[2]; hist(a, zs['sim_d2'], MUT, 'null', b); hist(a, inj['tone_6sigma_d2'], C[1], 'injected 6 sigma tone', b); hist(a, inj['comb_6sigma_d2'], C[2], 'injected 6 sigma comb', b)
a.axvline(jp['D2']['value'], color=C[0], lw=2); a.set_xlabel('D2: best comb minus best single tone anywhere'); a.legend(fontsize=7); a.set_title('D2 separates comb from tone', fontsize=9)
fig.savefig(F + 'fig4_null_specificity.png'); plt.close(fig)
# ---- fig5: limits ; table of limits and of sensitivity against the first look
FL = {0.25: {5: 0.0017, 20: 0.0030, 80: 0.0096}, 0.5: {5: 0.0028, 20: 0.0046, 40: 0.0068, 80: 0.0119}, 1.0: {5: 0.0055, 20: 0.0082, 80: 0.0181}}     # first look, 1 sigma, TT+TE+EE (prereg-1 table)
MATCH = {(r['s'], r['a']): r['match_best_t0_shift'] for r in tr['comb_crude_vs_camb']}
zp, za = np.load(O + 'scan_planck_TTTEEE.npz'), np.load(O + 'scan_all_TTTEEE.npz'); s = zp['s_grid']; ag = list(zp['a_grid']); fig, ax = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
tab['limits'] = []; tab['sensitivity_vs_first_look'] = []
for k, av in enumerate((0.0, 0.25, 0.5)):
    ia = ag.index(av); a = ax[k]
    a.plot(s, 1.96*zp['sigmed'][ia], color=C[0], ls='--', lw=1, label='Planck: sensitivity (1.96 sigma, median t0)'); a.plot(s, zp['limmed'][ia], color=C[0], label='Planck: 95 % limit, median over t0')
    a.plot(s, 1.96*za['sigmed'][ia], color=C[1], ls='--', lw=1, label='Planck+ACT+SPT: sensitivity'); a.plot(s, za['limmed'][ia], color=C[1], label='Planck+ACT+SPT: 95 % limit, median over t0')
    a.plot(s, za['limmax'][ia], color=C[1], lw=0.7, ls=':', label='Planck+ACT+SPT: 95 % limit, worst t0')
    if av in FL: a.plot(list(FL[av]), [2*v for v in FL[av].values()], 'o', color=MUT, ms=5, label='first look: 2 sigma (crude projection)')
    a.set_yscale('log'); a.set_xlabel('scale s'); a.set_title(f'a = {av}', fontsize=9)
    if k == 0: a.set_ylabel('95 % upper limit on |eps|')
    for sv in (5, 10, 20, 30, 40, 60, 80):
        i = int(np.argmin(abs(s - sv)))
        tab['limits'].append(dict(a=av, s=sv, planck_sens=1.96*zp['sigmed'][ia, i], planck_lim_med=zp['limmed'][ia, i], planck_lim_worst=zp['limmax'][ia, i], planck_lim_bayes_t0marg=zp['lim95'][ia, i],
                                  all_sens=1.96*za['sigmed'][ia, i], all_lim_med=za['limmed'][ia, i], all_lim_worst=za['limmax'][ia, i], all_lim_bayes_t0marg=za['lim95'][ia, i], c2=2*np.log(2)*2**(-0.5 - av)))
ax[2].legend(fontsize=6.5, loc='lower right'); fig.savefig(F + 'fig5_limits.png'); plt.close(fig)
for av in (0.25, 0.5, 1.0):
    ia = ag.index(av)
    for sv, old in FL[av].items():
        i = int(np.argmin(abs(s - sv))); mt = MATCH.get((sv, av))
        tab['sensitivity_vs_first_look'].append(dict(a=av, s=sv, first_look_sigma=old, planck_sigma=float(zp['sigmed'][ia, i]), all_sigma=float(za['sigmed'][ia, i]), gain_planck=old/float(zp['sigmed'][ia, i]),
                                                     gain_all=old/float(za['sigmed'][ia, i]), first_look_match=mt, gain_all_effective=(old/mt/float(za['sigmed'][ia, i]) if mt else None), gain_planck_effective=(old/mt/float(zp['sigmed'][ia, i]) if mt else None)))
# ---- fig6: replication
rep = J('replication.json'); fig, ax = plt.subplots(1, 3, figsize=(13, 4.2))
for a, lab in zip(ax, ('T', 'P', 'J')):
    r = rep['points'][lab]; rows = [('Planck TT', r['planck']['TT']), ('Planck TE+EE', r['planck']['TEEE']), ('Planck TT+TE+EE', r['planck']['TTTEEE'])]
    rows += [(k[5:].replace('_', ' ').replace('TTTEEE', 'TT+TE+EE').replace('TEEE', 'TE+EE'), v) for k, v in r['tests'].items() if k.startswith('(ii)') and 'TT' != k[-2:] or k.endswith('TTTEEE')]
    hm = r['tests']['(iii) HM1xHM2 TT vs plik_lite TT l<=1500']; rows.append(('SMICA HM1xHM2 TT (same sky)', dict(eps=hm['eps_HM'], sigma=hm['sigma_HM'])))
    seen = set(); rows = [x for x in rows if not (x[0] in seen or seen.add(x[0]))]
    y = np.arange(len(rows))[::-1]; ref = r['reference']
    a.axvspan(ref['eps'] - ref['sigma'], ref['eps'] + ref['sigma'], color='#cce3fd', lw=0); a.axvline(0, color=MUT, lw=0.8)
    for yy, (nm, v) in zip(y, rows):
        col = C[0] if nm.startswith('Planck') else C[1] if 'ACT' in nm or 'SPT' in nm else C[2]
        a.errorbar(v['eps'], yy, xerr=v['sigma'], fmt='o', color=col, ms=4, lw=1.4, capsize=2)
    a.set_yticks(y); a.set_yticklabels([x[0] for x in rows] if True else [], fontsize=7); a.grid(axis='y', visible=False)
    a.set_xlabel('eps_hat at the fixed point (1 sigma bars)'); a.set_title(f"point {lab}: s = {r['s']:.2f}, t0 = {r['t0']:.2f}, a = {r['a']} : {r['overall']}", fontsize=8.5)
fig.tight_layout(); fig.savefig(F + 'fig6_replication.png'); plt.close(fig)
# ---- fig7: residuals at P
pf = np.load(O + 'posthoc_P_fig.npz'); bv = pf['bval']; fig, ax = plt.subplots(3, 1, figsize=(10, 8))
for a, (nm, sl) in zip(ax, (('TT', slice(0, 215)), ('TE', slice(215, 414)), ('EE', slice(414, 613)))):
    x = bv[sl]; r = pf['resid'][sl]/pf['sd'][sl]; t = pf['eps_pol']*pf['tmpl'][sl]/pf['sd'][sl]
    a.plot(x, r, '.', color=MUT, ms=3, label='plik_lite residual / sigma (diagonal)'); a.plot(x, t, color=C[1], lw=1.2, label='comb at point P with the polarisation amplitude eps = -0.0158')
    a.set_ylabel(nm + ' residual / sigma'); a.set_ylim(-4, 4)
ax[0].legend(fontsize=7, ncol=2); ax[-1].set_xlabel('multipole l (bin centre)'); ax[0].set_title('Polarisation fluctuation P (not replicated): template against Planck residuals', fontsize=9, loc='left')
fig.savefig(F + 'fig7_point_P.png'); plt.close(fig)
# ---- fig8: tone limits
ph = J('posthoc.json')['tone_limits']; fig, a = plt.subplots(figsize=(7.5, 4))
for k, (nm, col) in enumerate((('Planck', C[0]), ('Planck+ACT+SPT', C[1]))):
    a.plot(ph['omega'], ph[nm]['UL95'], color=col, lw=1.2, label=f'{nm}: 95 % limit on A_log (this pipeline)'); a.plot(ph['omega'], 2*np.array(ph[nm]['sigma_A']), color=col, lw=1, ls='--', label=f'{nm}: 2 sigma sensitivity')
a.axhline(0.038, color=MUT, lw=0.8, ls=':'); a.text(3.2, 0.0395, 'Planck, frequency-marginalised (Peng & Piao 2025): 0.038', fontsize=7, color=MUT)
a.axhline(0.029, color=MUT, lw=0.8, ls=':'); a.text(3.2, 0.0255, 'Planck+SPT+ACT (Peng & Piao 2025): 0.029', fontsize=7, color=MUT)
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('log-frequency omega'); a.set_ylabel('single-tone amplitude A_log'); a.legend(fontsize=7, loc='lower right'); fig.savefig(F + 'fig8_tone_limits.png'); plt.close(fig)
tab['tone_limits_bands'] = {nm: {f'{lo}-{hi}': dict(median_UL95=float(np.median(np.array(ph[nm]['UL95'])[(np.array(ph['omega']) >= lo) & (np.array(ph['omega']) <= hi)])), max_UL95=float(np.max(np.array(ph[nm]['UL95'])[(np.array(ph['omega']) >= lo) & (np.array(ph['omega']) <= hi)])),
                             median_2sigma=float(np.median(2*np.array(ph[nm]['sigma_A'])[(np.array(ph['omega']) >= lo) & (np.array(ph['omega']) <= hi)]))) for lo, hi in ((3, 10), (10, 30), (30, 60), (60, 100), (3, 100))} for nm in ('Planck', 'ACT+SPT', 'Planck+ACT+SPT')}
json.dump(tab, open(O + 'summary_tables.json', 'w'), indent=1, default=float)
print('limits'); [print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()}) for r in tab['limits']]
print('sens'); [print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}) for r in tab['sensitivity_vs_first_look']]
for k, v in tab['scans'].items(): print(k, 'p', v['p_global'], 'z', round(v['best']['z'], 2), 'D1 p', round(v['p_D1'], 3), 'D2', round(v['D2'], 2), 'p', round(v['p_D2'], 3), 'tone p', round(v['p_tone'], 3), 'chi2', round(v['chi2'], 1), round(v['chi2_proj'], 1), v['dof'])
