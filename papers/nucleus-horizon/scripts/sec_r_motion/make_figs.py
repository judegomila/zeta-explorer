"""Figures of the motion study (reads ../data, writes ../figs). Needs matplotlib:
   ../../.venv-plot/bin/python make_figs.py"""
import os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True); F = os.path.join(D, 'fig'); os.makedirs(F, exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 140, 'savefig.bbox': 'tight', 'axes.grid': True, 'grid.alpha': 0.25, 'grid.linewidth': 0.5})
C = ['#2b6cb0', '#c05621', '#2f855a', '#805ad5', '#4a5568', '#b7791f']
J = lambda n: json.load(open(os.path.join(D, n)))

# fig 1: trajectories
tr = np.load(os.path.join(D, 'tracks.npz'), allow_pickle=True); ts = tr['ts']; ev = J('tracks_events.json')
fig, ax = plt.subplots(1, 2, figsize=(9.6, 5.4), gridspec_kw={'width_ratios': [2.2, 1]})
tt, xx = [], []
for t, r in zip(ts, tr['real']):
    r = r[r < 150]; tt += [t]*len(r); xx += list(r)
ax[0].plot(tt, xx, ',', color='0.15')
tc_, xc_, bc_ = [], [], []
for t, c in zip(ts, tr['cplx']):
    c = c[c.real < 150]; tc_ += [t]*len(c); xc_ += list(c.real); bc_ += list(c.imag)
ax[0].plot(tc_, xc_, ',', color=C[1])
for e in ev:
    if e['x_c'] < 150: ax[0].plot(e['t_c'], e['x_c'], 'o', ms=3.5, mfc='none', color=C[1])
ax[0].axvline(0, color=C[0], lw=0.8); ax[0].set_xlim(-6, 1); ax[0].set_ylim(20, 150)
ax[0].set_xlabel('heat-flow time $t$'); ax[0].set_ylabel(r'Re $z$   ($z = 2\gamma$ at $t = 0$)')
ax[0].set_title('Zeros of $H_t$: real (black), conjugate pairs (orange, real part); circles: collisions', fontsize=8.5)
sc = ax[1].scatter(tc_, bc_, s=0.4, c=xc_, cmap='viridis')
tg = np.linspace(-6, 0, 200)
ax[1].set_xlabel('$t$'); ax[1].set_ylabel('Im $z$ of the upper member'); ax[1].set_xlim(-6, 0)
ax[1].set_title('Height above the line; near a collision Im $z=\\sqrt{2(t_c-t)}$', fontsize=8.5)
for e in ev[:3]:
    if e['x_c'] < 150:
        tg = np.linspace(e['t_c'] - 1.2, e['t_c'], 100); ax[1].plot(tg, np.sqrt(2*(e['t_c'] - tg)), color='0.4', lw=0.7, ls='--')
fig.savefig(os.path.join(F, 'mot_fig1_tracks.png')); plt.close(fig)

# fig 2: freezing forward, falling backward
ff = J('flow_fwd.json'); fb = J('flow_bwd.json'); zf = np.load(os.path.join(D, 'flow_fwd.npz'))
def rho(x, t): return np.log(x/(4*np.pi))/(4*np.pi) + t/(16*x)
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.3))
for k, t in enumerate([0.0, 0.2, 1.0, 5.0]):
    z = zf['t%g' % t]; z = z[z > 200]; s = np.diff(z)*rho(0.5*(z[1:]+z[:-1]), t)
    ax[0].hist(s, bins=np.linspace(0, 2.4, 49), histtype='step', color=C[k], label='t = %g' % t, density=True)
ax[0].set_xlabel('normalised gap'); ax[0].set_ylabel('density'); ax[0].legend(frameon=False); ax[0].set_ylim(0, 6)   # the t = 5 peak (height 20) is cut
ax[0].set_title('Forward: gaps equalise', fontsize=9)
tv = [v['t'] for v in ff.values()]; vv = [v['var_s'] for v in ff.values()]
tvb = [v['t'] for v in fb.values() if v['t'] > -0.03]; vvb = [v['var_s'] for v in fb.values() if v['t'] > -0.03]
ax[1].semilogy(tv, vv, 'o-', color=C[0], ms=3); ax[1].semilogy(tvb, vvb, 's', color=C[1], ms=3)
ax[1].set_xlabel('$t$'); ax[1].set_ylabel('variance of normalised gaps'); ax[1].set_title('Gap variance (zeros with $200<x<2010$)', fontsize=9)
low = [x for x in J('collisions_low.json') if x['t_c'] is not None]
tcs = np.sort(np.unique(np.round([x['t_c'] for x in low if x['k'] <= 648 and x['t_c'] > -0.5], 7)))[::-1]
ax[2].step(tcs, 2*np.arange(1, len(tcs)+1)/649, where='post', color=C[1], label='exact collision times (first 649 zeros), $t>-0.5$')
tb = [v['t'] for v in fb.values()]; nb = [1 - v['n_real_le_2000']/649 for v in fb.values()]
ax[2].plot(tb, nb, 'o', color=C[0], ms=3, label='1 - (real zeros below $x=2000$)/649')
ax[2].set_xlim(-1.05, 0); ax[2].set_ylim(0, 0.6); ax[2].set_xlabel('$t$'); ax[2].set_ylabel('fraction off the line'); ax[2].legend(frameon=False, fontsize=7)
ax[2].set_title('Backward: pairs leave the line', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(F, 'mot_fig2_freeze_fall.png')); plt.close(fig)

# fig 3: drift and mode decay
an = J('analysis.json'); z0 = zf['t0']
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
tsf = [0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0]; ms = []
for t in tsf:
    z = zf['t%g' % t]; n = min(len(z), len(z0)); ms.append((z[:n] - z0[:n])[100:640].mean())
ax[0].plot(tsf, ms, 'o', color=C[0], label='mean shift of zeros 101..640')
ax[0].plot([0, 5], [0, -5*np.pi/4], color=C[1], lw=0.9, label=r'$-\pi t/4$')
ax[0].set_xlabel('$t$'); ax[0].set_ylabel('shift in $x$'); ax[0].legend(frameon=False); ax[0].set_title('Uniform inward drift', fontsize=9)
md = an['mode_decay']
for k, t in enumerate([0.1, 0.2, 0.5, 1.0]):
    r = [m for m in md if m['t'] == t and m['theta_lo'] > 0.5]
    th = [0.5*(m['theta_lo'] + m['theta_hi']) for m in r]
    ax[1].semilogy(th, [m['measured'] for m in r], 'o', color=C[k], ms=3.5, label='t = %g' % t)
    ax[1].semilogy(th, [m['linear_prediction'] for m in r], '-', color=C[k], lw=0.9)
ax[1].set_xlabel(r'mode angle $\theta$ (per zero)'); ax[1].set_ylabel('power at $t$ / power at 0'); ax[1].legend(frameon=False, ncol=2, fontsize=7)
ax[1].set_title(r'Relaxation of fluctuations; lines: $\exp(-2t\rho^2(2\pi\theta-\theta^2))$', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(F, 'mot_fig3_drift_modes.png')); plt.close(fig)

# fig 4: delay as slowness; approach to a zero against approach to a horizon
dp = np.load(os.path.join(D, 'delay_profiles.npz')); dj = J('delay.json')
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.3))
for k, a in enumerate([0.5, 0.25, 0.05]):
    ax[0].semilogy(dp['ts'], dp['a%g' % a], color=C[k], lw=0.9, label='a = %g' % a)
ax[0].set_xlabel('$t$'); ax[0].set_ylabel(r'$\tau_a(t)$'); ax[0].legend(frameon=False); ax[0].set_title(r'Delay: Lorentzians of area $2\pi$, height $2/a$', fontsize=9)
ap = dj['approach']; dl = [r['delta'] for r in ap]
ax[1].semilogx(dl, [r['schwarzschild_null'] for r in ap], 'k-o', ms=3, label=r'Schwarzschild: $t/r_s$ to reach $r_s(1+\delta)$ from $3r_s$')
for k, a in enumerate([0.25, 0.05, 0.01]):
    ax[1].semilogx(dl, [r['model_a%g' % a] for r in ap], '-s', ms=3, color=C[k], label=r'model: $\int_{\gamma_1-1}^{\gamma_1-\delta}\tau_a$, a = %g' % a)
ax[1].invert_xaxis(); ax[1].set_xlabel(r'distance $\delta$ to the surface / to the zero'); ax[1].set_ylabel('accumulated delay'); ax[1].legend(frameon=False, fontsize=6.5)
ax[1].set_title('Logarithmic divergence against saturation', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(F, 'mot_fig4_delay.png')); plt.close(fig)

# fig 5: motion in thickness against the heat flow
th = J('thickness.json')['levels_vs_heat']; lv = np.load(os.path.join(D, 'levels.npz'))
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
a_ = [r['a'] for r in th]
ax[0].loglog(a_, [r['rms_shift_from_zeros'] for r in th], 'o-', color=C[0], ms=3, label=r'rms $|t_n(a)-\gamma_n|$')
ax[0].loglog(a_, [r['rms_diff_level_minus_heat'] for r in th], 's-', color=C[1], ms=3, label=r'rms $|t_n(a)-\gamma_n(t{=}2a^2)|$')
ax[0].loglog(a_, [0.4*a**2 for a in a_], ':', color=C[0], lw=0.8); ax[0].loglog(a_, [1.0*a**4 for a in a_], ':', color=C[1], lw=0.8)
ax[0].set_xlabel('thickness $a$'); ax[0].legend(frameon=False, fontsize=7); ax[0].set_title('Levels of the model move as the heat flow at $t=2a^2$ (dotted: $a^2$, $a^4$)', fontsize=8)
ax[1].plot(a_, [r['gapvar_levels'] for r in th], 'o-', color=C[0], ms=3, label='levels $t_n(a)$')
ax[1].plot(a_, [r['gapvar_heat'] for r in th], 's--', color=C[1], ms=3, label='heat-flow zeros at $t=2a^2$')
ax[1].set_xlabel('thickness $a$'); ax[1].set_ylabel('variance of normalised gaps'); ax[1].legend(frameon=False, fontsize=7); ax[1].set_title('Both regularise the spacing', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(F, 'mot_fig5_thickness.png')); plt.close(fig)

# fig 6: Rindler consistency test
aa = np.array([0.01, 0.05, 0.1, 0.25, 0.5, 1.0]); V = np.array([1249.2704311413671220, 49.446783989905809847, 12.090574160116199030, 1.7957112919162996304, 0.40260491011420701475, 0.080242019551761946297])
d1 = 1/(2*np.pi*np.sqrt(4*V)); d2 = (0.5 + aa)/(2*np.pi); d3 = np.ones_like(aa)
fig, ax = plt.subplots(figsize=(4.6, 3.4))
ax.loglog(aa, d1, 'o-', color=C[0], ms=3, label=r'(1) from sd$(\tau_a)$: $d=1/(2\pi\sqrt{4V(a)})$')
ax.loglog(aa, d2, 's-', color=C[1], ms=3, label=r'(2) from the gas temperature $1/(\frac{1}{2}+a)$')
ax.loglog(aa, d3, '^-', color=C[2], ms=3, label=r'(3) from the boost temperature $1/2\pi$')
ax.loglog(aa, aa/(np.pi*np.sqrt(2)), ':', color='0.4', lw=0.8)
ax.set_xlabel('thickness $a$'); ax.set_ylabel(r'distance $d$ demanded by $T=1/(2\pi d)$'); ax.legend(frameon=False, fontsize=6.5)
ax.set_title('Rindler test: three quantities, three different $d(a)$', fontsize=9)
fig.savefig(os.path.join(F, 'mot_fig6_rindler.png')); plt.close(fig)

# fig 7: chirality
sp = J('spin.json')
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.2), gridspec_kw={'width_ratios': [1.3, 1]})
for k, (nm, fn) in enumerate([('mod5_chi(2)=i', 'spin_mod5.npz'), ('mod7_chi(3)=w3', 'spin_mod7.npz'), ('mod5_real', 'spin_mod5real.npz')]):
    z = np.load(os.path.join(D, fn))['zeros']; pos = z[z > 0]; neg = -z[z < 0]
    ax[0].plot(pos[pos < 40], [k + 0.12]*int((pos < 40).sum()), '|', color=C[0], ms=9); ax[0].plot(neg[neg < 40], [k - 0.12]*int((neg < 40).sum()), '|', color=C[1], ms=9)
ax[0].set_yticks([0, 1, 2]); ax[0].set_yticklabels(['mod 5, $\\chi(2)=i$', 'mod 7, order 3', 'mod 5, real']); ax[0].set_xlabel('$|t|$'); ax[0].set_ylim(-0.6, 2.6); ax[0].grid(False)
ax[0].set_title('Zeros of $L(\\frac{1}{2}+it,\\chi)$: $t>0$ (blue, upper), $t<0$ (orange, lower)', fontsize=8.5)
d = np.load(os.path.join(D, 'spin_mod5.npz'))
ax[1].plot(d['tg'], d['tp'], color=C[0], lw=0.8, label=r'$\tau_{1/4}(t)$'); ax[1].plot(d['tg'], d['tm'], color=C[1], lw=0.8, label=r'$\tau_{1/4}(-t)$')
ax[1].set_xlim(0, 30); ax[1].set_xlabel('$t$'); ax[1].legend(frameon=False); ax[1].set_title('Time delay, mod 5, $\\chi(2)=i$', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(F, 'mot_fig7_chirality.png')); plt.close(fig)
print('figures written')
