# Figures for FLUID_MODEL.md. Reads ../data/*.json, data/s16_fluid/stability_map.npz; writes ../fig/*.png
# Run: python figs.py
import json, math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's16_fluid'); F = os.path.join(H, '..', '..', 'data', 's16_fluid', 'fig'); os.makedirs(F, exist_ok=True)
os.makedirs(F, exist_ok=True)
E = json.load(open(os.path.join(D, 'eos_zeta.json')))
TL = json.load(open(os.path.join(D, 'timeline.json')))
SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'
C = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#6250d6']
plt.rcParams.update({'figure.facecolor': SURF, 'axes.facecolor': SURF, 'savefig.facecolor': SURF, 'font.size': 9,
                     'axes.edgecolor': '#b9b8b2', 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#e6e5e0',
                     'grid.linewidth': 0.6, 'lines.linewidth': 2, 'axes.titlesize': 10, 'axes.titlecolor': INK})

def zeta_real(s):
    import mpmath as mp
    return float(mp.log(abs(mp.zeta(s))))

# ---- fig 1: equation of state under the mechanisms
fig, ax = plt.subplots(figsize=(7.6, 4.6))
B = E['B_cutoff']
for k, N in enumerate((46, 1229, 78498)):
    rows = sorted([r for r in B if r['N'] == N], key=lambda r: r['sigma'])
    ax.plot([r['sigma'] for r in rows], [r['NP'] for r in rows], color=C[k], marker='o', ms=3)
    sl = (0.5, 0.7, 0.9)[k]; lab = [r for r in rows if r['sigma'] == sl][0]
    ax.annotate('cutoff N = %d' % N, (sl, lab['NP']), xytext=((8, 8, 30)[k], (4, 4, 22)[k]), textcoords='offset points', color=INK, fontsize=8,
                arrowprops=dict(arrowstyle='-', color='#b9b8b2', lw=0.6) if k == 2 else None)
try:
    import mpmath as mp
    s1 = np.concatenate([np.linspace(1.003, 3, 300)]); s2 = np.linspace(0.02, 0.997, 300)
    ax.plot(s1, [zeta_real(s) for s in s1], color=INK, lw=2)
    ax.plot(s2, [zeta_real(s) for s in s2], color=INK, lw=2, ls=(0, (4, 2)))
    ax.annotate('log zeta (Euler product)', (1.25, zeta_real(1.25)), xytext=(8, 6), textcoords='offset points', color=INK, fontsize=8)
    ax.annotate('log |zeta(sigma)| continued\n(zeta < 0 here)', (0.3, zeta_real(0.3)), xytext=(14, -20), textcoords='offset points', color=INK, fontsize=8)
except ImportError:
    pass
Em = sorted([r for r in E['E_height_mean'] if r['T'] == 2000.0], key=lambda r: r['sigma'])
ax.plot([r['sigma'] for r in Em], [r['mean_Phi'] for r in Em], color=C[4], marker='s', ms=3)
ax.annotate('mean over heights 10..2000', (1.5, 0.0), xytext=(0, -14), textcoords='offset points', color=INK, fontsize=8)
ax.axvline(1, color='#b9b8b2', lw=1); ax.axvline(0.5, color='#b9b8b2', lw=1)
ax.set_ylim(-1, 14); ax.set_xlim(0, 3)
ax.set_xlabel('sigma (inverse temperature)'); ax.set_ylabel('Phi = log partition function (nats)')
ax.set_title('Total pressure Phi(sigma): Euler product, finite cutoff, continuation', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig1_eos_mechanisms.png'), dpi=170); plt.close(fig)

# ---- fig 2: stability map
Z = np.load(os.path.join(D, 'stability_map.npz'))
sg, x, d2 = Z['sigma'], Z['x'], Z['d2']
fig, ax = plt.subplots(figsize=(6.2, 7.4))
cm = ListedColormap(['#eb6834', '#9ec5f4'])
ax.pcolormesh(sg, x, np.where(d2 > 0, 1.0, 0.0), cmap=cm, norm=BoundaryNorm([-0.5, 0.5, 1.5], 2), shading='nearest', rasterized=True)
for r in E['H_zeros']:
    g = float(r['gamma'])
    if g < 60: ax.plot([0.5], [g], marker='o', ms=5, mfc=SURF, mec=INK, mew=1.2)
ax.plot([1], [0], marker='D', ms=6, mfc=INK, mec=SURF)
ax.axvline(0.5, color=INK, lw=0.7, ls=':'); ax.axvline(1.0, color=INK, lw=0.7, ls=':')
ax.grid(False)
ax.set_xlabel('sigma'); ax.set_ylabel('height x')
ax.set_title('Sign of C_v = sigma^2 Re (log zeta)\'\'(sigma + i x)\nblue: C_v > 0 (convex, stable); orange: C_v < 0; circles: zeros; diamond: pole', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig2_stability_map.png'), dpi=170); plt.close(fig)

# ---- fig 3: height-averaged continued pressure and the kink at 1/2
fig, ax = plt.subplots(figsize=(7.0, 4.2))
for k, T in enumerate((500.0, 2000.0)):
    rows = sorted([r for r in E['E_height_mean'] if r['T'] == T], key=lambda r: r['sigma'])
    ss = np.array([r['sigma'] for r in rows])
    ax.plot(ss, [r['predicted_max0_half_minus_sigma_times_2piN_over_T'] for r in rows], color=C[k], lw=1.2)
    ax.plot(ss, [r['mean_Phi'] for r in rows], color=C[k], marker='o', ms=4, lw=0)
    ax.annotate('T = %d' % T, (0.0, rows[0]['mean_Phi']), xytext=(8, 0), textcoords='offset points', color=INK, fontsize=8)
ax.axvline(0.5, color='#b9b8b2', lw=1)
ax.set_xlabel('sigma'); ax.set_ylabel('mean of log |zeta(sigma + i x)| over 10 < x < T')
ax.set_title('Height-averaged continued pressure: points measured, lines (1/2 - sigma)_+ 2 pi N(T)/(T - 10)', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig3_height_mean_kink.png'), dpi=170); plt.close(fig)

# ---- fig 4: lines of fixed height: cavitation at a zero
import mpmath as mp
fig, ax = plt.subplots(figsize=(7.0, 4.2))
g1 = float(E['H_zeros'][0]['gamma'])
ss = np.concatenate([np.linspace(0.0, 0.499, 250), np.linspace(0.501, 2.0, 400)])
for k, (lab, xx) in enumerate((('x = gamma_1 = 14.1347 (through the zero)', mp.mpf(E['H_zeros'][0]['gamma'])), ('x = gamma_1 + 0.3', g1 + 0.3), ('x = 20', 20.0))):
    ax.plot(ss, [float(mp.log(abs(mp.zeta(mp.mpc(s, xx))))) for s in ss], color=C[k])
    ax.annotate(lab, (1.25, float(mp.log(abs(mp.zeta(mp.mpc(1.25, xx)))))), xytext=(0, (10, -14, 8)[k]), textcoords='offset points', color=INK, fontsize=8)
ax.axvline(0.5, color='#b9b8b2', lw=1); ax.set_ylim(-6, 2.5)
ax.set_xlabel('sigma'); ax.set_ylabel('Phi = log |zeta(sigma + i x)|')
ax.set_title('Continued pressure on lines of fixed height: logarithmic well at a zero', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig4_cavitation.png'), dpi=170); plt.close(fig)

# ---- fig 5: class A timeline (three panels, one measure each)
fig, axs = plt.subplots(1, 3, figsize=(11.5, 4.0))
tau = np.logspace(-44.5, 2, 400)
G = 6.67430e-11; c = 2.99792458e8; Msun = 1.98847e30; rho0 = TL['constants']['rho0_kg_m3']
for k, (name, M) in enumerate((('10 Msun', 10), ('4e6 Msun', 4e6))):
    rs = TL['holes'][name]['r_s_m']; th = TL['holes'][name]['tau_horizon_s']
    t = tau[tau <= th]
    axs[0].loglog(t, (4.5 * G * M * Msun * t * t) ** (1 / 3), color=C[k])
    axs[0].plot([th], [rs], marker='o', color=C[k], ms=5, mec=SURF)
    axs[0].annotate(name + '\nhorizon', (th, rs), xytext=(-52, -4), textcoords='offset points', fontsize=8, color=INK)
axs[0].set_xlabel('remaining proper time (s)'); axs[0].set_ylabel('r (m)'); axs[0].set_title('Radius, free fall from rest at infinity', loc='left')
Pst = 4.27 * 1.602176634e32
axs[1].loglog(tau, rho0 * (7.4e-15) ** 2 * 4 / (9 * tau * tau) / Pst, color=C[2])
axs[1].axhline(1, color='#b9b8b2', lw=1)
for lab, tt in (('nucleus disrupted\n9.7e-23 s', 9.68e-23), ('1 fm/c', 3.34e-24), ('Planck time', 5.39e-44)):
    axs[1].axvline(tt, color='#b9b8b2', lw=0.8, ls=':'); axs[1].annotate(lab, (tt, 1e-30), xytext=(3, 0), textcoords='offset points', fontsize=7, color=INK2, rotation=90)
axs[1].set_xlabel('remaining proper time (s)'); axs[1].set_ylabel('tidal stress on a U-238 nucleus / (K n0/9)'); axs[1].set_title('Tide (independent of the mass)', loc='left')
t2 = np.logspace(-7, 2, 200); axs[2].loglog(t2, 1 / (6 * math.pi * G * t2 * t2) / rho0, color=C[5])
for lab, xr in (('rho0 (54.7 microseconds)', 1), ('7 rho0: centre of the densest stable star', 7), ('40 rho0: perturbative QCD applies', 40)):
    axs[2].axhline(xr, color='#b9b8b2', lw=0.8, ls=':'); axs[2].annotate(lab, (3e-4, xr), xytext=(0, 2), textcoords='offset points', fontsize=7, color=INK2)
for k, name in enumerate(('10 Msun', '4e6 Msun')):
    th = TL['holes'][name]['tau_horizon_s']; rr = TL['holes'][name]['horizon_crossing_density_over_rho0']
    axs[2].plot([th], [rr], marker='o', color=C[k], ms=5, mec=SURF); axs[2].annotate(name + ' horizon', (th, rr), xytext=(-66, -12), textcoords='offset points', fontsize=7, color=INK)
axs[2].set_xlabel('remaining proper time (s)'); axs[2].set_ylabel('density / rho0'); axs[2].set_title('Homogeneous collapse (dust)', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig5_timeline.png'), dpi=170); plt.close(fig)

# ---- fig 6: divergence laws
fig, ax = plt.subplots(figsize=(6.6, 4.2))
d = np.logspace(-6, -0.5, 200)
buch = lambda xx: (1 - np.sqrt(1 - 1 / xx)) / (3 * np.sqrt(1 - 1 / xx) - 1)
ax.loglog(d, buch(9 / 8 + d), color=C[1]); ax.annotate('Buchdahl: P_c/(rho c^2) vs R/r_s - 9/8  (slope -1)', (1e-4, buch(9 / 8 + 1e-4)), xytext=(6, 4), textcoords='offset points', fontsize=8, color=INK)
ax.loglog(d, [float(-mp.zeta(1 + v, derivative=1) / mp.zeta(1 + v)) for v in d], color=C[0], ls=(0, (4, 2))); ax.annotate('zeta: U = -zeta\'/zeta vs sigma - 1  (slope -1)', (1e-3, 1e3), xytext=(6, 4), textcoords='offset points', fontsize=8, color=INK)
ax.loglog(d, [float(mp.log(mp.zeta(1 + v))) for v in d], color=C[0]); ax.annotate('zeta: Phi = log zeta vs sigma - 1  (logarithm)', (1e-5, 11.5), xytext=(0, -14), textcoords='offset points', fontsize=8, color=INK)
ax.set_xlabel('distance from the singular point (dimensionless)'); ax.set_ylabel('value')
ax.set_title('Divergence laws at sigma = 1 and at the Buchdahl limit', loc='left')
fig.tight_layout(); fig.savefig(os.path.join(F, 'fig6_divergence_laws.png'), dpi=170); plt.close(fig)
print('figures written to', F)
