"""Figures of the absorber study (reads ../data, writes ../figs). Needs matplotlib:  uv run --no-project --with matplotlib --with numpy python make_figs.py"""
import os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True); F = os.path.join(D, 'fig'); os.makedirs(F, exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 140, 'savefig.bbox': 'tight', 'axes.grid': True, 'grid.alpha': 0.25, 'grid.linewidth': 0.5})
C = ['#2b6cb0', '#c05621', '#2f855a', '#805ad5', '#4a5568']
ZEROS = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832, 52.970321, 56.446248, 59.347044]
em = np.load(os.path.join(D, 'emission_grid.npz')); ts = em['ts']; A = em['A']; pairs = [tuple(p) for p in em['pairs']]
# fig 1: absorption against t
fig, ax = plt.subplots(2, 1, figsize=(7.2, 5.2), sharex=True)
m = ts < 62
for k, j in enumerate([0, 1, 2]):
    ax[0].plot(ts[m], A[j][m], color=C[k], lw=1.1, label='b = c = %g' % pairs[j][0])
for g in ZEROS: ax[0].axvline(g, color='0.6', lw=0.4, ls=':')
ax[0].set_ylabel('absorption $A_{a,a}(t)$'); ax[0].set_title('Critical coupling ($c=b=a$): perfect absorption at every zero (dotted)', fontsize=9); ax[0].legend(frameon=False, ncol=3); ax[0].set_ylim(0, 1.03)
for k, j in enumerate([5, 4]):
    b, c = pairs[j]; ax[1].plot(ts[m], A[j][m], color=C[k], lw=1.1, label='b = %g, c = %g' % (b, c))
    tt = ts[m][ts[m] > 6.4]; ax[1].plot(tt, 1-(tt/(2*math.pi))**(-2*b), color=C[k], lw=0.8, ls='--')
for g in ZEROS: ax[1].axvline(g, color='0.6', lw=0.4, ls=':')
ax[1].set_ylabel('absorption $A_{b,c}(t)$'); ax[1].set_xlabel('t'); ax[1].set_title('Absorption larger than coupling ($c>b$); dashed: optical model $1-(t/2\\pi)^{-2b}$', fontsize=9); ax[1].legend(frameon=False, ncol=2); ax[1].set_ylim(0, 1.03)
fig.savefig(os.path.join(F, 'abs_fig1_absorption.png')); plt.close(fig)
# fig 2: emission spectra (Kirchhoff) at three temperatures, a = 1/4 diagonal
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.0))
for i, (T, tmax) in enumerate([(1/(2*math.pi), 3.0), (1.0, 20.0), (5.0, 62.0)]):
    m = ts < tmax; n = 1/np.expm1(ts[m]/T)
    ax[i].plot(ts[m], ts[m]*n, color='0.55', lw=0.9, label='black body $t\\,n_T$')
    ax[i].plot(ts[m], ts[m]*n*A[1][m], color=C[0], lw=1.1, label='$A\\,t\\,n_T$, $b=c=1/4$')
    ax[i].plot(ts[m], ts[m]*n*A[4][m], color=C[1], lw=1.1, label='$b=1/4$, $c=1$')
    for g in ZEROS:
        if g < tmax: ax[i].axvline(g, color='0.6', lw=0.4, ls=':')
    ax[i].set_title('T = %s' % ('1/2$\\pi$' if i == 0 else '%g' % T), fontsize=9); ax[i].set_xlabel('t'); ax[i].set_yscale('log'); ax[i].set_ylim(max(1e-9, (ts[m]*n*A[1][m]).min()/3), None)
ax[0].set_ylabel('power spectrum (one channel)'); ax[0].legend(frameon=False, fontsize=7)
fig.savefig(os.path.join(F, 'abs_fig2_emission.png')); plt.close(fig)
# fig 3: greybody factors against the model mean absorption
gb = json.load(open(os.path.join(D, 'greybody.json')))
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.1))
for k, (key, lab) in enumerate([('0,0', 's=0, l=0'), ('0,1', 's=0, l=1'), ('1,1', 's=1, l=1'), ('2,2', 's=2, l=2')]):
    x = np.array(gb['table'][key]); ax[0].plot(x[:, 0], x[:, 1], color=C[k], lw=1.2, label=lab); ax[1].semilogy(x[:, 0], np.maximum(1-x[:, 1], 1e-12), color=C[k], lw=1.2, label=lab)
ax[0].set_xlim(0, 1.0); ax[0].set_xlabel('$M\\omega$'); ax[0].set_ylabel('greybody factor $\\Gamma_l(\\omega)$'); ax[0].legend(frameon=False, fontsize=7); ax[0].set_title('Schwarzschild: one smooth step per mode', fontsize=9)
ax[1].set_xlim(0, 1.0); ax[1].set_ylim(1e-11, 2); ax[1].set_xlabel('$M\\omega$'); ax[1].set_ylabel('$1-\\Gamma_l$'); ax[1].set_title('approach to 1: exponential', fontsize=9)
tt = np.logspace(math.log10(6.3), 6, 400)
for k, b in enumerate([0.1, 0.25, 0.5, 1.0]): ax[2].loglog(tt, (tt/(2*math.pi))**(-2*b), color=C[k], lw=1.2, label='b = %g' % b)
ax[2].set_ylim(1e-11, 2); ax[2].set_xlabel('t'); ax[2].set_ylabel('$1-\\langle A\\rangle=(t/2\\pi)^{-2b}$'); ax[2].set_title('model mean: power law from $t=2\\pi$', fontsize=9); ax[2].legend(frameon=False, fontsize=7)
fig.savefig(os.path.join(F, 'abs_fig3_greybody.png')); plt.close(fig)
# fig 3b: scalar cross-section
fig, ax = plt.subplots(figsize=(4.6, 3.0)); sg = np.array(gb['sigma_scalar']); ss = np.array(gb['sigma_sanchez'])
ax.plot(sg[:, 0], sg[:, 1]/math.pi, color=C[0], lw=1.2, label='computed, $l\\leq8$'); ax.plot(ss[5:, 0], ss[5:, 1]/math.pi, color=C[1], lw=0.9, ls='--', label='Sanchez formula')
ax.axhline(16, color='0.5', lw=0.6, ls=':'); ax.axhline(27, color='0.5', lw=0.6, ls=':'); ax.set_xlim(0, 1.3); ax.set_ylim(10, 36); ax.set_xlabel('$M\\omega$'); ax.set_ylabel('$\\sigma_{abs}/\\pi M^2$ (scalar)'); ax.legend(frameon=False, fontsize=7)
fig.savefig(os.path.join(F, 'abs_fig3b_cross_section.png')); plt.close(fig)
# fig 4: ripple against overlap
fig, ax = plt.subplots(1, 2, figsize=(8.2, 3.1))
for k, T0 in enumerate(['1000', '10000', '100000', '500000']):
    st = json.load(open(os.path.join(D, 'stats_%s.json' % T0)))['ripple']; off = [r for r in st if r['c'] > r['b']]; dg = [r for r in st if r['c'] == r['b']]
    ax[0].semilogy([r['kappa_b'] for r in off], [r['rms_S2'] for r in off], 'o-', color=C[k], ms=3, lw=0.9, label='$c=b+\\frac{1}{2}$, t ~ %s' % T0)
    ax[0].semilogy([r['kappa_b'] for r in dg], [r['rms_S2'] for r in dg], 's--', color=C[k], ms=3, lw=0.9, mfc='none')
kk = np.linspace(0.1, 4, 100); ax[0].semilogy(kk, np.exp(-2*math.pi*kk), color='k', lw=0.8, label='$e^{-2\\pi\\kappa}$'); ax[0].semilogy(kk, np.sqrt((1-np.exp(-2*math.pi*kk))/(2*math.pi**2*kk**2)), color='0.5', lw=0.8, ls='-.', label='rel. rms of time delay (sine kernel)')
ax[0].set_xlabel('overlap $\\kappa=(b/\\pi)\\log(t/2\\pi)$'); ax[0].set_ylabel('rms ripple of the absorption'); ax[0].legend(frameon=False, fontsize=6.5); ax[0].set_title('circles: $c=b+1/2$; squares: $c=b$', fontsize=9)
g = np.load(os.path.join(D, 'grid_1e4.npz')); tg = g['ts']; m = tg < 10040
for k, j in enumerate([7, 0, 3]):
    b, c = g['pairs'][j]; ax[1].semilogy(tg[m], np.exp(g['logS2'][j][m]), color=C[k], lw=1.0, label='b=%g, c=%g' % (b, c))
ax[1].set_xlabel('t'); ax[1].set_ylabel('$1-A=|S_b(t+ic)|^2$'); ax[1].legend(frameon=False, fontsize=7); ax[1].set_title('reflected fraction near $t=10^4$', fontsize=9)
fig.savefig(os.path.join(F, 'abs_fig4_ripple.png')); plt.close(fig)
# fig 5: echo spectrum
e = np.load(os.path.join(D, 'echo_10000.npz')); us = e['us']
fig, ax = plt.subplots(3, 1, figsize=(7.4, 6.0), sharex=True)
ax[0].semilogy(us, e['S_0.25_1'], color=C[0], lw=0.8, label='b=1/4, c=1'); ax[0].semilogy(us, e['S_0.25_0.25'], color=C[1], lw=0.8, label='b=c=1/4'); ax[0].set_ylabel('|FT of reflection $S_b(t+ic)$|'); ax[0].legend(frameon=False, fontsize=7); ax[0].set_ylim(1e-5, 2)
ax[1].semilogy(us, e['tau_0.25'], color=C[2], lw=0.8, label='time delay $\\tau_a$, a=1/4'); ax[1].set_ylabel('|FT of $\\tau_a$|'); ax[1].legend(frameon=False, fontsize=7); ax[1].set_ylim(1e-5, 20)
ax[2].semilogy(us, e['A_0.25_1'], color=C[3], lw=0.8, label='reflected power, b=1/4, c=1'); ax[2].set_ylabel('|FT of $|\\zeta(s_1)/\\zeta(s_2)|^2$|'); ax[2].legend(frameon=False, fontsize=7); ax[2].set_ylim(1e-5, 3)
for n in range(2, 34):
    for a_ in ax: a_.axvline(math.log(n), color='0.6', lw=0.3, ls=':')
    if n <= 12: ax[0].text(math.log(n), 1.2, str(n), fontsize=6, ha='center')
ax[2].set_xlabel('delay u (lines at log n; window t in [10000, 13000])'); ax[0].set_title('Delays of the model: reflection at log n (all n), time delay at prime powers, power at log(m/n)', fontsize=9); ax[2].set_xlim(-1.0, 3.6)
fig.savefig(os.path.join(F, 'abs_fig5_echo.png')); plt.close(fig)
print('figures written')
