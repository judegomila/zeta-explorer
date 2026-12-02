"""Figures of the open-channel study (reads data/sec_o_syk_open/, writes data/sec_o_syk_open/fig/).  Usage: make_figs.py"""
import os, json, math, glob
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats
import openlib as ol
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, '..', '..', 'data', 'sec_o_syk_open'); F = os.path.join(D, 'fig'); os.makedirs(F, exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 140, 'savefig.bbox': 'tight'})
C = ['#2b6cb0', '#c05621', '#2f855a', '#805ad5', '#b83280', '#4a5568', '#d69e2e']
S = json.load(open(os.path.join(D, 'summary.json'))); zs = S['zeta']; zn = np.load(os.path.join(D, 'zeta_side.npz'))
def L(name): return np.load(os.path.join(D, name), allow_pickle=True)
def cdf_from_hist(h, bins): return 10**bins[1:], np.cumsum(h)/h.sum()

# fig 1: reduced widths
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
xs = np.logspace(-4, 1.2, 400)
for nu, c, lab in [(1, C[0], 'chi-square, 1 d.o.f. (Porter-Thomas)'), (2, C[1], 'chi-square, 2 d.o.f.'), (4, C[2], 'chi-square, 4 d.o.f.')]:
    ax[0].plot(xs, stats.chi2.cdf(nu*xs, nu), color=c, lw=1, ls='--', label=lab)
for key, ch, c, lab in [('syk24', 'WGT', C[0], 'SYK N=24, T-symmetric vector'), ('syk26', 'WG', C[1], 'SYK N=26, Gaussian vector'), ('syk28', 'WG', C[2], 'SYK N=28, Gaussian vector'), ('syk26', 'WF', C[4], 'SYK N=26, Fock state')]:
    if not os.path.exists(os.path.join(D, 'one_%s.npz' % key)): continue
    d = L('one_%s.npz' % key); x, e = cdf_from_hist(d[ch + '_hx'], d['xbins']); ax[0].plot(x, e, color=c, lw=1.6, alpha=0.8, label=lab)
for kap, c in [(0.34, '#718096'), (1.0, '#1a202c')]:
    x = np.sort(zn['t500000_k%g_x' % kap]); ax[0].plot(x, np.arange(1, len(x) + 1)/len(x), color=c, lw=1.8, label='two-rail, kappa = %g (t = 5e5)' % kap)
ax[0].set_xscale('log'); ax[0].set_xlim(1e-3, 12); ax[0].set_xlabel('reduced width / mean'); ax[0].set_ylabel('cumulative distribution'); ax[0].legend(fontsize=6.5, frameon=False, loc='upper left')
ax[0].set_title('Reduced widths: chi-square laws (SYK) and the two-rail system', fontsize=8.5)
Ns, rv, er, cl = [], [], [], []
for key in sorted(S['one']):
    for ch in S['one'][key]:
        r = S['one'][key][ch].get('reduced')
        if not r or not key.startswith('syk'): continue
        ax[1].errorbar(int(key[3:]) + {'WGT': -0.3, 'WFT': -0.1, 'WG': 0.1, 'WF': 0.3}[ch], r['relvar'], yerr=r['relvar_se'], fmt={'WGT': 'o', 'WFT': 's', 'WG': 'o', 'WF': 's'}[ch], ms=4, color={1: C[0], 2: C[1], 4: C[2]}[r['nu']], mfc='none' if ch in ('WF', 'WFT') else None)
for v, c in [(2, C[0]), (1, C[1]), (0.5, C[2])]: ax[1].axhline(v, color=c, lw=0.8, ls='--')
zr = [r for r in zs['rows'] if r['t0'] == 5e5]
ax[1].axhspan(min(r['redwidth_relvar'] for r in zr), max(r['redwidth_relvar'] for r in zr), color='#1a202c', alpha=0.35)
ax[1].set_yscale('log'); ax[1].set_xlabel('N (Majorana fermions)'); ax[1].set_ylabel('relative variance of reduced widths'); ax[1].set_ylim(2e-5, 4)
ax[1].set_title('filled: Gaussian vector; open: Fock state;\ngrey band: two-rail system, kappa = 0.1 to 4', fontsize=8)
fig.savefig(os.path.join(F, 'fig1_reduced_widths.png')); plt.close(fig)

# fig 2: resonance widths, one channel, against Fyodorov-Sommers
key = 'syk26' if os.path.exists(os.path.join(D, 'one_syk26.npz')) else 'syk22'
d = L('one_%s.npz' % key); GS = list(d['GS']); yb = d['ybins']; yc = 0.5*(yb[1:] + yb[:-1])
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
for g, c in zip([0.1, 0.5, 1.0, 3.0], C):
    ig = GS.index(g); h = d['WG_hy'][ig]; dens = h/h.sum()/np.diff(yb)
    ax[0].step(yc - math.log10(math.pi), dens, where='mid', color=c, lw=1.2, label='g = %g' % g)
    y = 10**yc; ax[0].plot(yc - math.log10(math.pi), ol.fs_pdf_beta2(y, g)*y*math.log(10), color=c, lw=0.8, ls='--')
    if g < 1: ax[0].axvline(math.log10(ol.kappa_of_g(g)), color=c, lw=2.2, alpha=0.35)
ax[0].set_xlim(-5, 2.2); ax[0].set_xlabel('log10(Gamma / D)'); ax[0].set_ylabel('density'); ax[0].legend(fontsize=7, frameon=False)
ax[0].set_title('SYK N=%s, one channel: histogram; dashed: Fyodorov-Sommers;\nvertical bars: picket of equal widths at the same <Gamma>/D' % key[3:], fontsize=8)
for k2, ch, c, lab in [('syk24', 'WGT', C[0], 'N=24 (orthogonal, T-symmetric vector)'), ('syk26', 'WG', C[1], 'N=26 (unitary)'), ('syk28', 'WG', C[2], 'N=28 (symplectic)'), ('syk26', 'FLAT', C[5], 'N=26, flat constructed vector')]:
    if k2 not in S['one'] or ch not in S['one'][k2]: continue
    rows = S['one'][k2][ch]['g']; ax[1].errorbar([r['g'] for r in rows], [r['relvar'] for r in rows], yerr=[r['relvar_se'] for r in rows], color=c, marker='o', ms=3, lw=1, label=lab)
ax[1].set_xscale('log'); ax[1].set_yscale('log'); ax[1].set_xlabel('coupling g'); ax[1].set_ylabel('relative variance of Gamma (window)'); ax[1].legend(fontsize=7, frameon=False, loc='center left'); ax[1].set_ylim(2e-5, 100)
ax[1].text(0.4, 3e-5, 'two-rail system: 0 (all widths 2a)', fontsize=7.5, color='#e53e3e')
ax[1].set_title('One channel: the widths are never equal\n(the broad state above g = 1 is excluded)', fontsize=8)
fig.savefig(os.path.join(F, 'fig2_widths_one_channel.png')); plt.close(fig)

# fig 3: time-delay distribution
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6)); tb = d['tbins']; tc = 0.5*(tb[1:] + tb[:-1]); rng = np.random.default_rng(5)
for g, c in zip([0.1, 0.5, 1.0], C):
    ig = GS.index(g); h = d['WG_ht'][ig]; ax[0].step(tc, h/h.sum()/np.diff(tb), where='mid', color=c, lw=1.2, label='SYK N=%s, g = %g' % (key[3:], g))
    s = ol.delay_sample(2, g, 2000000, rng); hh = np.histogram(np.log10(s), tb)[0]; ax[0].plot(tc, hh/hh.sum()/np.diff(tb), color=c, lw=0.8, ls='--')
for kap, c in [(0.34, '#718096'), (1.0, '#1a202c')]:
    h = zn['t500000_k%g_htau' % kap]; b = np.linspace(-3, 3, 241); ax[0].step(0.5*(b[1:] + b[:-1]), h/h.sum()/np.diff(b), where='mid', color=c, lw=1.6, label='two-rail, kappa = %g' % kap)
ax[0].set_xlim(-3, 2.5); ax[0].set_ylim(0, 4); ax[0].set_xlabel('log10( tau / (2 pi rho) )'); ax[0].set_ylabel('density'); ax[0].legend(fontsize=6.5, frameon=False)
ax[0].set_title('Time delay: one random channel (dashed: law)\nand the two-rail system', fontsize=8)
for k2, ch, c, lab in [('syk24', 'WGT', C[0], 'N=24 orthogonal'), ('syk26', 'WG', C[1], 'N=26 unitary'), ('syk28', 'WG', C[2], 'N=28 symplectic')]:
    if k2 not in S['one'] or ch not in S['one'][k2]: continue
    rows = S['one'][k2][ch]['g']; ax[1].errorbar([r['g'] for r in rows], [r['inv_tau'] for r in rows], yerr=[r['inv_tau_se'] for r in rows], color=c, marker='o', ms=3, lw=0, elinewidth=1, label=lab)
    gg = np.logspace(-1.7, 1.5, 100); ax[1].plot(gg, [r['inv_tau_theory']/(0.5*(r['g'] + 1/r['g'])) for r in rows][0]*0.5*(gg + 1/gg), color=c, lw=0.8)
ax[1].set_xscale('log'); ax[1].set_yscale('log'); ax[1].set_xlabel('coupling g'); ax[1].set_ylabel('< 2 pi rho / tau >'); ax[1].legend(fontsize=7, frameon=False)
ax[1].set_title('Mean inverse delay against (1 + 2/beta)(g + 1/g)/2', fontsize=8)
fig.savefig(os.path.join(F, 'fig3_time_delay.png')); plt.close(fig)

# fig 4: many channels
mk = [k for k in ['syk22', 'syk26', 'syk18'] if k in S['multi']]
if mk:
    key = mk[0]; rows = S['multi'][key]['rows']; Ms = sorted(set(r['M'] for r in rows)); KS = sorted(set(r['kappa'] for r in rows))
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
    for kap, c in zip([0.1, 0.34, 1.0, 2.0, 4.0], C):
        rr = [r for r in rows if r['kappa'] == kap and r['M'] > 0]
        if rr: ax[0].errorbar([r['M'] for r in rr], [r['relvar'] for r in rr], yerr=[r['relvar_se'] for r in rr], color=c, marker='o', ms=3, lw=1, label='kappa = %g' % kap)
    mm = np.array([1, 100]); ax[0].plot(mm, 1/mm, color='k', lw=0.8, ls='--', label='2/(beta M), beta = 2')
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlabel('number of channels M'); ax[0].set_ylabel('relative variance of Gamma'); ax[0].legend(fontsize=7, frameon=False)
    ax[0].set_title('SYK N=%s: widths against the number of channels' % key[3:], fontsize=8.5)
    for M, c in zip(Ms, [C[5]] + C):
        rr = [r for r in rows if r['M'] == M]; lab = 'picket on SYK levels' if M == 0 else 'M = %d' % M
        ax[1].errorbar([r['kappa'] for r in rr], [r['relvar_tau'] for r in rr], yerr=[r['relvar_tau_se'] for r in rr], color=c, marker='o' if M else 's', ms=3, lw=1, label=lab)
        ax[2].errorbar([r['kappa'] for r in rr], [r['maxima'] for r in rr], yerr=[r['maxima_se'] for r in rr], color=c, marker='o' if M else 's', ms=3, lw=1, label=lab)
    kk = np.logspace(-1, 0.7, 100); ax[1].plot(kk, (1 - np.exp(-2*math.pi*kk))/(2*math.pi**2*kk**2), color='k', lw=0.8, ls='--', label='sine-kernel picket')
    for t0, mkr in [(5e5, '*'), (3e4, 'x')]:
        zr = [r for r in zs['rows'] if r['t0'] == t0]
        ax[1].plot([r['kappa'] for r in zr], [r['relvar_tau'] for r in zr], mkr, color='#e53e3e', ms=7, label='two-rail, t = %g' % t0)
        ax[2].plot([r['kappa'] for r in zr], [r['maxima_per_zero'] for r in zr], mkr, color='#e53e3e', ms=7, label='two-rail, t = %g' % t0)
    kk2 = np.logspace(0.2, 0.7, 20); ax[2].plot(kk2, math.sqrt(5)/math.pi/kk2, color='k', lw=0.8, ls='--', label='sqrt(5)/(pi kappa)'); ax[2].plot(kk2, math.sqrt(3)/math.pi/kk2, color='k', lw=0.8, ls=':', label='sqrt(3)/(pi kappa)')
    for a in ax[1:]: a.set_xscale('log'); a.set_xlabel('overlap kappa = <Gamma>/D')
    ax[1].set_yscale('log'); ax[1].set_ylabel('relative variance of the time delay'); ax[1].legend(fontsize=6, frameon=False); ax[2].set_ylabel('maxima of tau per level'); ax[2].legend(fontsize=6, frameon=False)
    ax[1].set_title('Time-delay variance', fontsize=8.5); ax[2].set_title('Maxima of the time delay per level', fontsize=8.5)
    fig.savefig(os.path.join(F, 'fig4_many_channels.png')); plt.close(fig)
    # fig 5: autocorrelation
    dm = L('multi_%s.npz' % key); fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
    for a_, kap in zip(ax, [0.34, 1.0, 4.0]):
        ik = list(dm['KS']).index(kap)
        for im, M in enumerate(dm['Ms']):
            if M in (2, 20): continue
            c = dm['acf'][im, ik]; lag = np.arange(len(c))/int(dm['PPL'])
            a_.plot(lag/kap, c/c[0], color={1: C[0], 5: C[1], 100: C[2], 0: C[5]}[int(M)], lw=1.1, label='picket on SYK levels' if M == 0 else 'SYK, M = %d' % M)
        a_.plot(zn['t500000_k%g_lag' % kap]/kap, zn['t500000_k%g_acf' % kap], color='#e53e3e', lw=1.4, label='two-rail (t = 5e5)')
        x = np.linspace(0, 6, 300); a_.plot(x, 1/(1 + x*x), color='k', lw=0.7, ls=':', label='Lorentzian, width Gamma')
        a_.set_xlim(0, min(6, 8/kap)); a_.axhline(0, color='k', lw=0.4); a_.set_xlabel('energy lag / Gamma'); a_.set_title('kappa = %g' % kap, fontsize=8.5)
    ax[0].set_ylabel('normalised autocorrelation of tau'); ax[0].legend(fontsize=6.5, frameon=False)
    fig.savefig(os.path.join(F, 'fig5_autocorrelation.png')); plt.close(fig)

# fig 6: maxima per level against g for one channel, and number variance
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
for k2, ch, c, lab in [('syk24', 'WGT', C[0], 'N=24 orthogonal'), ('syk26', 'WG', C[1], 'N=26 unitary'), ('syk28', 'WG', C[2], 'N=28 symplectic'), ('syk30', 'WG', C[3], 'N=30 unitary')]:
    if k2 not in S['one'] or ch not in S['one'][k2]: continue
    rows = [r for r in S['one'][k2][ch]['g'] if r['g'] < 1]
    ax[0].errorbar([r['kappa_MS'] for r in rows], [r['maxima'] for r in rows], yerr=[r['maxima_se'] for r in rows], color=c, marker='o', ms=3, lw=1, label='SYK one channel, ' + lab)
zr = [r for r in zs['rows'] if r['t0'] == 5e5]; ax[0].plot([r['kappa'] for r in zr], [r['maxima_per_zero'] for r in zr], '*-', color='#e53e3e', ms=7, label='two-rail, t = 5e5')
ax[0].set_xscale('log'); ax[0].set_xlabel('overlap kappa = <Gamma>/D'); ax[0].set_ylabel('maxima of tau per level'); ax[0].legend(fontsize=6.5, frameon=False); ax[0].set_ylim(0, 1.05)
ax[0].set_title('One channel keeps about 0.8 maxima per level at any coupling', fontsize=8.5)
for (k2, c) in [('syk26', C[1]), ('syk30', C[3]), ('gue1024', C[5])]:
    if k2 in S['nv']:
        v = S['nv'][k2]; ax[1].errorbar(v['L'], v['sigma2_p3'], yerr=v['sigma2_p3_se'], color=c, marker='o', ms=3, lw=1, label=k2 + ', cubic unfolding'); ax[1].plot(v['L'], v['sigma2_p8'], color=c, marker='s', ms=3, lw=0.8, ls=':', mfc='none')
Lx = np.logspace(0, 3, 50); ax[1].plot(Lx, (np.log(2*math.pi*Lx) + 0.5772 + 1)/math.pi**2, color='k', lw=0.8, ls='--', label='unitary class')
for z, mkr in zip(zs['number_variance'], ['*', 'x']):
    ax[1].plot([float(k) for k in z['sigma2']], list(z['sigma2'].values()), mkr + '-', color='#e53e3e', ms=6, lw=0.8, label='zeros in [%g, %g]' % (z['lo'], z['hi']))
ax[1].set_xscale('log'); ax[1].set_xlabel('L (mean spacings)'); ax[1].set_ylabel('number variance'); ax[1].legend(fontsize=6.5, frameon=False); ax[1].set_ylim(0, 2.0)
ax[1].set_title('Long range: zeros saturate, SYK does not', fontsize=8.5)
fig.savefig(os.path.join(F, 'fig6_maxima_rigidity.png')); plt.close(fig)
import shutil
for f in os.listdir(F):
    if f.startswith('fig'): shutil.copy(os.path.join(F, f), os.path.join(F, 'sykopen_' + f))
print('figures written')
