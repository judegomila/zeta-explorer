# Figures of Section 6 (SVG, written by svgplot.py). Run after the hm_*.py scripts.
# usage: hm_figures.py zeros1e6.npy ; output data/s06_horizon/fig/
import json, os, math, numpy as np, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.makedirs(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'fig'), exist_ok=True)
from svgplot import plot
J = lambda n: json.load(open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', n)))
F = lambda n: os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'fig', n)
t25, t50 = J('hm_toy_a0.25_T2000.json'), J('hm_toy_a0.5_T2000.json')
# Fig 1: Wigner time delay of the toy system
d = t25['fig_time_delay']; e = t50['fig_time_delay']
plot(F('fig1_time_delay.svg'), [
    {'x': d['E'], 'y': d['tau'], 'label': 'tau_a(E) = 2 Re xi\'/xi(1/2+a+iE), a = 0.25 (peaks 2/a = 8 at the zeros)'},
    {'x': e['E'], 'y': e['tau'], 'label': 'a = 0.5'},
    {'x': d['E'], 'y': d['smooth'], 'label': 'smooth part (Gamma factor and pole), a = 0.25', 'dash': True},
    {'x': d['E'], 'y': [math.log(x/(2*math.pi)) if x > 6.4 else float('nan') for x in d['E']], 'label': 'log(E/2 pi) = 2 pi x mean density', 'dash': True}],
    xlabel='E (dimensionless ordinate)', ylabel='time delay (units of 1/E)', title='Fig. 1  Time delay of S = Theta_a: Lorentzians of half-width a at the zeta zeros', xlim=(0, 80), ylim=(-1, 9))
# Fig 2: eigenvalues of H_eff versus gamma - i a
zs = np.load(sys.argv[1])[:200]
s = []
for tj, a, col in [(t25, 0.25, '#1f4e79'), (t50, 0.5, '#b03a2e')]:
    ev = tj['fig_eigs']; m = [i for i, r in enumerate(ev['re']) if r < 100]
    s.append({'x': [ev['re'][i] for i in m], 'y': [ev['im'][i] for i in m], 'kind': 'points', 'r': 4.5, 'fill': False, 'color': col, 'label': 'eigenvalues of H_eff = diag(e_n) - i v v^T, a = %g' % a})
    s.append({'x': [g for g in zs if g < 100], 'y': [-a]*int(np.sum(zs < 100)), 'kind': 'points', 'r': 1.6, 'color': '#000000', 'label': 'gamma_n - i a'})
for tj, a, col in [(t25, 0.25, '#2e7d32')]:
    s.append({'x': tj['levels_first40'][:29], 'y': [0]*29, 'kind': 'points', 'r': 2.2, 'color': col, 'label': 'closed-system levels e_n (zeros of Re xi(1/2+a+it)), a = 0.25'})
plot(F('fig2_resonances.svg'), s, xlabel='Re E', ylabel='Im E', title='Fig. 2  Resonances of the leaky system: computed eigenvalues and gamma - i a', xlim=(0, 100), ylim=(-0.75, 0.45),
     hlines=[(-0.5, 'Im E = -1/2: first pole of the Gamma factor (edge of the strip)')])
# Fig 3: counting functions, log10 N versus log10(energy / own unit)
from mpmath import siegeltheta, pi as mpi
xz = np.linspace(1.2, 6, 60); yz = [math.log10(float(siegeltheta(10**x)/mpi + 1)) for x in xz]
a_, E1, A = 26.67, -0.31, 239; delta = math.pi**2/(6*a_)
def Ncum(Ex):
    U = Ex - E1; s2 = 0.0146*A**(5/3)*(1 + math.sqrt(1 + 4*a_*U))/(2*a_)
    rho = math.exp(2*math.sqrt(a_*U))/(12*math.sqrt(2)*math.sqrt(s2)*a_**0.25*U**1.25); return rho*math.sqrt(U/a_)
Ex = np.linspace(0.4, 8, 80); xn = np.log10(Ex/delta); yn = [math.log10(Ncum(x)) for x in Ex]
mm = np.linspace(0.3, 2.2, 60); xb = np.log10(mm); yb = [4*math.pi*m*m/math.log(10) for m in mm]
plot(F('fig3_counting.svg'), [
    {'x': xz.tolist(), 'y': yz, 'label': 'zeta zeros: N(E), unit of E = 1'},
    {'x': xn.tolist(), 'y': yn, 'label': 'U-239 levels (all J, pi): N ~ rho T, back-shifted Fermi gas; unit = single-particle spacing 61.7 keV'},
    {'x': xb.tolist(), 'y': yb, 'label': 'black hole: exp(S_BH), unit = Planck energy (formula applied at M ~ m_P, outside its domain)'}],
    xlabel='log10(energy / unit)', ylabel='log10(number of levels below the energy)', title='Fig. 3  Counting laws: E log E (zeros), exp(2 sqrt(aU)) (nucleus), exp(4 pi E^2) (horizon)', xlim=(-0.6, 6), ylim=(0, 14))
# Fig 4: reduced widths of the toy system versus Porter-Thomas
s = []
for tj, a in [(t25, 0.25), (t50, 0.5)]:
    h = tj['width_hist']; ed = h['edges']; xs, ys = [], []
    for i, v in enumerate(h['density']): xs += [ed[i], ed[i+1]]; ys += [v, v]
    s.append({'x': xs, 'y': ys, 'label': 'toy system, a = %g: c_n/<c>, 1248 levels in 500 < E < 2000 (var = %.4f)' % (a, tj['reduced_width_stats_c_over_a']['var_over_mean2'])})
xx = np.linspace(0.02, 4, 200)
s.append({'x': xx.tolist(), 'y': (np.exp(-xx/2)/np.sqrt(2*np.pi*xx)).tolist(), 'label': 'Porter-Thomas (chi-squared, 1 degree of freedom; var = 2): compound-nucleus neutron widths', 'dash': True})
plot(F('fig4_widths.svg'), s, xlabel='reduced width / mean', ylabel='probability density', title='Fig. 4  Reduced-width distribution: toy system versus Porter-Thomas', xlim=(0, 4), ylim=(0, 6))
print('ok', os.listdir(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'fig')))
