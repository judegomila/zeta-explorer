import json, math, sys
import numpy as np
hbar = 6.582119569e-16  # eV s
T = 1.4099634525447706e17; bSF = 5.45e-7
out = {'Gamma_alpha_eV': hbar*math.log(2)/T, 'Gamma_SF_eV': hbar*math.log(2)/T*bSF, 'T_SF_partial_y': 4.468e9/bSF}
# SEMF (Krane-type coefficients, MeV)
A, Z = 238, 92; N = A - Z
aV, aS, aC, aA, aP = 15.5, 16.8, 0.72, 23.0, 34.0
Bk = aV*A - aS*A**(2/3) - aC*Z*(Z-1)/A**(1/3) - aA*(A-2*Z)**2/A + aP*A**(-0.75)
out['SEMF_Krane'] = {'coeff_MeV': dict(aV=aV, aS=aS, aC=aC, aSym=aA, aPair_Am34=aP), 'B_MeV': Bk, 'B_exp_MeV': 7.5701262*238,
                     'terms_MeV': dict(volume=aV*A, surface=-aS*A**(2/3), coulomb=-aC*Z*(Z-1)/A**(1/3), symmetry=-aA*(A-2*Z)**2/A, pairing=aP*A**(-0.75))}
out['Z2_over_A'] = Z*Z/A; out['fissility_x_with_(Z2/A)crit=2aS/aC'] = (Z*Z/A)/(2*aS/aC)
# beta2 from B(E2)up = 12.09 e2 b2 (Raman 2001), R0 = 1.2 A^(1/3) fm
R0 = 1.2*A**(1/3); out['beta2_from_BE2_12.09'] = 4*math.pi/(3*Z*R0**2/100)*math.sqrt(12.09)
# reduced width amplitudes gamma^2 = Gamma_n/(2 P), P = k a_c, ENDF conventions
AWRI = 236.006; ac = 1.23*AWRI**(1/3) + 0.8      # fm
kfac = 2.196771e-4*AWRI/(AWRI+1)                 # fm^-1 per sqrt(eV)
out['channel_radius_fm'] = ac; out['k_per_sqrt_eV_fm^-1'] = kfac
rows = [l.strip().split(',') for l in open(sys.argv[1]) if not l.startswith('#')][1:]
E = np.array([float(r[0]) for r in rows]); L = np.array([int(r[1]) for r in rows]); Gn = np.array([float(r[3]) for r in rows])
m = (L == 0) & (E > 0) & (E <= 2500)
g2 = Gn[m]/(2*kfac*np.sqrt(E[m])*ac)             # eV
out['gamma2_first6_eV'] = [float(x) for x in g2[np.argsort(E[m])][:6]]
out['mean_gamma2_eV_0-2.5keV'] = float(g2.mean())
mu_c2 = 939.565420e6*AWRI/(AWRI+1); hbarc = 197.3269804e6  # eV fm
wl = hbarc**2/(mu_c2*ac**2); out['wigner_unit_hbar2_over_mu_a2_eV'] = wl
out['mean_theta2_dimensionless'] = float(g2.mean()/wl)
out['pole_strength_gamma2_over_D'] = float(g2.sum()/2500.0)
out['Gamma_over_D_typical'] = (0.0233 + 0.00229*math.sqrt(1000))/21.2
# zeta comparison scale: height T at which zero mean spacing 2pi/log(T/2pi); number of levels
out['URR_at_20keV'] = {'D0_eV': 21.19539, 'mean_Gn0_eV': 2.166814e-3, 'S0': 2.166814e-3/21.19539, 'mean_Gg_eV': 2.332123e-2}
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
