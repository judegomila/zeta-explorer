# HORIZON_MODEL item (3): level densities of zeta zeros, U-239 compound levels (n + U-238), black holes.
import json, os, math
from mpmath import mp, mpf, log, pi, exp, sqrt, siegeltheta, findroot, diff
HERE = os.path.dirname(os.path.abspath(__file__)); mp.dps = 30
out = {}
# constants (CODATA 2018)
G = mpf('6.67430e-11'); c = mpf(299792458); hbar = mpf('1.054571817e-34'); kB = mpf('1.380649e-23'); eV = mpf('1.602176634e-19')
u = mpf('1.66053906660e-27'); Msun = mpf('1.98841e30'); mP = sqrt(hbar*c/G); lP = sqrt(hbar*G/c**3)
# ---- zeros
rows = []
for E in ['14.134725', '80', '552', '1e3', '1e6', '6.0027e5', '1e12', '1e22']:
    E = mpf(E); N = siegeltheta(E)/pi + 1; d = diff(siegeltheta, E)/pi
    rows.append({'E': float(E), 'N_smooth': float(N), 'density_per_unit_E': float(d), 'mean_spacing': float(1/d), 'levels_per_efold_E*d': float(E*d),
                 'dlnN_dlnE': float(E*d/N), 'S=ln(E*d)': float(log(E*d))})
out['zeros'] = rows
# ---- U-239 at the neutron separation energy
A = 239; Sn = mpf('4.80638')   # MeV
D0_obs = {'ORNL/TM-2005/241 (0-2.5 keV)': 21.19, 'RIPL-3 as quoted in Guttormsen et al. 2013': 20.3}
def bsfg(a, U, sig2):
    rho_tot = exp(2*sqrt(a*U))/(12*sqrt(2)*sqrt(sig2)*a**mpf('0.25')*U**mpf('1.25'))      # levels / MeV, all J, both parities
    rho_half_plus = mpf(1)/2*(2/(2*sig2))*exp(-1/(2*sig2))*rho_tot                           # J = 1/2, positive parity
    return rho_tot, rho_half_plus
def sig2_EB(a, U): return mpf('0.0146')*A**(mpf(5)/3)*(1 + sqrt(1 + 4*a*U))/(2*a)             # von Egidy-Bucurescu 2005 (rigid body)
def sig2_GC(a, U): return mpf('0.0888')*A**(mpf(2)/3)*sqrt(a*U)                              # Gilbert-Cameron 1965
variants = [
 ('BSFG, a = 26.67/MeV, E1 = -0.31 MeV (von Egidy-Bucurescu 2005 as tabulated by Guttormsen et al. 2013), rigid-body spin cutoff', mpf('26.67'), Sn + mpf('0.31'), sig2_EB),
 ('Bethe, a = A/8 = 29.875/MeV, no shift, Gilbert-Cameron spin cutoff', mpf(A)/8, Sn, sig2_GC),
 ('Bethe, a = A/8, pairing shift 12/sqrt(A) = 0.776 MeV (odd-A convention), Gilbert-Cameron spin cutoff', mpf(A)/8, Sn - 12/sqrt(mpf(A)), sig2_GC),
 ('Bethe, a = A/10 = 23.9/MeV, no shift, Gilbert-Cameron spin cutoff', mpf(A)/10, Sn, sig2_GC),
]
rows = []
for name, a, U, sf in variants:
    s2 = sf(a, U); rt, rh = bsfg(a, U, s2); D0 = 1/rh*1e6   # eV
    T = sqrt(U/a)
    rows.append({'model': name, 'a_per_MeV': float(a), 'U_MeV': float(U), 'sigma': float(sqrt(s2)), '2sqrt(aU)': float(2*sqrt(a*U)), 'T_MeV': float(T),
                 'rho_total_per_MeV': float(rt), 'mean_spacing_all_J_eV': float(1e6/rt), 'D0_pred_eV': float(D0),
                 'D0_pred/21.19': float(D0/mpf('21.19')), 'D0_pred/20.3': float(D0/mpf('20.3')),
                 'N_cumulative~rho*T': float(rt*T), 'levels_per_efold_U*rho': float(U*rt), 'dlnN_dlnE~U/T': float(U/T)})
out['U239_at_Sn'] = rows
# a that reproduces D0 = 21.19 eV in the first convention
a_fit = findroot(lambda a: 1e6/bsfg(a, Sn + mpf('0.31'), sig2_EB(a, Sn + mpf('0.31')))[1] - mpf('21.19'), 27)
out['a_fit_to_D0_21.19_BSFG_E1=-0.31'] = float(a_fit)
out['rho_total_from_D0_20.3_sigma_7.84 (Guttormsen Table I: 6.1(12)e6 /MeV)'] = float(2*mpf('7.84')**2/(mpf('20.3e-6')*exp(-1/(2*mpf('7.84')**2))))
out['single_particle_spacing_keV = pi^2/(6a) at a=26.67'] = float(pi**2/(6*mpf('26.67'))*1e3)
out['U_in_units_of_single_particle_spacing'] = float((Sn + mpf('0.31'))/(pi**2/(6*mpf('26.67'))))
# ---- black holes
def bh(M):
    E = M*c**2; rs = 2*G*M/c**2; S = 4*pi*G*M**2/(hbar*c); TH = hbar*c**3/(8*pi*G*M*kB)
    return {'M_kg': float(M), 'Mc2_eV': float(E/eV), 'r_s_m': float(rs), 'r_s_over_lP': float(rs/lP), 'S_over_kB': float(S), 'log10_number_of_states': float(S/log(10)),
            'T_H_K': float(TH), 'kT_H_eV': float(kB*TH/eV), 'kT_H_over_Mc2': float(kB*TH/E), 'dlnN_dlnE=2S': float(2*S),
            'log10_mean_spacing_eV ~ log10(kT_H) - S/ln10': float(log(kB*TH/eV)/log(10) - S/log(10))}
M_U238 = mpf('238.0507870')*u - 92*mpf('9.1093837015e-31')     # atomic mass minus electrons (electron binding neglected)
out['black_holes'] = {'U-238 nuclear mass': bh(M_U238), 'Planck mass': bh(mP), 'solar mass': bh(Msun)}
S_nuc = 2*sqrt(mpf('26.67')*(Sn + mpf('0.31')))
out['BH_mass_with_S_BH_equal_to_nuclear_2sqrt(aU)'] = {'S': float(S_nuc), 'M_kg': float(mP*sqrt(S_nuc/(4*pi))), 'M_over_mP': float(sqrt(S_nuc/(4*pi)))}
out['planck'] = {'m_P_kg': float(mP), 'l_P_m': float(lP)}
json.dump(out, open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'hm_density.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
