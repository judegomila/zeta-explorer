# Dimensionless numbers on both sides of each candidate dictionary row.
# Run: python dictionary_numbers.py   (writes data/s16_fluid/dictionary_numbers.json)
import json, math, os
import mpmath as mp
mp.mp.dps = 30
R = {}

# Row 1b. Buchdahl: P_c/(rho c^2) = (1-s)/(3s-1), s = sqrt(1 - 1/x), x = R/r_s. Laurent expansion at x = 9/8.
def buch(x):
    s = mp.sqrt(1 - 1 / mp.mpf(x)); return (1 - s) / (3 * s - 1)
rows = []
for d in ('1e-1', '1e-2', '1e-3', '1e-4', '1e-6'):
    x = mp.mpf(9) / 8 + mp.mpf(d)
    rows.append(dict(x_minus_9_8=d, Pc_over_rho=mp.nstr(buch(x), 12), times_delta=mp.nstr(buch(x) * mp.mpf(d), 12)))
R['buchdahl'] = dict(rows=rows, residue_exact='3/16', law='simple pole: exponent 1',
                     local_slope=mp.nstr(mp.log(buch(mp.mpf(9) / 8 + mp.mpf('1e-6')) / buch(mp.mpf(9) / 8 + mp.mpf('1e-5'))) / mp.log(10), 10))
# zeta side: Phi = log zeta(1+v) (logarithm, exponent 0); U = 1/v (simple pole, residue 1)
R['zeta_pole'] = [dict(v=v, Phi=mp.nstr(mp.log(mp.zeta(1 + mp.mpf(v))), 12), Phi_over_log_1_over_v=mp.nstr(mp.log(mp.zeta(1 + mp.mpf(v))) / -mp.log(mp.mpf(v)), 12),
                       vU=mp.nstr(-mp.mpf(v) * mp.zeta(1 + mp.mpf(v), derivative=1) / mp.zeta(1 + mp.mpf(v)), 12),
                       v_zeta=mp.nstr(mp.mpf(v) * mp.zeta(1 + mp.mpf(v)), 12)) for v in ('1e-1', '1e-2', '1e-3', '1e-4', '1e-6')]

# Row 1a. Hagedorn class. Single-particle density of states of the primon gas = primes: #{p: log p <= E} = pi(e^E) ~ e^E/E.
# Closed string in an effectively compact space: omega(eps) ~ exp(beta_H eps)/eps (hep-th/9911004 eq. 3.9).
PI = {3: 168, 6: 78498, 9: 50847534, 12: 37607912018, 15: 29844570422669, 18: 24739954287740860, 21: 21127269486018731928, 24: 18435599767349200867866}
R['prime_single_particle_density'] = [dict(E=k * math.log(10), pi_times_E_over_expE=PI[k] * k * math.log(10) / 10 ** k,
                                           effective_prefactor_exponent=None) for k in sorted(PI)]
ks = sorted(PI)
for i in range(1, len(ks)):
    k0, k1 = ks[i - 1], ks[i]
    # local exponent a in omega ~ e^E / E^a from cumulative counts
    a = -(math.log(PI[k1] / 10 ** k1) - math.log(PI[k0] / 10 ** k0)) / (math.log(k1) - math.log(k0))
    R['prime_single_particle_density'][i]['effective_prefactor_exponent'] = a
# multi-particle: integers, rho(E) = e^E, prefactor exponent 0; Z = zeta(beta) simple pole.
# string: single-string Z_1 = int d eps e^{-(beta-beta_H) eps}/eps = -log(beta-beta_H) + const => Z = exp(Z_1) ~ C/(beta-beta_H).
R['hagedorn_class'] = dict(primon_single='e^E/E (prime number theorem)', primon_multi='e^E exactly; zeta(beta) ~ 1/(beta-1)',
    string_compact_single='e^(beta_H eps)/eps', string_compact_multi='Z ~ C/(beta-beta_H) (exponentiation of -log)',
    string_noncompact_single_D_spacetime='e^(beta_H eps)/eps^((D+1)/2): no divergence of U for D >= 2 ... see text')
# microcanonical specific heat: single prime level: S = E - log E -> beta = 1 - 1/E, C = -beta^2 dE/dbeta = -(E-1)^2
R['microcanonical'] = dict(primes='S = E - log E; beta = 1 - 1/E; C = -(E-1)^2; C/S^2 -> -1',
                           schwarzschild='S = 4 pi G M^2/(hbar c); C = -2 S (units k_B)',
                           C_at_E=[dict(E=E, C=-(E - 1) ** 2, S=E - math.log(E), C_over_S=-(E - 1) ** 2 / (E - math.log(E))) for E in (10, 100, 1000)])

# Row: stretched horizon. sigma = beta_loc/beta_H = l/l_H; l_H = 2 sqrt(alpha') bosonic, sqrt(2 alpha') type II
R['stretched_horizon'] = dict(
    bosonic=dict(l_H='2 sqrt(alpha\')', l_selfdual='sqrt(alpha\')', sigma_selfdual=0.5, dual_hagedorn_sigma=0.25,
                 winding_mass2_alpha_over_4='sigma^2 - 1', zeta_factor='s(s-1)', functional_equation_image_of_sigma_1=0.0, tduality_image_of_sigma_1=0.25),
    typeII=dict(l_H='sqrt(2 alpha\')', sigma_selfdual=1 / math.sqrt(2), dual_hagedorn_sigma=0.5),
    heterotic=dict(sigma_selfdual=2 / (2 + math.sqrt(2)), dual_hagedorn_sigma=(2 / (2 + math.sqrt(2))) ** 2))

# Row: critical exponents
R['order_parameter_exponent'] = dict(zeta_fluid_GUE=1.5, zeta_fluid_general='(beta_Dyson+1)/2: 0.5 Poisson, 1 GOE, 1.5 GUE, 2.5 GSE',
    liquid_gas_3d_Ising=0.326, mean_field_van_der_Waals=0.5, charged_AdS_black_hole=0.5,
    note='match only for Poisson statistics (no level repulsion); zeta zeros are not Poisson')
R['specific_heat_exponent'] = dict(primon_at_sigma_1=2.0, liquid_gas_3d_Ising=0.110, mean_field=0.0)

# Row: viscosity
nu = mp.mpf(1) / 4
b = mp.mpf('0.2'); f = lambda x: -2 * nu * 2 * x / (x * x + b * b)
R['viscosity'] = dict(burgers_nu_by_convention={'x and official t': 0.25, 'z = 2x and official t': 1.0, 'x and t/4': 1.0, 'Dyson time': '1/N'},
    invariant_shock_reynolds_number=mp.nstr((f(-b) - f(b)) * b / nu, 15),
    KSS_eta_over_s=1 / (4 * math.pi), momentum_diffusivity_times_T=1 / (4 * math.pi),
    momentum_diffusivity_times_kappa_at_T_equals_kappa_over_2pi=0.5,
    membrane_eta='1/(16 pi G)', membrane_zeta='-1/(16 pi G)', membrane_longitudinal_viscosity_eta_plus_zeta=0.0,
    ratio_nu_to_KSS=0.25 * 4 * math.pi)

# Row: bridge thickness against quasi-normal damping (units kappa = 1, E = omega/kappa = 4 M omega)
R['damping'] = dict(model_width_at_threshold_a=0.5, gamma_factor_pole_tower='n + 1/2', schwarzschild_asymptotic_tower='n + 1/2 (Motl-Neitzke; real part ln3/(2 pi) = %.6f)' % (math.log(3) / (2 * math.pi)),
                    schwarzschild_l2_fundamental_4Momega='1.495 - 0.356 i', ratio_fundamental_damping_to_half=0.356 / 0.5)

# Row: collapse / collision exponents
R['time_exponents'] = dict(zeta_gap='g ~ (tau_c - tau)^(1/2)', zeta_shock_halfwidth='b ~ (tau - tau_c)^(1/2)', zeta_shock_strength='Delta ~ (tau - tau_c)^(-1/2)',
                           infall_radius='r ~ tau^(2/3)', tide='tau^(-2)', collapse_density='tau^(-2)', kasner='(-1/3, 2/3, 2/3)')
# Row: strip width
R['width_ratios'] = dict(strip_width_over_pole=0.5, buchdahl_gap_over_limit=(9 / 8 - 1) / (9 / 8), bosonic_selfdual_over_hagedorn=0.5,
                         typeII=1 / math.sqrt(2), heterotic=2 / (2 + math.sqrt(2)))
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's16_fluid', 'dictionary_numbers.json'), 'w'), indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
