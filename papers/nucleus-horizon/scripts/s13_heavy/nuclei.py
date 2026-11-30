#!/usr/bin/env python
"""Heavy nuclei: liquid-drop energies, fissility, liquid-drop fission barriers, back-shifted Fermi-gas
resonance spacings, width/spacing ratios, extrapolation to large mass number.

Inputs (data/): TALYS structure files (github.com/arjankoning1/talys, structure/masses/ame2020 and
structure/resonances; the resonance files are the RIPL-3 average resonance parameters), retrieved 2026-11-24.
Output: data/nuclei.json and a text report on stdout.
"""
import json, math, os, sys
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data', 's13_heavy')
ME_N, ME_H = 8.07131806, 7.28897106  # MeV, AME2020 mass excesses of the neutron and the 1H atom
SYM = {26: 'Fe', 50: 'Sn', 79: 'Au', 82: 'Pb', 92: 'U', 94: 'Pu', 96: 'Cm', 98: 'Cf', 100: 'Fm', 104: 'Rf',
       106: 'Sg', 114: 'Fl', 118: 'Og'}


def load_masses():
    m = {}
    for z, s in SYM.items():
        for line in open(os.path.join(DATA, 'talys_ame2020', s + '.mass')):
            p = line.split()
            m[(int(p[0]), int(p[1]))] = float(p[3])
    return m


def load_res():
    r = {}
    for s in ['Fe', 'Sn', 'Au', 'Pb', 'U', 'Pu', 'Cm', 'Cf']:
        for line in open(os.path.join(DATA, 'talys_resonances', s + '.res')):
            if line.startswith('#'):
                continue
            # fixed-width columns: Z A l D dD S dS gg dgg R dR numres name
            z, a, l = int(line[0:4]), int(line[4:8]), int(line[8:12])
            def f(i):
                t = line[12 + 15 * i: 27 + 15 * i].strip()
                return float(t) if t else None
            if l == 0:
                r[(z, a)] = dict(D0_eV=f(0), dD0_eV=f(1), S0_1e4=f(2), Gg_eV=(f(4) * 1e3 if f(4) else None))
    return r


MASS = load_masses()
RES = load_res()


def B_exp(Z, A):
    return Z * ME_H + (A - Z) * ME_N - MASS[(Z, A)]


def S_n(Z, A):
    return MASS[(Z, A - 1)] + ME_N - MASS[(Z, A)]


# ---------------------------------------------------------------- liquid drop
# Set R (Rohlf 1994 / common textbook fit): pairing +-a_p/sqrt(A)
LD_R = dict(av=15.75, as_=17.8, ac=0.711, asym=23.7, ap=11.18)
# Set N (the set used in NUCLEUS.md 4.1): Z(Z-1), pairing 34 A^(-3/4)
LD_N = dict(av=15.5, as_=16.8, ac=0.72, asym=23.0)


def B_ld(Z, A, which='R'):
    N = A - Z
    if which == 'R':
        c = LD_R
        d = 0.0
        if Z % 2 == 0 and N % 2 == 0:
            d = c['ap'] / math.sqrt(A)
        elif Z % 2 == 1 and N % 2 == 1:
            d = -c['ap'] / math.sqrt(A)
        terms = (c['av'] * A, -c['as_'] * A ** (2 / 3), -c['ac'] * Z * Z / A ** (1 / 3), -c['asym'] * (A - 2 * Z) ** 2 / A, d)
    else:
        c = LD_N
        d = 0.0
        if Z % 2 == 0 and N % 2 == 0:
            d = 34 * A ** -0.75
        elif Z % 2 == 1 and N % 2 == 1:
            d = -34 * A ** -0.75
        terms = (c['av'] * A, -c['as_'] * A ** (2 / 3), -c['ac'] * Z * (Z - 1) / A ** (1 / 3), -c['asym'] * (A - 2 * Z) ** 2 / A, d)
    return sum(terms), terms


# ---------------------------------------------------------------- fissility
def fissility(Z, A):
    I = (A - 2 * Z) / A
    x50 = (Z * Z / A) / 50.0
    xR = (Z * Z / A) / (2 * LD_R['as_'] / LD_R['ac'])
    crit_ms = 50.883 * (1 - 1.7826 * I * I)          # Myers-Swiatecki 1967
    xms = (Z * Z / A) / crit_ms
    Es = 17.9439 * (1 - 1.7826 * I * I) * A ** (2 / 3)  # MeV, surface energy of the sphere
    # Cohen-Swiatecki (1963) interpolation for the liquid-drop barrier
    if xms >= 1:
        Bf = 0.0
    elif xms >= 2 / 3:
        Bf = 0.83 * Es * (1 - xms) ** 3
    else:
        Bf = 0.38 * Es * (0.75 - xms)
    return dict(Z2A=Z * Z / A, x50=x50, x_textbook=xR, crit_MS=crit_ms, x_MS=xms, Es_MeV=Es, Bf_LD_MeV=Bf)


def z_beta(A, c=LD_R):
    """most bound Z at given A for the liquid drop without pairing (continuous)"""
    return A / (2 + c['ac'] * A ** (2 / 3) / (2 * c['asym']))


# ---------------------------------------------------------------- level density
def bsfg_logrho_tot(a, U, sig):
    return 2 * math.sqrt(a * U) - math.log(12 * math.sqrt(2) * sig * a ** 0.25 * U ** 1.25)


def spin_frac(J, sig):
    return 0.5 * (2 * J + 1) / (2 * sig * sig) * math.exp(-(J + 0.5) ** 2 / (2 * sig * sig))


def sigma_rigid(A, a, U):
    return math.sqrt(0.0888 * A ** (2 / 3) * math.sqrt(a * U))


def backshift(Z, A):
    N = A - Z
    chi = (Z % 2 == 0) + (N % 2 == 0)
    return chi * 12 / math.sqrt(A)


def D0_bsfg(A, a, U, I_target, sig=None):
    """s-wave spacing in eV; J = I +- 1/2, one parity"""
    if sig is None:
        sig = sigma_rigid(A, a, U)
    lr = bsfg_logrho_tot(a, U, sig)
    Js = [I_target + 0.5] if I_target == 0 else [I_target - 0.5, I_target + 0.5]
    fr = sum(spin_frac(J, sig) for J in Js)
    return 1e6 * math.exp(-lr) / fr, sig, lr


out = {}
rep = []
P = rep.append

# ---- (a) table of nuclides
NUC = [(92, 238, 'U-238'), (94, 244, 'Pu-244'), (96, 248, 'Cm-248'), (98, 252, 'Cf-252'), (100, 257, 'Fm-257'),
       (104, 267, 'Rf-267'), (106, 269, 'Sg-269'), (114, 289, 'Fl-289'), (118, 294, 'Og-294')]
P('(a) liquid drop and fissility')
P('nuclide  B_exp(MeV)  B/A   B_LD(R)  B_LD(N)   Z2/A   x=Z2A/50  x_textbook  x_MS   Es(MeV)  Bf_LD(MeV)')
out['nuclides'] = []
for Z, A, nm in NUC:
    be = B_exp(Z, A)
    br, tr = B_ld(Z, A, 'R')
    bn, tn = B_ld(Z, A, 'N')
    f = fissility(Z, A)
    out['nuclides'].append(dict(name=nm, Z=Z, A=A, B_exp=be, B_exp_per_A=be / A, B_LD_R=br, terms_R=tr, B_LD_N=bn, **f))
    P(f'{nm:8s} {be:9.2f} {be/A:6.3f} {br:9.1f} {bn:9.1f}  {f["Z2A"]:6.2f}  {f["x50"]:.3f}     {f["x_textbook"]:.3f}     {f["x_MS"]:.3f}  {f["Es_MeV"]:6.1f}  {f["Bf_LD_MeV"]:6.2f}')
P('(AME2020 masses for Rf-267, Sg-269, Fl-289, Og-294 are extrapolated values in the evaluation)')

# where does the drop lose its barrier along the line of beta stability
def xms_line(A):
    Z = z_beta(A)
    return fissility(Z, A)['x_MS'] - 1
def x50_line(A):
    Z = z_beta(A)
    return Z * Z / A / 50.0 - 1
A1 = brentq(xms_line, 200, 2000)
A2 = brentq(x50_line, 200, 2000)
def bf_line(A, target):
    return fissility(z_beta(A), A)['Bf_LD_MeV'] - target
A_bf = {t: brentq(lambda A: bf_line(A, t), 200, A1 - 1e-6) for t in (2.0, 1.0, 0.5)}
out['x_equals_1_on_beta_line'] = dict(MS=dict(A=A1, Z=z_beta(A1)), simple50=dict(A=A2, Z=z_beta(A2)),
                                      Bf_LD_thresholds={str(t): dict(A=A_bf[t], Z=z_beta(A_bf[t])) for t in A_bf})
P(f'x_MS = 1 on the beta-stability line: A = {A1:.0f}, Z = {z_beta(A1):.0f};  Z^2/A = 50: A = {A2:.0f}, Z = {z_beta(A2):.0f}')
for t in A_bf:
    P(f'  liquid-drop barrier = {t} MeV on the beta-stability line at A = {A_bf[t]:.0f}, Z = {z_beta(A_bf[t]):.1f}')

# liquid drop at very large A with optimal Z: tends to neutron matter
P('liquid drop (set R, no pairing) at optimal Z:  A, Z_opt, Z/A, B/A (MeV), Coulomb/A, x50')
out['ld_large_A'] = []
for A in [238, 500, 1000, 3000, 1e4, 1e5, 1e6, 1e9]:
    Z = z_beta(A)
    c = LD_R
    b = c['av'] * A - c['as_'] * A ** (2 / 3) - c['ac'] * Z * Z / A ** (1 / 3) - c['asym'] * (A - 2 * Z) ** 2 / A
    out['ld_large_A'].append(dict(A=A, Z=Z, B_per_A=b / A, coul_per_A=c['ac'] * Z * Z / A ** (4 / 3), x50=Z * Z / A / 50))
    P(f'  {A:10.3g} {Z:10.1f} {Z/A:.4f} {b/A:8.3f} {c["ac"]*Z*Z/A**(4/3):7.3f} {Z*Z/A/50:.3f}')
# fixed Z/A = 0.39 (uranium-like): where does B vanish
def b_fixed(A, r=92 / 238):
    Z = r * A
    c = LD_R
    return c['av'] * A - c['as_'] * A ** (2 / 3) - c['ac'] * Z * Z / A ** (1 / 3) - c['asym'] * (A - 2 * Z) ** 2 / A
A0 = brentq(b_fixed, 300, 1e5)
out['B_zero_fixed_ZA'] = A0
P(f'liquid drop with Z/A fixed at 92/238: total binding energy changes sign at A = {A0:.0f}')
P(f'limit of B/A at optimal Z as A -> infinity: a_v - a_sym = {LD_R["av"]-LD_R["asym"]:.2f} MeV (neutron matter, unbound)')

# gravity
G, mn, MeV, r0 = 6.6743e-11, 1.67493e-27, 1.602177e-13, 1.2e-15
eg = 0.6 * G * mn * mn / r0 / MeV  # MeV; gravitational binding per nucleon = eg * A^(2/3)
out['gravity'] = dict(coef_MeV=eg, A_bind_8MeV=(8 / eg) ** 1.5, A_bind_16MeV=(16 / eg) ** 1.5,
                      Msun_nucleons=1.98841e30 / mn, R_nucleus_formula_km=r0 * (1.4 * 1.98841e30 / mn) ** (1 / 3) / 1e3,
                      rho0_kg_m3=0.16e45 * mn, mean_density_1p4_12km=1.4 * 1.98841e30 / (4 / 3 * math.pi * 12e3 ** 3))
P(f'gravitational binding per nucleon of a uniform sphere at nuclear density: {eg:.3e} MeV x A^(2/3);')
P(f'  equals 8 MeV at A = {(8/eg)**1.5:.2e}, 16 MeV at A = {(16/eg)**1.5:.2e}; 1 solar mass = {1.98841e30/mn:.3e} nucleons')
P(f'  r0 A^(1/3) for 1.4 solar masses: {out["gravity"]["R_nucleus_formula_km"]:.1f} km; rho0 = {0.16e45*mn:.3e} kg/m3; mean density of 1.4 Msun in 12 km: {out["gravity"]["mean_density_1p4_12km"]:.3e} kg/m3')

# ---- (b),(c) resonance spacings
# compound nucleus (Z, A), target spin
SEQ = [(26, 57, 0.0, 'Fe-56+n'), (50, 121, 0.0, 'Sn-120+n'), (79, 198, 1.5, 'Au-197+n'), (82, 209, 0.0, 'Pb-208+n'),
       (92, 239, 0.0, 'U-238+n'), (94, 240, 0.5, 'Pu-239+n'), (98, 253, 0.0, 'Cf-252+n'), (118, 295, 0.0, 'Og-294+n')]
P('')
P('(b),(c) s-wave spacing at the neutron separation energy')
P('system      Sn(MeV) shift  U     sigma  D0_formula(a=A/8)  D0_obs(eV)   a_fit  A/a_fit  T=sqrt(U/a_fit) Gg(meV) Gg/D0_obs  S0(1e-4)')
out['resonances'] = []
for Z, A, I, nm in SEQ:
    sn = S_n(Z, A)
    sh = backshift(Z, A)
    U = sn - sh
    a8 = A / 8
    d8, sig8, lr8 = D0_bsfg(A, a8, U, I)
    r = RES.get((Z, A), {})
    dobs = r.get('D0_eV')
    gg = r.get('Gg_eV')
    if (Z, A) == (98, 253):
        gg = RES[(98, 252)]['Gg_eV']  # no value for Cf-253 in the file; neighbour Cf-252 compound used
    afit = None
    if dobs:
        afit = brentq(lambda a: math.log(D0_bsfg(A, a, U, I)[0]) - math.log(dobs), A / 40, A / 3)
    row = dict(system=nm, Z=Z, A=A, I_target=I, Sn=sn, shift=sh, U=U, sigma_A8=sig8, D0_formula_A8_eV=d8, D0_obs_eV=dobs,
               dD0_obs_eV=r.get('dD0_eV'), a_fit=afit, Gg_eV=gg, S0_1e4=r.get('S0_1e4'))
    if dobs and gg:
        row['Gg_over_D0'] = gg / dobs
    if gg is None:
        row['Gg_over_D0_formula_assuming_30meV'] = 0.030 / d8
    if dobs and r.get('S0_1e4'):
        s0 = r['S0_1e4'] * 1e-4
        # energy at which the mean s-wave neutron width equals the radiative width, and Gamma/D at 1 keV, 100 keV (s-wave only)
        row['Gn_over_D_1keV'] = s0 * math.sqrt(1e3)
        row['Gn_over_D_100keV'] = s0 * math.sqrt(1e5)
        row['Gn_over_D_1MeV_swave_only'] = s0 * math.sqrt(1e6)
    out['resonances'].append(row)
    P(f'{nm:10s} {sn:7.3f} {sh:5.2f} {U:6.3f} {sig8:5.2f}  {d8:12.4g}      {dobs if dobs else float("nan"):10.4g}  '
      f'{afit if afit else float("nan"):6.2f} {A/afit if afit else float("nan"):5.2f}   {math.sqrt(U/afit) if afit else float("nan"):5.3f}     '
      f'{gg*1e3 if gg else float("nan"):6.1f}  {row.get("Gg_over_D0", float("nan")):.3g}   {r.get("S0_1e4") if r.get("S0_1e4") else float("nan")}')

# check against the published U-239 parameter set used in HORIZON_MODEL.md
d_chk = D0_bsfg(239, 26.67, 4.80638 + 0.31, 0.0, sig=7.84)
out['check_U239_published'] = d_chk[0]
P(f'check: U-239 with a = 26.67/MeV, E1 = -0.31 MeV, sigma = 7.84: D0 = {d_chk[0]:.2f} eV (HORIZON_MODEL.md: 20.57 eV)')

# ---- extrapolation
P('')
P('extrapolation of the formula (a = A/8 /MeV, odd-A shift 12/sqrt(A), rigid-body spin cut-off, J = 1/2, one parity)')
P('A        fixed U = 6 MeV: T(MeV)  2sqrt(aU)  log10 D0(eV) |  fixed T = 0.5 MeV: U(MeV)  2aT   log10 D0(eV)')
out['extrapolation'] = []
for A in [56, 120, 197, 239, 252, 294, 500, 1000, 1e4, 1e6]:
    a = A / 8
    U = 6.0
    sig = sigma_rigid(A, a, U)
    l1 = -(bsfg_logrho_tot(a, U, sig) + math.log(spin_frac(0.5, sig))) / math.log(10) + 6
    T = 0.5
    U2 = a * T * T
    sig2 = sigma_rigid(A, a, U2)
    l2 = -(bsfg_logrho_tot(a, U2, sig2) + math.log(spin_frac(0.5, sig2))) / math.log(10) + 6
    out['extrapolation'].append(dict(A=A, fixedU=dict(U=U, T=math.sqrt(U / a), S=2 * math.sqrt(a * U), log10_D0_eV=l1,
                                                      log10_Gg30meV_over_D=math.log10(0.03) - l1),
                                     fixedT=dict(T=T, U=U2, S=2 * a * T, log10_D0_eV=l2, log10_Gg30meV_over_D=math.log10(0.03) - l2)))
    P(f'{A:8.3g}   {math.sqrt(U/a):6.4f}  {2*math.sqrt(a*U):9.1f}  {l1:10.2f}   |   {U2:10.4g}  {2*a*T:10.4g}  {l2:12.4g}')

# mass at which a 30 meV radiative width equals the formula spacing at U = 6 MeV
def gd(A, U=6.0, G=0.030):
    a = A / 8
    sig = sigma_rigid(A, a, U)
    return math.log(G) + (bsfg_logrho_tot(a, U, sig) + math.log(spin_frac(0.5, sig))) - math.log(1e6)
Astar = brentq(gd, 100, 5000)
out['A_radiative_overlap_U6'] = Astar
P(f'formula: a 30 meV radiative width equals D0 (U = 6 MeV, a = A/8) at A = {Astar:.0f}')
Astar10 = brentq(lambda A: gd(A, G=0.030) + math.log(1) , 100, 5000)
# with a = A/10 instead
def gd10(A, U=6.0, G=0.030):
    a = A / 10
    sig = sigma_rigid(A, a, U)
    return math.log(G) + (bsfg_logrho_tot(a, U, sig) + math.log(spin_frac(0.5, sig))) - math.log(1e6)
out['A_radiative_overlap_U6_a10'] = brentq(gd10, 100, 8000)
P(f'  with a = A/10: A = {out["A_radiative_overlap_U6_a10"]:.0f}')

# number of open channels needed: Gamma/D = sum T / 2 pi ; Moldauer T = 1 - exp(-2 pi Gamma/D)
P('')
P('Gamma/D = (sum of transmission coefficients)/(2 pi): Gamma/D = 1 needs sum T = 6.28')
# neutron wave number and kR
out['kR'] = []
for A in [56, 120, 197, 238, 294]:
    R = 1.35 * A ** (1 / 3)
    rowk = dict(A=A, R_fm=R)
    for E in [0.1, 1.0, 5.0, 14.0]:
        k = 0.2187 * math.sqrt(E) * A / (A + 1)  # fm^-1, E in MeV (lab)
        rowk[f'kR_{E}MeV'] = k * R
    out['kR'].append(rowk)
    P('  A=%d R=%.2f fm  kR at 0.1, 1, 5, 14 MeV: %.2f %.2f %.2f %.2f' % (A, R, rowk['kR_0.1MeV'], rowk['kR_1.0MeV'], rowk['kR_5.0MeV'], rowk['kR_14.0MeV']))

# Thouless-type scales for U-239
hbarc = 197.327
vF = 0.27
for A in [56, 239]:
    R = 1.2 * A ** (1 / 3)
    P(f'  A={A}: R = {R:.2f} fm, hbar v_F/R = {hbarc*vF/R:.2f} MeV, hbar v_F/(2R) = {hbarc*vF/(2*R):.2f} MeV')
out['thouless'] = dict(U239_hbar_vF_over_R_MeV=hbarc * vF / (1.2 * 239 ** (1 / 3)))

# neutron star as a Fermi gas: entropy at T = 1e8 K with a = A/8 per MeV scaled by density (order of magnitude)
A_ns = 1.4 * 1.98841e30 / mn
kT = 8.617e-11 * 1e8  # MeV
out['neutron_star'] = dict(A=A_ns, kT_MeV=kT, S_over_kB_a_A8=2 * (A_ns / 8) * kT, S_over_kB_a_A15=2 * (A_ns / 15) * kT)
P(f'neutron star 1.4 Msun: A = {A_ns:.3e}; at T = 1e8 K (kT = {kT*1e3:.2f} keV) Fermi-gas entropy 2aT = {2*(A_ns/8)*kT:.2e} k_B (a = A/8) ; log10 of level spacing = -{2*(A_ns/8)*kT/math.log(10):.2e}')

json.dump(out, open(os.path.join(DATA, 'nuclei.json'), 'w'), indent=1)
print('\n'.join(rep))
