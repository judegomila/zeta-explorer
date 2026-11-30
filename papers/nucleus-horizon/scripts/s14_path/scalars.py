#!/usr/bin/env python
"""Scalar numbers for the section 'From one nucleus to a horizon'. Reads ../data/tov.json, writes ../data/scalars.json."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path')
G = 6.67430e-8; c = 2.99792458e10; hbar = 1.054571817e-27; kB = 1.380649e-16; Msun = 1.98841e33
m_n = 1.67492750e-24; m_u = 1.66053907e-24; MeV = 1.602176634e-6; hc = 197.3269804  # MeV fm
T = json.load(open(os.path.join(D, 'tov.json'))); o = {}
aG = G * m_n**2 / (hbar * c)
o['alpha_G'] = aG; o['N_star'] = aG**-1.5; o['M_star_sun'] = aG**-1.5 * m_n / Msun
r0 = 1.2e-13
cg = 0.6 * G * m_n**2 / r0 / MeV            # MeV per A^(2/3): uniform sphere at nuclear density
o['grav_binding_coeff_MeV'] = cg
for E in (7.95, 8.0, 16.0, 939.565):
    A = (E / cg)**1.5; o['A_grav_%g_MeV' % E] = A; o['M_sun_grav_%g_MeV' % E] = A * m_n / Msun
bc = G * m_n / (r0 * c * c)                 # compactness of a uniform nuclear-density sphere / A^(2/3)
o['compactness_coeff'] = bc; o['compactness_U238'] = bc * 238**(2 / 3); o['compactness_A300'] = bc * 300**(2 / 3)
o['A_uniform_half'] = (0.5 / bc)**1.5; o['M_sun_uniform_half'] = o['A_uniform_half'] * m_n / Msun
o['A_uniform_buchdahl'] = (4 / 9 / bc)**1.5
o['grav_U238_MeV'] = cg * 238**(2 / 3)
# coulomb / surface, liquid drop of Section 13
aV, aS, aC, asym = 15.75, 17.8, 0.711, 23.7
o['Z2A_crit'] = 2 * aS / aC
def B(A, Z): return aV * A - aS * A**(2 / 3) - aC * Z * Z / A**(1 / 3) - asym * (A - 2 * Z)**2 / A
def Zbest(A): return A / 2 / (1 + aC * A**(2 / 3) / (4 * asym))
o['drop'] = {str(A): dict(Z=Zbest(A), BA=B(A, Zbest(A)) / A, x=Zbest(A)**2 / A / (2 * aS / aC)) for A in (56, 120, 238, 300, 500, 1000, 3000, 10000, 1e6)}
# A at which B=0 with Z free
lo, hi = 300.0, 1e5
for _ in range(200):
    mid = math.sqrt(lo * hi)
    if B(mid, Zbest(mid)) > 0: lo = mid
    else: hi = mid
o['A_B0_Zfree'] = lo
lo, hi = 300.0, 1e5
for _ in range(200):
    mid = math.sqrt(lo * hi)
    if B(mid, mid * 92 / 238) > 0: lo = mid
    else: hi = mid
o['A_B0_ZoverA_U'] = lo
# Z at which x=1 on the beta-stability line
lo, hi = 100.0, 2000.0
for _ in range(200):
    mid = 0.5 * (lo + hi)
    if Zbest(mid)**2 / mid < o['Z2A_crit']: lo = mid
    else: hi = mid
o['x1_A'] = lo; o['x1_Z'] = Zbest(lo)
# quasi-normal ringing, Hawking temperature, entropy
def bh(M):
    Mg = M * Msun; tM = G * Mg / c**3
    return dict(M_sun=M, rs_km=2 * G * Mg / c**2 / 1e5, f_kHz=0.37367 / (2 * math.pi * tM) / 1e3, tau_ms=tM / 0.08896 * 1e3,
                Q=0.37367 / (2 * 0.08896), T_H_K=hbar * c**3 / (8 * math.pi * G * Mg * kB),
                T_H_eV=hbar * c**3 / (8 * math.pi * G * Mg) / (MeV * 1e-6), S_kB=4 * math.pi * G * Mg**2 / (hbar * c),
                cross_ms=math.pi * tM * 1e3, light_ms=2 * tM * 1e3)
o['bh'] = {str(M): bh(M) for M in (1.0, 2.0, 2.5, 3.0)}
o['per_eos'] = {}
for k, e in T.items():
    if not (isinstance(e, dict) and 'max' in e): continue
    mx = e['max']; b = bh(mx['M_sun'])
    rho_mean = 3 * mx['M_sun'] * Msun / (4 * math.pi * (mx['R_km'] * 1e5)**3)
    o['per_eos'][k] = dict(Mmax=mx['M_sun'], R_km=mx['R_km'], A=mx['A'], MB=mx['MB_sun'], beta=mx['beta'], z=mx['z'], R_over_rs=1 / (2 * mx['beta']),
                           rho_c=mx['rho_c'], n_c_over_n0=mx['n_c_fm3'] / 0.16, binding_frac=(mx['MB_sun'] - mx['M_sun']) / mx['MB_sun'],
                           binding_MeV_per_baryon=(mx['MB_sun'] - mx['M_sun']) / mx['MB_sun'] * 931.494,
                           S_BH_kB=b['S_kB'], S_per_baryon=b['S_kB'] / mx['A'], T_H_K=b['T_H_K'], f_qnm_kHz=b['f_kHz'], tau_qnm_ms=b['tau_ms'],
                           rho_mean=rho_mean, t_ff_ms=math.sqrt(3 * math.pi / (32 * G * rho_mean)) * 1e3, R_over_c_ms=mx['R_km'] * 1e5 / c * 1e3)
# entropy of the star before collapse: degenerate neutrons, s = (pi^2/2) kT/E_F per baryon (non-relativistic)
def sdeg(n_fm3, T_K):
    kF = (3 * math.pi**2 * n_fm3)**(1 / 3); EF = (hc * kF)**2 / (2 * 939.565)
    return math.pi**2 / 2 * (kB * T_K / MeV) / EF, EF
o['entropy_before'] = {('n=%g_T=%g' % (n, Tk)): dict(s_per_baryon=sdeg(n, Tk)[0], E_F_MeV=sdeg(n, Tk)[1], kT_MeV=kB * Tk / MeV)
                       for n in (0.16, 0.32, 0.64) for Tk in (1e6, 1e8, 1e9, 1e10, 1e11)}
sl = o['per_eos']['SLy']
o['jump_SLy'] = dict(S_per_baryon_after=sl['S_per_baryon'], cold_1e8=sl['S_per_baryon'] / sdeg(0.32, 1e8)[0], proto_s1=sl['S_per_baryon'] / 1.0,
                     S_star_1e8=sdeg(0.32, 1e8)[0] * sl['A'])
b25 = bh(2.5); o['jump_2.5'] = dict(A_at_MB_1p19M=2.5 * 1.19 * Msun / m_u, S=b25['S_kB'], S_per_baryon=b25['S_kB'] / (2.5 * 1.19 * Msun / m_u))
# radial mode summary
for k in ('SLy', 'fng'):
    md = T[k].get('modes', [])
    o['modes_' + k] = [dict(M=m['M_sun'], rho_ratio=m['rho_c'] / T[k]['max']['rho_c'], om2_km2=m['om2_km2'], f_kHz=m['f_kHz'], efold_ms=m['efold_ms'],
                            cut_diff=m['om2_km2_cut1e7'] - m['om2_km2']) for m in md]
o['SLy_min'] = T['SLy']['min']; o['SLy_lowmax'] = T['SLy']['low_density_max']
# nuclear time scales
o['t_nuc_fm_c_s'] = 1e-13 / c; o['hbar_over_MeV_s'] = hbar / MeV
o['T_ratio_HawkingToMeV_2.5'] = b25['T_H_eV'] / 1e6
json.dump(o, open(os.path.join(D, 'scalars.json'), 'w'), indent=1)
def show(d, ind=0):
    for k, v in d.items():
        if isinstance(v, dict): print(' ' * ind + str(k)); show(v, ind + 2)
        elif isinstance(v, list):
            print(' ' * ind + str(k))
            for r in v: print(' ' * (ind + 2), {a: (float('%.5g' % b) if isinstance(b, float) else b) for a, b in r.items()})
        else: print(' ' * ind + '%s = %s' % (k, ('%.6g' % v) if isinstance(v, float) else v))
show(o)
