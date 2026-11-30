# Class (A) numbers: nuclear fluid falling through a horizon, and held static just outside.
# Formulas from DENSE_MATTER.md (sections 3, 4). tau = REMAINING proper time to r = 0.
#   radial free fall from rest at infinity:  r^3 = (9/2) G M tau^2;  tide 2GM/r^3 = 4/(9 tau^2)
#   homogeneous collapse (Oppenheimer-Snyder, P = w eps): rho = 1/(6 pi G (1+w)^2 tau^2)
# Run: python timeline.py   (writes data/s16_fluid/timeline.json)
import json, math, os
G = 6.67430e-11; c = 2.99792458e8; hbar = 1.054571817e-34; kB = 1.380649e-23
Msun = 1.98847e30; MeV = 1.602176634e-13; fm = 1e-15
hbarc = 197.3269804  # MeV fm
MeVfm3 = MeV / fm ** 3   # Pa
n0 = 0.16; rho0 = n0 * 1.66053907e-27 / fm ** 3   # kg/m^3
eps0 = 147.7  # MeV/fm^3
Pstar = 4.27  # K n0/9, MeV/fm^3
L_U = 7.4 * fm
tP = math.sqrt(hbar * G / c ** 5); lP = c * tP; rhoP = c ** 5 / (hbar * G ** 2)
R = dict(constants=dict(rho0_kg_m3=rho0, t_Planck_s=tP, rho_Planck_kg_m3=rhoP))

def r_of_tau(M, tau): return (4.5 * G * M * tau * tau) ** (1 / 3)
def sly_like_P(x):
    # pressure of matter at density x = n/n0, MeV/fm^3: symmetric-matter parabola to x = 1.5, then the
    # neutron-star-matter band of DENSE_MATTER.md 1.2 (low, high); None beyond the pQCD point
    band = {1: (1.9, 4.6), 2: (14, 33), 3: (57, 102), 5: (250, 520), 7: (390, 1100), 40: (2334, 4284)}
    return band.get(x)

out = {}
for name, Msol in (('10 Msun', 10.0), ('4e6 Msun', 4.0e6)):
    M = Msol * Msun; rs = 2 * G * M / c ** 2
    tau_h = (2 / 3) * rs / c
    marks = [
        ('horizon crossing r = r_s', tau_h),
        ('r = r_s/2', tau_h * 0.5 ** 1.5),
        ('r = r_s/10', tau_h * 0.1 ** 1.5),
        ('neutron-star-size body (12 km) disrupted: tau = (2/3) L sqrt(rho/P*)', 3.3e-5),
        ('1 m lump of nuclear fluid disrupted: tau = (2/3) L/c_s, c_s = 0.17 c', (2 / 3) * 1.0 / (0.17 * c)),
        ('U-238 nucleus: tidal stress = K n0/9; tau = (2/3) L/c_s', (2 / 3) * L_U / (0.17 * c)),
        ('U-238 nucleus: tau = L/c (no causal equation of state can hold the shape)', L_U / c),
        ('tau = 1 fm/c (strain rate = strong-interaction rate; local equilibrium lost)', fm / c),
        ('nucleon: tidal stress = eps0 (DENSE_MATTER 3.3)', 2.2e-24),
        ('tau = Planck time (curvature at the Planck scale; no description known)', tP),
    ]
    rows = []
    tau_dis = (2 / 3) * L_U / (0.17 * c); tau_c = L_U / c
    for label, tau in marks:
        r = r_of_tau(M, tau)
        tide = 4 / (9 * tau * tau)
        stress = rho0 * L_U ** 2 * tide
        # density of a nuclear-fluid element: n0 while the fluid resists; after disruption test-dust law n ~ 1/tau
        n_hi = max(1.0, tau_dis / tau); n_lo = max(1.0, tau_c / tau)
        rows.append(dict(event=label, tau_remaining_s=tau, r_m=r, r_over_rs=r / rs, tidal_gradient_s2=tide,
                         tidal_stress_on_U_nucleus_Pa=stress, tidal_stress_MeV_fm3=stress / MeVfm3,
                         ratio_to_nuclear_stiffness=stress / (Pstar * MeVfm3),
                         element_density_over_n0_range=[n_lo, n_hi],
                         collapse_density_dust_over_rho0=1 / (6 * math.pi * G * tau * tau) / rho0,
                         collapse_density_w13_over_rho0=1 / (6 * math.pi * G * (4 / 3) ** 2 * tau * tau) / rho0))
    # homogeneous collapse: times at which the density reaches thresholds
    coll = []
    for x in (rhoP / rho0, 40, 7, 5, 3, 2, 1):
        tau_d = 1 / math.sqrt(6 * math.pi * G * x * rho0)
        coll.append(dict(density_over_rho0=x, tau_dust_s=tau_d, tau_w13_s=tau_d / (4 / 3), r_over_rs_freefall=r_of_tau(M, tau_d) / rs,
                         pressure_band_MeV_fm3=sly_like_P(x), fermi_energy_MeV=37.0 * x ** (2 / 3) if x < 100 else None,
                         T_adiabatic_MeV_if_30MeV_at_rho0=30.0 * x ** (1 / 3) if x < 1e6 else None))
    rho_h = 3 * c ** 6 / (32 * math.pi * G ** 3 * M ** 2)
    TH = hbar * c ** 3 / (8 * math.pi * G * M * kB)
    # static just outside: exact proper acceleration at r, local (Tolman, Hartle-Hawking) temperature, weight stress
    stat = []
    for xr in (3.0, 1.5, 1.1, 1.01, 1 + 1e-6):
        r = xr * rs; f = 1 - 1 / xr
        a = G * M / (r * r * math.sqrt(f))
        Tloc = TH / math.sqrt(f)
        Prad = (math.pi ** 2 / 90) * 2 * (kB * Tloc) ** 4 / (hbar * c) ** 3
        stat.append(dict(r_over_rs=xr, proper_acceleration_m_s2=a, T_loc_K=Tloc, photon_pressure_Pa=Prad,
                         height_of_nuclear_fluid_column_with_base_pressure_Pstar_m=(Pstar / eps0) * c * c / a,
                         weight_stress_across_U_nucleus_over_Pstar=(eps0 * L_U * a / c ** 2) / Pstar))
    out[name] = dict(r_s_m=rs, tau_horizon_s=tau_h, tau_max_piGM_c3_s=math.pi * G * M / c ** 3, T_Hawking_K=TH,
                     horizon_crossing_density_kg_m3=rho_h, horizon_crossing_density_over_rho0=rho_h / rho0,
                     tide_at_horizon_s2=c ** 6 / (4 * G * G * M * M), infall=rows, collapse=coll, static_outside=stat)
R['holes'] = out

# near-horizon static marks, independent of M (l = proper distance, valid for l << r_s)
near = []
for label, l in (('1 mm', 1e-3), ('1 angstrom', 1e-10), ('weight stress across a U nucleus = K n0/9: l = L eps0/P*', L_U * eps0 / Pstar),
                 ('T_loc = 1 MeV', hbarc / (2 * math.pi * 1.0) * fm), ('T_loc = 17.9 MeV (liquid-gas T_c)', hbarc / (2 * math.pi * 17.9) * fm),
                 ('T_loc = 156.5 MeV (QCD crossover)', hbarc / (2 * math.pi * 156.5) * fm), ('Planck length', lP)):
    T = hbarc / (2 * math.pi * (l / fm))  # MeV
    near.append(dict(mark=label, l_m=l, acceleration_m_s2=c * c / l, T_loc_MeV=T, T_loc_K=T * MeV / kB,
                     photon_pressure_MeV_fm3=(math.pi ** 2 / 90) * 2 * T ** 4 / hbarc ** 3,
                     membrane_surface_pressure_N_m=c ** 4 / (8 * math.pi * G * l),
                     weight_stress_across_U_nucleus_MeV_fm3=eps0 * L_U / l,
                     r_over_rs_minus_1_for_10Msun=(l / (2 * 2 * G * 10 * Msun / c ** 2)) ** 2))
R['near_horizon_static_marks'] = near
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's16_fluid', 'timeline.json'), 'w'), indent=1)
for name in out:
    o = out[name]; print(name, 'r_s', o['r_s_m'], 'tau_h', o['tau_horizon_s'], 'rho_h/rho0', o['horizon_crossing_density_over_rho0'])
    for r in o['infall']: print('  %-78s tau=%.3g r=%.3g m r/rs=%.3g tide=%.3g stress/P*=%.3g n/n0=%s' % (r['event'][:78], r['tau_remaining_s'], r['r_m'], r['r_over_rs'], r['tidal_gradient_s2'], r['ratio_to_nuclear_stiffness'], ['%.3g' % v for v in r['element_density_over_n0_range']]))
    for r in o['collapse']: print('  collapse rho/rho0=%.3g tau_dust=%.3g tau_w13=%.3g r/rs=%.3g P=%s EF=%s T=%s' % (r['density_over_rho0'], r['tau_dust_s'], r['tau_w13_s'], r['r_over_rs_freefall'], r['pressure_band_MeV_fm3'], r['fermi_energy_MeV'], r['T_adiabatic_MeV_if_30MeV_at_rho0']))
    for r in o['static_outside']: print('  static', r)
for r in near: print(' near', r)
