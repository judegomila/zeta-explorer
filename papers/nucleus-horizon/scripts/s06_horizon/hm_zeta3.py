# HORIZON_MODEL item (5): zeta(3) checks that involve thermal / horizon quantities.
import json, os
from mpmath import mp, mpf, zeta, pi, gamma, log, exp, quad, inf, sqrt, psi, stieltjes, factorial, euler, taylor, polygamma
HERE = os.path.dirname(os.path.abspath(__file__)); mp.dps = 40
out = {}
xi = lambda s: s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
z3 = zeta(3)
# 5a. Planck-kernel rewritings (hbar = c = k_B = 1)
n_over_T3 = quad(lambda x: x**2/(exp(x)-1), [0, 5, 50, inf])/pi**2
u_over_T4 = quad(lambda x: x**3/(exp(x)-1), [0, 5, 50, inf])/pi**2
out['5a'] = {'n/T^3': float(n_over_T3), 'n/T^3 - 2zeta3/pi^2': float(n_over_T3 - 2*z3/pi**2), 'n/T^3 - (4/(3pi)) xi(3)': float(n_over_T3 - 4/(3*pi)*xi(3)),
             'u/T^4': float(u_over_T4), 'u/T^4 - xi(4)': float(u_over_T4 - xi(4)), 's/n': float(4*u_over_T4/(3*n_over_T3)), 's/n - pi xi(4)/xi(3)': float(4*u_over_T4/(3*n_over_T3) - pi*xi(4)/xi(3)),
             'mean_photon_energy_over_kT = pi^4/(30 zeta3)': float(pi**4/(30*z3))}
# 5b. Hawking emission, ideal blackbody (photons only), solar mass
G = mpf('6.67430e-11'); c = mpf(299792458); hbar = mpf('1.054571817e-34'); kB = mpf('1.380649e-23'); eV = mpf('1.602176634e-19'); Msun = mpf('1.98841e30')
M = Msun; rs = 2*G*M/c**2; TH = hbar*c**3/(8*pi*G*M*kB); S = 4*pi*G*M**2/(hbar*c)
ndens = 2*z3/pi**2*(kB*TH/(hbar*c))**3
flux = c*ndens/4
sb = pi**2*kB**4/(60*hbar**3*c**2)
res = {'T_H_K': float(TH), 'S_BH_over_kB': float(S), 'photon_density_at_T_H_per_m3': float(ndens), 'mean_photon_energy_eV': float(pi**4/(30*z3)*kB*TH/eV),
       'entropy_lost_per_photon_kB': float(pi**4/(30*z3)), 'entropy_carried_per_photon_kB': float(2*pi**4/(45*z3)), 'bits_per_photon_lost': float(pi**4/(30*z3)/log(2)),
       'total_photons_over_lifetime = 30 zeta3/pi^4 * S': float(30*z3/pi**4*S), 'radiation_entropy_total_over_kB = (4/3) S': float(4*S/3)}
for name, area in [('A = 4 pi r_s^2', 4*pi*rs**2), ('A = 27 pi r_s^2 (geometric-optics emitting area)', 27*pi*rs**2)]:
    P = sb*TH**4*area; rate = flux*area
    res[name] = {'photons_per_s': float(rate), 'power_W': float(P), 'seconds_per_photon': float(1/rate), 'lifetime_s = Mc^2/(3P)': float(M*c**2/(3*P)), 'lifetime_yr': float(M*c**2/(3*P)/mpf('3.15576e7'))}
out['5b_hawking_solar_mass_blackbody'] = res
# 5c. thermal factor of the dilation S-matrix (beta = 2 pi): moments
out['5c'] = {'int E^2/(e^{2 pi E}+1) dE': float(quad(lambda E: E**2/(exp(2*pi*E)+1), [0, 1, 5, inf])), '3 zeta3/(16 pi^3)': float(3*z3/(16*pi**3)),
             'int E^2/(e^{2 pi E}-1) dE': float(quad(lambda E: E**2/(exp(2*pi*E)-1), [0, 1, 5, inf])), 'zeta3/(4 pi^3)': float(z3/(4*pi**3)),
             'int E/(e^{2 pi E}-1) dE = 1/24': float(quad(lambda E: E/(exp(2*pi*E)-1), [0, 1, 5, inf])),
             'int E/(e^{2 pi E}+1) dE = 1/48': float(quad(lambda E: E/(exp(2*pi*E)+1), [0, 1, 5, inf]))}
# 5d. cumulants c_k of 2 kappa e^{t/4} versus Keating-Snaith cumulants Q_{k+1}
# log xi(s) = log[(s-1) zeta(s)] + loggamma(s/2+1) - (s/2) log pi ; c_k = 2^k (log xi)^(k)(1)
K = 8
aco = [mpf(1)] + [(-1)**(n-1)*stieltjes(n-1)/factorial(n-1) for n in range(1, K+2)]   # (s-1)zeta(s) = sum a_n (s-1)^n
lco = [mpf(0)]*(K+2)                                                                  # log series
for n in range(1, K+2):
    lco[n] = aco[n] - sum(j*lco[j]*aco[n-j] for j in range(1, n))/n
rows = []
for k in range(2, K+1):
    arith = 2**k*factorial(k)*lco[k]                       # from (s-1) zeta(s): Stieltjes constants
    gam = polygamma(k-1, mpf(3)/2)                         # from Gamma(s/2+1): 2^k 2^-k psi^(k-1)(3/2)
    ck = arith + gam
    sigma_k = ck/(2**k*factorial(k-1)*(-1)**(k-1))         # sum over zeros rho^-k
    Qk1 = (-1)**(k+1)*(1 - mpf(2)**(-k))*factorial(k)*zeta(k)   # Keating-Snaith cumulant Q_{k+1} of Re log Z (N -> inf)
    zeta_part = (-1)**k*factorial(k-1)*(2**k - 1)*zeta(k)
    rows.append({'k': k, 'c_k': float(ck), 'sigma_k=sum rho^-k': float(sigma_k), 'gamma_rail_term psi^(k-1)(3/2)': float(gam), 'zeta(k)_part_of_c_k': float(zeta_part),
                 'KS_Q_{k+1}': float(Qk1), 'zeta_part + (2^k/k) Q_{k+1}': float(zeta_part + mpf(2)**k/k*Qk1),
                 'c_k/Q_{k+1}': float(ck/Qk1), 'gamma_rail - zeta_part - (-1)^(k+1) (k-1)! 2^k': float(gam - zeta_part - (-1)**(k+1)*factorial(k-1)*2**k)})
out['5d_cumulants_vs_keating_snaith'] = rows
out['5d_c3_closed_form_check'] = float(16 - 14*z3 + 16*euler**3 + 48*euler*stieltjes(1) + 24*stieltjes(2))
# KS check: Q_k = (1 - 2^{1-k}) sum_j psi^(k-1)(j), k = 4 : 21 zeta(3)/4
from mpmath import nsum
out['5d_KS_Q4_direct_sum'] = float((1 - mpf(2)**(-3))*nsum(lambda j: polygamma(3, j), [1, inf])); out['5d_21zeta3/4'] = float(21*z3/4)
json.dump(out, open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'hm_zeta3.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
