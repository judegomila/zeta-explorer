#!/usr/bin/env python
"""Figures for the section 'From one nucleus to a horizon'. Reads ../data/tov.json, scalars.json, model_path.json; writes ../fig/*.png
Run with the plotting environment: python figs.py"""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path'); F = os.path.join(H, '..', '..', 'data', 's14_path', 'fig'); os.makedirs(F, exist_ok=True)
T = json.load(open(os.path.join(D, 'tov.json'))); S = json.load(open(os.path.join(D, 'scalars.json'))); MP = json.load(open(os.path.join(D, 'model_path.json')))
SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GR = '#8a8983'
C = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#6250d6']
plt.rcParams.update({'figure.facecolor': SURF, 'axes.facecolor': SURF, 'savefig.facecolor': SURF, 'font.size': 8.5,
                     'axes.edgecolor': '#b9b8b2', 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#e6e5e0',
                     'grid.linewidth': 0.6, 'lines.linewidth': 1.8, 'axes.titlesize': 9.5, 'axes.titlecolor': INK, 'legend.frameon': False})
MSK = 1.476625
def branch(name, stable=True):
    e = T[name]; rc = e['max']['rho_c']
    lo = e['min']['rho_c'] if 'min' in e else 0
    rows = [r for r in e['sequence'] if (lo <= r['rho_c'] <= rc if stable else r['rho_c'] > rc)]
    if stable: rows = rows + [e['max']]
    else: rows = [e['max']] + rows
    return rows

# ---------------- figure 1: mass-radius and the radial mode
fig = plt.figure(figsize=(7.8, 4.5))
gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1], hspace=0.12, wspace=0.27, left=0.075, right=0.985, top=0.93, bottom=0.11)
ax = fig.add_subplot(gs[:, 0])
Mg = np.linspace(0, 4.4, 50)  # lines of constant compactness
for fac, lab, ls in ((2.0, 'horizon $R=2GM/c^2$', '-'), (2.25, 'Buchdahl $R=\\frac{9}{4}GM/c^2$', '--'), (2.823, 'causal limit $R=2.823\\,GM/c^2$', ':')):
    ax.plot(fac * MSK * Mg, Mg, color=GR, lw=1.0, ls=ls)
ax.fill_betweenx(Mg, 0, 2.0 * MSK * Mg, color='#e6e5e0', lw=0)
ax.text(3.4, 3.6, 'horizon', color=INK2, fontsize=7.5, rotation=0)
ax.text(8.0, 4.02, 'Buchdahl', color=INK2, fontsize=7.5); ax.text(12.3, 4.2, 'causal', color=INK2, fontsize=7.5)
ax.axhspan(2.01, 2.15, color='#eda100', alpha=0.16, lw=0)
ax.text(25.6, 2.08, 'PSR J0740+6620', color=INK2, fontsize=7, ha='right', va='center')
names = [('fng', 'free neutron gas', C[0], '-'), ('SLy', 'SLy', C[1], '-'), ('APR4', 'APR4', C[2], '-'), ('MPA1', 'MPA1', C[4], '-'), ('H4', 'H4', C[5], '-'),
         ('SLy+c@2', 'SLy, causal above $2n_0$', C[3], '-'), ('SLy+c@1', 'SLy, causal above $n_0$', C[3], '--'), ('causal', '$p=\\varepsilon-\\varepsilon_s$', INK2, '-.')]
for k, lab, col, ls in names:
    st = branch(k); ax.plot([r['R_km'] for r in st], [r['M_sun'] for r in st], color=col, ls=ls, label=lab, lw=1.6)
    un = branch(k, False); ax.plot([r['R_km'] for r in un], [r['M_sun'] for r in un], color=col, ls=ls, lw=0.7, alpha=0.6)
    mx = T[k]['max']; ax.plot([mx['R_km']], [mx['M_sun']], 'o', color=col, ms=4.5, mec=SURF, mew=0.8)
ax.set_xlim(0, 26); ax.set_ylim(0, 4.4); ax.set_xlabel('radius $R$ (km)'); ax.set_ylabel('gravitational mass $M$ ($M_\\odot$)')
ax.set_title('Mass against radius; circles: maximum mass', loc='left')
ax.legend(loc='center right', fontsize=6.8, bbox_to_anchor=(1.01, 0.30), handlelength=2.4)
a1 = fig.add_subplot(gs[0, 1]); a2 = fig.add_subplot(gs[1, 1], sharex=a1)
for k, lab, col in (('SLy', 'SLy', C[1]), ('fng', 'free neutron gas', C[0])):
    md = T[k]['modes']; rm = T[k]['max']['rho_c']; Mm = T[k]['max']['M_sun']
    seq = [r for r in T[k]['sequence'] if 0.2 * rm <= r['rho_c'] <= 1.4 * rm] + [T[k]['max']]; seq.sort(key=lambda r: r['rho_c'])
    a1.plot([r['rho_c'] / rm for r in seq], [r['M_sun'] / Mm for r in seq], color=col, label=lab)
    x = [m['rho_c'] / rm for m in md]; y = [m['om2_s2'] / (2 * math.pi * 1e3)**2 for m in md]
    a2.plot(x, y, color=col, marker='o', ms=3.2, mec=SURF, mew=0.5, label=lab)
a1.axvline(1, color=GR, lw=0.8, ls=':'); a2.axvline(1, color=GR, lw=0.8, ls=':'); a2.axhline(0, color=INK2, lw=0.8)
a1.set_ylabel('$M/M_{\\max}$'); a1.set_ylim(0.85, 1.01); a1.set_title('Turning point and radial mode', loc='left')
a2.set_ylabel('$\\omega^2/4\\pi^2$ (kHz$^2$)'); a2.set_xlabel('central density $\\rho_c/\\rho_c(M_{\\max})$'); a2.set_xlim(0.2, 1.4)
a2.text(0.62, 6.3, 'stable', color=INK2, fontsize=7.5); a2.text(1.12, -2.2, 'unstable', color=INK2, fontsize=7.5)
a1.legend(loc='lower right', fontsize=7); plt.setp(a1.get_xticklabels(), visible=False)
fig.savefig(os.path.join(F, 'path_fig1_mass_radius.png'), dpi=220); plt.close(fig)

# ---------------- figure 2: compactness against A, model observables against kappa
fig = plt.figure(figsize=(7.8, 4.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1.2, 1], hspace=0.12, wspace=0.27, left=0.085, right=0.985, top=0.93, bottom=0.11)
ax = fig.add_subplot(gs[:, 0])
bc = S['compactness_coeff']
A1 = np.logspace(0, math.log10(300), 50); ax.plot(A1, bc * A1**(2 / 3), color=C[0], label='nuclei, $r_0A^{1/3}$')
A2 = np.logspace(math.log10(300), math.log10(S['A_uniform_half']), 80)
ax.plot(A2, bc * A2**(2 / 3), color=C[0], lw=0.9, ls=':', label='uniform nuclear density (not realised)')
for k, lab, col, ls in (('SLy', 'neutron stars, SLy', C[1], '-'), ('fng', 'free neutron gas', C[2], '-'), ('SLy+c@2', 'SLy, causal above $2n_0$', C[3], '-')):
    st = branch(k)
    if k == 'fng': st = [r for r in st if r['rho_c'] > 2e13]
    ax.plot([r['A'] for r in st], [r['beta'] for r in st], color=col, ls=ls, label=lab)
    mx = T[k]['max']; ax.plot([mx['A']], [mx['beta']], 'o', color=col, ms=4.5, mec=SURF, mew=0.8)
wd = [r for r in T['SLy']['sequence'] if r['rho_c'] <= T['SLy']['low_density_max']['rho_c']]
ax.plot([r['A'] for r in wd], [r['beta'] for r in wd], color=C[4], lw=1.2, ls='--', label='cold matter below $2\\times10^{8}$ g cm$^{-3}$ (indicative)')
for y, lab in ((0.5, 'horizon 1/2'), (4 / 9, 'Buchdahl 4/9'), (0.354, 'causal 0.354')):
    ax.axhline(y, color=GR, lw=0.8, ls='--' if y < 0.5 else '-')

ax.axvspan(300, T['SLy']['min']['A'], color='#e6e5e0', alpha=0.55, lw=0)
ax.text(1e17, 3e-20, 'no bound object\nat nuclear density', color=INK2, fontsize=7.5, ha='center')
ax.axvline(S['N_star'], color=GR, lw=0.8, ls=':'); ax.text(S['N_star'] * 0.4, 3e-9, '$N_*$', color=INK2, fontsize=7.3, ha='right')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(1, 1e60); ax.set_ylim(1e-40, 5)
ax.text(3e3, 1.3, 'bounds: horizon 1/2, Buchdahl 4/9, causal 0.354', color=INK2, fontsize=7)
ax.set_xlabel('baryon number $A$'); ax.set_ylabel('compactness $GM/Rc^2$'); ax.set_title('Physical path: compactness against baryon number', loc='left')
ax.legend(loc='upper left', fontsize=6.6, bbox_to_anchor=(0.0, 0.97))
ins = ax.inset_axes([0.40, 0.07, 0.56, 0.40])
for k, col in (('SLy', C[1]), ('fng', C[2]), ('SLy+c@2', C[3])):
    st = branch(k)
    if k == 'fng': st = [r for r in st if r['rho_c'] > 2e13]
    ins.plot([r['A'] for r in st], [r['beta'] for r in st], color=col, lw=1.5)
    mx = T[k]['max']; ins.plot([mx['A']], [mx['beta']], 'o', color=col, ms=4, mec=SURF, mew=0.7)
ins.plot([r['A'] for r in wd], [r['beta'] for r in wd], color=C[4], lw=1.1, ls='--')
A3 = np.logspace(55.5, 58.3, 30); ins.plot(A3, bc * A3**(2 / 3), color=C[0], lw=0.9, ls=':')
for y in (0.5, 4 / 9, 0.354): ins.axhline(y, color=GR, lw=0.7, ls='--' if y < 0.5 else '-')
ins.axvline(S['N_star'], color=GR, lw=0.8, ls=':')
ins.set_xscale('log'); ins.set_yscale('log'); ins.set_xlim(5e55, 2e58); ins.set_ylim(1e-4, 1.0)
ins.tick_params(labelsize=6.5); ins.set_title('enlarged: $A=5\\times10^{55}$ to $2\\times10^{58}$', fontsize=7, loc='left', pad=2)
a1 = fig.add_subplot(gs[0, 1]); a2 = fig.add_subplot(gs[1, 1], sharex=a1)
kk = np.logspace(-2.3, 1.2, 300)
a1.plot(kk, 1 - np.exp(-2 * np.pi * kk), color=INK2, lw=1.3)
a2.plot(kk, np.sqrt((1 - np.exp(-2 * np.pi * kk)) / 2), color=INK2, lw=1.3)
AS = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0]
for i, a in enumerate(AS):
    rs = [r for r in MP['rows'] if abs(r['a'] - a) < 1e-9]
    a1.plot([r['kappa'] for r in rs], [r['maxima_per_zero'] for r in rs], 'o', color=C[i], ms=4.5, mec=SURF, mew=0.6, label='$a=%g$' % a)
    a1.plot([r['kappa'] for r in rs], [max(r['min_over_mean'], 0) for r in rs], 's', color=C[i], ms=3.6, mfc='none', mew=1.0)
    a2.plot([r['kappa'] for r in rs], [a * math.sqrt(r['var']) for r in rs], 'o', color=C[i], ms=4.5, mec=SURF, mew=0.6, label='$a=%g$' % a)
a1.axvline(1, color=GR, lw=0.8, ls=':'); a2.axvline(1, color=GR, lw=0.8, ls=':')
a1.set_xscale('log'); a1.set_ylim(-0.03, 1.08); a1.set_title('Model path: observables against $\\kappa$', loc='left')
a1.text(0.0055, 0.50, 'circles: maxima\nof $\\tau_a$ per zero\nsquares:\n$\\min\\tau_a/\\langle\\tau_a\\rangle$\nline: transmission', color=INK2, fontsize=6.8)

a2.set_ylabel('$a\\,\\mathrm{sd}(\\tau_a)$'); a2.set_xlabel('overlap parameter $\\kappa=(a/\\pi)\\log(t/2\\pi)$'); a2.set_ylim(0, 0.78)
a2.text(0.0055, 0.66, 'line: $\\sqrt{(1-e^{-2\\pi\\kappa})/2}$', color=INK2, fontsize=7)
a2.legend(loc='lower right', fontsize=6.8, ncol=2, handletextpad=0.2, columnspacing=1.0)
plt.setp(a1.get_xticklabels(), visible=False)
fig.savefig(os.path.join(F, 'path_fig2_compactness_kappa.png'), dpi=220); plt.close(fig)
print('figures written to', F)
