"""Figures of Section 5 from data/s05_nucleus/spectra/results.json. Usage: plots.py [output dir]  (default data/s05_nucleus/spectra/fig)"""
import sys, os, json, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
DS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'data', 's05_nucleus', 'spectra'); R = json.load(open(os.path.join(DS, 'results.json'))); FIG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(DS, 'fig'); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({'font.size': 8, 'axes.grid': True, 'grid.alpha': 0.25, 'lines.linewidth': 1.1, 'legend.fontsize': 6.5})
C = dict(GOE='#1b6ca8', GUE='#c0392b', Poisson='#777777', data='#111111', berry='#2e8b57')
def save(f, name):
    f.tight_layout(); f.savefig(os.path.join(FIG, name + '.pdf')); f.savefig(os.path.join(FIG, name + '.png'), dpi=170); plt.close(f)
sc = np.linspace(0.05, 3.95, 40); sf = np.linspace(0, 4, 400)
goe = math.pi/2*sf*np.exp(-math.pi*sf**2/4); gue = 32/math.pi**2*sf**2*np.exp(-4*sf**2/math.pi)
T = R['theory']; L = np.array(T['L']); tau = np.array(T['tau'])
def surm(ax):
    ax.plot(sf, goe, color=C['GOE'], label='Wigner GOE'); ax.plot(sf, gue, color=C['GUE'], label='Wigner GUE'); ax.plot(sf, np.exp(-sf), color=C['Poisson'], ls='--', label='Poisson')
# ---- fig 1: NNSD
f, ax = plt.subplots(2, 4, figsize=(12, 5.2)); ax = ax.ravel()
items = [('U-238 s-wave 0-2.5 keV (N=114)', R['U238']['0-2.5keV']['nnsd']['hist']), ('U-238 s-wave 0-10 keV (N=464)', R['U238']['0-10keV']['nnsd']['hist']),
         ('zeta zeros n=1..10^6', R['zeros']['all_1e6']['nnsd']['hist']), ('zeta zeros n=10^12+1..+10^4', R['zeros']['n=1e12+1..1e12+1e4']['nnsd']['hist']),
         ('GOE N=2000 x 200 (central half)', R['GOE']['hist']), ('GUE N=2000 x 200 (central half)', R['GUE']['hist'])]
for k in ('a=0.1_lo', 'a=1_lo'):
    if k in R['bridge']: items.append((f"bridge A_a zeros, {k.split('_')[0]}, t in [5000, 20100]", R['bridge'][k]['A']['nnsd']['hist']))
for a_, (ttl, h) in zip(ax, items):
    a_.bar(sc, h, width=0.1, color='#cccccc', edgecolor='#888888', linewidth=0.3); surm(a_); a_.set_title(ttl, fontsize=8); a_.set_xlabel('s'); a_.set_xlim(0, 3.5)
ax[0].legend(); ax[0].set_ylabel('P(s)'); save(f, 'spectra_nnsd')
# ---- fig 2: U-238 Sigma2 and Delta3 with MC bands
f, ax = plt.subplots(2, 2, figsize=(9, 6.2))
for j, w in enumerate(('0-2.5keV', '0-10keV')):
    u = R['U238'][w]; Lu = np.array(u['L'])
    for i, key in enumerate(('sigma2', 'delta3')):
        a_ = ax[i, j]
        for k in ('GOE', 'GUE'):
            m = np.array(u['mc_curves'][k][key + '_mean']); s = np.array(u['mc_curves'][k][key + '_std'])
            a_.fill_between(Lu, m - s, m + s, color=C[k], alpha=0.18); a_.plot(Lu, m, color=C[k], label=f'{k}, same N and refit (mean, 1 sd)')
        a_.plot(L, T[key + '_GOE'], color=C['GOE'], ls=':', label='GOE, N to infinity'); a_.plot(L, T[key + '_GUE'], color=C['GUE'], ls=':', label='GUE, N to infinity')
        a_.plot(Lu, u[key], 'o-', ms=2.5, color=C['data'], label=f"U-238 {w}, N={u['N']}")
        a_.set_xlabel('L'); a_.set_ylabel({'sigma2': r'$\Sigma^2(L)$', 'delta3': r'$\Delta_3(L)$'}[key]); a_.set_title(f'U-238 s-wave, {w}', fontsize=8)
        a_.set_ylim(0, {'sigma2': 2.2, 'delta3': 0.7}[key])
ax[0, 0].legend(); save(f, 'spectra_u238_rigidity')
# ---- fig 3: ensembles vs theory
f, ax = plt.subplots(1, 3, figsize=(12, 3.4))
for k in ('GOE', 'GUE'):
    ax[0].errorbar(L, R[k]['sigma2'], yerr=R[k]['sigma2_err'], fmt='o', ms=2, color=C[k], label=f'{k} sampled'); ax[0].plot(L, T['sigma2_' + k], color=C[k], label=f'{k} exact (N to infinity)')
    ax[1].errorbar(L, R[k]['delta3'], yerr=R[k]['delta3_err'], fmt='o', ms=2, color=C[k]); ax[1].plot(L, T['delta3_' + k], color=C[k])
    ax[2].plot(tau, R[k]['K'], color=C[k], lw=0.6); ax[2].plot(tau, T['K_' + k], color=C[k], ls='--')
ax[0].set_ylabel(r'$\Sigma^2(L)$'); ax[1].set_ylabel(r'$\Delta_3(L)$'); ax[2].set_ylabel(r'$K(\tau)$'); ax[0].set_xlabel('L'); ax[1].set_xlabel('L'); ax[2].set_xlabel(r'$\tau$'); ax[2].set_ylim(0, 1.4); ax[0].legend()
ax[1].set_title('reference ensembles, N=2000, 200 samples, central 1000 levels', fontsize=8); save(f, 'spectra_reference_ensembles')
# ---- fig 4: zeros saturation
Z = R['zeros']; names = [k for k in Z if k != 'all_1e6']; cols = ['#8e44ad', '#2e8b57', '#d35400', '#1b6ca8', '#c0392b']
f, ax = plt.subplots(1, 2, figsize=(11, 4))
LXa = np.array(Z[names[0]]['LX'])
ax[0].plot(LXa, Z[names[0]]['sigma2_gue_X'], 'k--', label='GUE')
for nm, c in zip(names, cols):
    z = Z[nm]; ax[0].plot(LXa, z['sigma2_X'], color=c, lw=0.9, label=f"{nm}: log(E/2pi)={z['logE2pi']:.2f}, L_max={z['L_max_berry']:.1f}")
    ax[0].plot(LXa, z['sigma2_berry_X'], color=c, lw=0.6, ls=':')
    ax[1].plot(z['LD'], z['delta3'], 'o-', ms=2.5, color=c, lw=0.9); ax[1].plot(z['LD'], z['delta3_berry'], color=c, lw=0.6, ls=':')
ax[1].plot(Z[names[0]]['LD'], Z[names[0]]['delta3_gue'], 'k--', label='GUE'); ax[1].plot([], [], 'k:', label="Berry's prime-sum formula")
ax[0].plot([], [], 'k:', label="Berry's prime-sum formula (same colour)")
ax[0].set_xlabel('L'); ax[0].set_ylabel(r'$\Sigma^2(L)$'); ax[1].set_xlabel('L'); ax[1].set_ylabel(r'$\Delta_3(L)$'); ax[0].set_ylim(0, 1.0); ax[0].legend(loc='lower right'); ax[1].legend()
ax[0].set_title('zeta zeros: number variance, saturation and prime oscillations', fontsize=8); save(f, 'spectra_zeros_saturation')
# ---- fig 5: form factors
f, ax = plt.subplots(1, 3, figsize=(12.5, 3.6))
ax[0].plot(tau, T['K_GOE'], color=C['GOE'], ls='--', label='GOE'); ax[0].plot(tau, T['K_GUE'], color=C['GUE'], ls='--', label='GUE')
for nm, c in zip(names, cols):
    if '1e21' in nm: continue
    ax[0].plot(tau, Z[nm]['K'], color=c, lw=0.5, label='zeros ' + nm)
ax[0].set_ylim(0, 1.6); ax[0].set_xlabel(r'$\tau$'); ax[0].set_ylabel(r'$K(\tau)$'); ax[0].legend(); ax[0].set_title('zeros: blocks of 1000, Hann taper', fontsize=8)
z = Z['n=1e12+1..1e12+1e4']; tf = np.array(z['K_fine_tau']); ax[1].semilogy(tf, np.maximum(z['K_fine'], 1e-4), color='#d35400', lw=0.4)
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
    for r in (1, 2, 3):
        tp = r*math.log(p)/z['logE2pi']
        if tp < 0.16: ax[1].axvline(tp, color='#1b6ca8' if r == 1 else '#999999', lw=0.4, alpha=0.7)
ax[1].set_xlim(0, 0.16); ax[1].set_ylim(1e-4, 30); ax[1].set_xlabel(r'$\tau$'); ax[1].set_title(r'zeros near n=10^12: K at small $\tau$; lines at $\tau = r\,\log p/\log(E/2\pi)$', fontsize=8)
ax[2].plot(tau, T['K_GOE'], color=C['GOE'], ls='--', label='GOE'); ax[2].plot(tau, T['K_GUE'], color=C['GUE'], ls='--', label='GUE')
for w, c in (('0-2.5keV', '#888888'), ('0-10keV', '#111111')):
    u = R['U238'][w]; ax[2].plot(u['K_tau'], u['K_smooth'], color=c, label=f"U-238 {w} (N={u['N']}), boxcar 0.22")
ax[2].set_ylim(0, 1.8); ax[2].set_xlabel(r'$\tau$'); ax[2].legend(); ax[2].set_title('U-238: single block, smoothed', fontsize=8); save(f, 'spectra_form_factor')
# ---- fig 6: bridge spectra
B = R['bridge']; f, ax = plt.subplots(2, 3, figsize=(12.5, 6.6)); ac = {0: '#000000', 0.1: '#8e44ad', 0.5: '#2e8b57', 1.0: '#d35400', 2.0: '#1b6ca8'}
for j, win in enumerate(('lo', 'hi')):
    ax[j, 0].plot(L, T['sigma2_GUE'], 'k--', lw=0.7, label='GUE')
    for k in sorted(B, key=lambda s: B[s]['a']):
        b = B[k]
        if b['window'] != win: continue
        c = ac[float(b['a'])]
        ax[j, 0].plot(L, b['A']['sigma2'], 'o-', ms=2, color=c, label=f"A zeros, a={b['a']:g}")
        if 'B' in b:
            ax[j, 0].plot(L, b['B']['sigma2'], 's', ms=2, mfc='none', color=c)
            ax[j, 0].plot(L, b['pred']['sigma2'], ':', color=c)
        ax[j, 1].plot(L, b['A']['delta3'], 'o-', ms=2, color=c, label=f"a={b['a']:g}")
        ax[j, 2].plot(tau, b['A']['K'], color=c, lw=0.5, label=f"a={b['a']:g}")
    ax[j, 1].plot(L, T['delta3_GUE'], 'k--', lw=0.7, label='GUE'); ax[j, 1].axhline(1/12, color='#999999', lw=0.7, ls='-.', label='picket fence 1/12')
    ax[j, 2].plot(tau, T['K_GUE'], 'k--', lw=0.7); ax[j, 2].set_yscale('log'); ax[j, 2].set_ylim(1e-4, 3)
    rng_ = 't in [5000, 20100]' if win == 'lo' else 't in [10^6, 10^6+10^4]'
    ax[j, 0].set_title(f'{rng_}: o A_a, squares B_a, dotted = prediction', fontsize=7.5)
    ax[j, 0].set_ylabel(r'$\Sigma^2(L)$'); ax[j, 1].set_ylabel(r'$\Delta_3(L)$'); ax[j, 2].set_ylabel(r'$K(\tau)$')
    for i in range(2): ax[j, i].set_xlabel('L')
    ax[j, 2].set_xlabel(r'$\tau$'); ax[j, 0].legend(ncol=2); ax[j, 1].legend(ncol=2); ax[j, 0].set_ylim(0, 0.75)
save(f, 'spectra_bridge')
# ---- fig 7: bridge NNSD and r versus a
f, ax = plt.subplots(1, 3, figsize=(12.5, 3.6)); edges = np.linspace(0, 4, 41)
for k in sorted(B, key=lambda s: B[s]['a']):
    b = B[k]
    if b['window'] != 'lo' or 'B' not in b: continue
    c = ac[float(b['a'])]; ax[0].step(sc, b['A']['nnsd']['hist'], where='mid', color=c, label=f"A, a={b['a']:g}"); ax[1].step(sc, b['B']['nnsd']['hist'], where='mid', color=c, label=f"B, a={b['a']:g}")
for i in (0, 1): ax[i].plot(sf, gue, 'k--', lw=0.7, label='Wigner GUE'); ax[i].set_xlim(0, 2.5); ax[i].set_xlabel('s'); ax[i].legend(); ax[i].set_ylabel('P(s)')
for win, mk in (('lo', 'o'), ('hi', 's')):
    ks = [k for k in sorted(B, key=lambda s: B[s]['a']) if B[k]['window'] == win and 'B' in B[k]]
    xs = [B[k]['a_in_mean_spacings'] for k in ks]
    ax[2].plot(xs, [B[k]['A']['r'] for k in ks], mk + '-', color='#c0392b', label=f'A zeros, {win} window'); ax[2].plot(xs, [B[k]['B']['r'] for k in ks], mk + '--', color='#1b6ca8', mfc='none', label=f'B zeros, {win} window')
ax[2].axhline(0.5996, color='k', ls=':', lw=0.7); ax[2].axhline(1.0, color='#999999', ls='-.', lw=0.7); ax[2].set_xscale('log'); ax[2].set_xlabel(r'$a\,\log(t/2\pi)/2\pi$ (a in mean spacings)'); ax[2].set_ylabel(r'$\langle r\rangle$'); ax[2].legend()
save(f, 'spectra_bridge_nnsd_r')
print('figures written')
