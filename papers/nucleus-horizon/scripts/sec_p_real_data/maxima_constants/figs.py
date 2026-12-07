import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
L = lambda p: json.load(open('out/'+p))
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': 0.3, 'axes.spines.top': False, 'axes.spines.right': False})
C = {'u': '#2a6fb0', 'o': '#c8553d', 'z': '#3a3a3a', 'g': '#5a9e6f'}
# fig 1
D2, D1, an, Z = L('dense_b2.json'), L('dense_b1.json'), L('analytic.json')['rice'], L('zeta.json')
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for D, c, lab in ((D2, C['u'], 'unitary (circular ensemble, N = 400, 200 matrices)'), (D1, C['o'], 'orthogonal')):
    k = np.array([float(x) for x in D['kappa']]); v = np.array([d['v_max_x_kappa'][0] for d in D['kappa'].values()]); e = np.array([d['v_sem'][0] for d in D['kappa'].values()])
    ax[0].errorbar(k, v, e, fmt='o-', ms=3, lw=1, color=c, label=lab)
    dd = np.array([d['d_max_x_kappa'][0] for d in D['kappa'].values()]); ax[1].errorbar(k, dd, [d['d_sem'][0] for d in D['kappa'].values()], fmt='o-', ms=3, lw=1, color=c, label=lab)
ka = [1, 1.5, 2, 3, 4, 5, 6, 8, 10]
for b, c in ((2, C['u']), (1, C['o'])):
    ax[0].plot(ka, [an['beta%d|%g' % (b, k)]['v_eq'] for k in ka], '--', color=c, lw=1, label='Rice formula, exact form factor' if b == 2 else None)
    ax[1].plot(ka, [an['beta%d|%g' % (b, k)]['d_inf'] for k in ka], '--', color=c, lw=1)
for lab, mk in (('first 1.75e6 zeros, heights 6e5 to 1e6', 's'), ('zeros 1e22+1..1e22+1e4', '^')):
    r = Z['sets'][lab]['res']; k = [float(x) for x in r]
    ax[0].errorbar(k, [r[x]['max_x_kappa']['v_eq'] for x in r], [r[x]['v_eq_block_sem'] for x in r], fmt=mk, ms=4, color=C['z'], mfc='none', label='zeta zeros: ' + ('heights 6e5 to 1e6' if mk == 's' else 'near zero number 1e22'))
    ax[1].plot(k, [r[x]['max_x_kappa']['d_inf'] for x in r], mk, ms=4, color=C['z'], mfc='none')
ax[0].axhline(5**.5/np.pi, color='k', lw=0.6); ax[0].text(9.2, 0.716, 'sqrt(5)/pi', fontsize=8); ax[1].axhline(42**.5/(2*np.pi), color='k', lw=0.6); ax[1].text(8.6, 1.037, 'sqrt(42)/(2 pi)', fontsize=8)
ax[0].set(xlabel='overlap kappa = Gamma / spacing', ylabel='maxima per level x kappa  (= maxima per width Gamma)', title='Equal-weight time delay', xlim=(0, 12.5), ylim=(0.2, 0.85)); ax[0].legend(fontsize=7, loc='lower right')
ax[1].set(xlabel='overlap kappa', title='Width-derivative shape (determinant delay, many weak ports)', xlim=(0, 12.5), ylim=(0.4, 1.25))
fig.tight_layout(); fig.savefig('figs/fig1_constant_vs_overlap.png', dpi=160); plt.close(fig)
# fig 2: M convergence
R = {e: L('rmt_%s.json' % e) for e in ('CUE', 'COE')}; MS = [1, 2, 5, 10, 20, 50, 100]
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for j, (pre, ttl) in enumerate((('P_', 'Absorption summed over M weak ports or positions'), ('d_', 'Determinant delay, M weak ports, loss dominated'))):
    for e, b, c in (('CUE', 2, C['u']), ('COE', 1, C['o'])):
        for k, ls, mk in ((3, '-', 'o'), (8, ':', 's')):
            d = R[e]['kappa'][str(float(k))]
            ax[j].errorbar(MS, [d['max_per_level_times_kappa'][pre+str(m)] for m in MS], [d['sem'][pre+str(m)] for m in MS], fmt=mk, ms=4, color=c, mfc='none' if k == 8 else c, label='%s, kappa = %d: simulation' % ('unitary' if b == 2 else 'orthogonal', k))
            ax[j].plot(MS + [200, 500], [an['beta%d|%g' % (b, k)][pre+str(m)] for m in MS + [200, 500]], ls, color=c, lw=1)
    ax[j].set(xscale='log', xlabel='M', title=ttl)
ax[0].set_ylabel('maxima per width'); ax[0].axhline(3**.5/np.pi, color='k', lw=0.5); ax[0].axhline(5**.5/np.pi, color='k', lw=0.5); ax[1].axhline(30**.5/(2*np.pi), color='k', lw=0.5); ax[1].axhline(42**.5/(2*np.pi), color='k', lw=0.5)
ax[0].legend(fontsize=7); ax[0].text(1, 0.716, 'sqrt(5)/pi', fontsize=7); ax[0].text(120, 0.554, 'sqrt(3)/pi', fontsize=7); ax[1].text(100, 0.875, 'sqrt(30)/(2 pi)', fontsize=7); ax[1].text(1, 1.035, 'sqrt(42)/(2 pi)', fontsize=7)
fig.tight_layout(); fig.savefig('figs/fig2_ports.png', dpi=160); plt.close(fig)
# fig 3: ACF and systematics
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
x = np.linspace(0, 6, 300); ax[0].plot(x, (1-x*x)/(1+x*x)**2, 'k-', lw=1, label='(1 - x^2)/(1 + x^2)^2'); ax[0].plot(x, 1/(1+x*x), 'k:', lw=1, label='Lorentzian (cross section)')
for e, c in (('CUE', C['u']), ('COE', C['o'])):
    a = np.array(R[e]['kappa']['4.0']['acf']['v_eq']); ax[0].plot(np.arange(len(a))/24, a/a[0], '.', ms=3, color=c, label='%s simulation, kappa = 4' % ('unitary' if e == 'CUE' else 'orthogonal'))
ax[0].set(xlabel='lag / Gamma', title='Autocorrelation of the equal-weight delay'); ax[0].legend(fontsize=7)
lim = L('analytic.json')['limits']
for p, lab in ((0, 'cross section (0.551)'), (1, 'equal-weight delay (0.712)'), (2, 'determinant delay, few ports (0.872)')):
    g = lim['p%d' % p]['grid']; xs = np.array([float(k) for k in g]); ax[1].plot(xs, np.array(list(g.values()))/lim['p%d' % p]['closed'], 'o-', ms=3, lw=1, label=lab)
ax[1].set(xscale='log', xlabel='frequency step / Gamma', ylabel='counted maxima / true maxima', title='Bias from the frequency step (Gaussian limit, exact)'); ax[1].legend(fontsize=7)
G = L('gp_1.json')['p1_step_noise']
for snr, mk in ((1e4, 'o'), (1e3, 's'), (1e2, '^'), (10, 'v')):
    ks = [k for k in G if k.endswith('snr=%g' % snr)]; xs = [float(k.split(',')[0].split('=')[1]) for k in ks]
    ax[2].plot(xs, [G[k]['formula']/G[k.split(',')[0]+',snr=inf']['formula'] for k in ks], '-', lw=1, color='gray'); ax[2].plot(xs, [G[k]['sim']/G[k.split(',')[0]+',snr=inf']['sim'] for k in ks], mk, ms=4, label='signal/noise variance = %g' % snr)
ax[2].set(xscale='log', yscale='log', xlabel='frequency step / Gamma', ylabel='count with noise / count without', title='Noise bias (equal-weight delay); lines: formula'); ax[2].legend(fontsize=7)
fig.tight_layout(); fig.savefig('figs/fig3_acf_systematics.png', dpi=160); plt.close(fig)
# fig 4: data
rows = []
for nm, f in (('D1 cuboid room', 'room_D1.json'), ('D2 classroom', 'room_D2.json')):
    for b, d in L(f)['bands'].items():
        r = d['result']
        if r.get('usable'): rows.append(('%s %s Hz' % (nm, b), r))
for b, r in L('em_E1.json').items(): rows.append(('E1 cavity %s' % b, r))
E2 = L('em_E2.json')
for k in ('a_S21', 'b_S11_stirred', 'c_S11_raw'): rows.append(('E2 chamber %s' % k[2:], E2[k]))
for b, r in L('em_E3.json').items():
    if r.get('usable'): rows.append(('E3 one port %s' % b, r))
fig, ax = plt.subplots(1, 3, figsize=(12, 4.6), sharey=True); y = np.arange(len(rows))[::-1]
for j, (s, ttl) in enumerate((('S1', 'maxima of |H|^2 x Gamma'), ('S2', 'maxima of group delay x Gamma'), ('S3', 'ratio (no Gamma needed)'))):
    for yi, (lab, r) in zip(y, rows):
        if r['pred_'+s] != r['pred_'+s] or r['pred_'+s] is None: continue
        tol = r.get('tol_'+s, 0.03); ax[j].errorbar(r[s]/r['pred_'+s], yi, xerr=r[s+'_stat']/r['pred_'+s], fmt='o', ms=4, color=C['u'], capsize=2)
        ax[j].plot([1-tol, 1+tol], [yi, yi], '-', color='gray', lw=4, alpha=0.3)
        if s != 'S3': ax[j].plot(r['surrogate_measured_envelope'][j]/r['pred_'+s], yi, 'x', color=C['o'], ms=5)
    ax[j].axvline(1, color='k', lw=0.6); ax[j].set(title=ttl, xlabel='measured / pre-registered prediction', xlim=(0.8, 1.2))
ax[0].set_yticks(y); ax[0].set_yticklabels([r[0] for r in rows], fontsize=7)
fig.suptitle('Public data against the pre-registered values (grey: tolerance; crosses: envelope surrogate)', fontsize=9); fig.tight_layout(); fig.savefig('figs/fig4_data.png', dpi=160); plt.close(fig)
# fig 5: D1 test 3
d = L('room_D1.json')['bands']; fig, ax = plt.subplots(1, 2, figsize=(9, 3.5))
for b, c in zip(d, ('#2a6fb0', '#5a9e6f', '#c8553d')):
    ax[0].plot(d[b]['test3']['lag'], d[b]['test3']['acf'], '-', color=c, lw=1.2, label='%s Hz' % b); ax[1].plot(d[b]['t_E'], d[b]['E_db'], '-', color=c, lw=1, label='%s Hz, T60 = %.2f s' % (b, d[b]['T60']))
x = np.linspace(0, 4, 200); ax[0].plot(x, 1/(1+x*x), 'k:', label='uncorrelated levels'); ax[0].plot(x, (1-x*x)/(1+x*x)**2, 'k--', label='rigid levels, equal weights')
ax[0].set(xlabel='lag / Gamma', title='D1: autocorrelation of the energy summed over 2023 receivers'); ax[0].legend(fontsize=7); ax[1].set(xlabel='time (s)', ylabel='dB', title='D1: band energy decay', ylim=(-80, 2)); ax[1].legend(fontsize=7)
fig.tight_layout(); fig.savefig('figs/fig5_cuboid_test3.png', dpi=160); plt.close(fig)
print('ok', len(rows))
