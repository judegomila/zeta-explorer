# Check: the toy S-matrix at bridge thickness a = 1/2 equals the scattering matrix of the modular surface
# phi(s) = sqrt(pi) Gamma(s-1/2) zeta(2s-1) / (Gamma(s) zeta(2s))  (Selberg; Faddeev-Pavlov; Lax-Phillips), up to one Blaschke factor.
import json, os
from mpmath import mp, mpf, mpc, zeta, gamma, pi, sqrt, conj, zetazero, findroot
mp.dps = 30; HERE = os.path.dirname(os.path.abspath(__file__))
xi = lambda s: s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
Xi = lambda z: xi(mpf(1)/2 + 1j*z)
Theta = lambda z, a: Xi(z - 1j*a)/Xi(z + 1j*a)
phi = lambda s: sqrt(pi)*gamma(s - mpf(1)/2)*zeta(2*s - 1)/(gamma(s)*zeta(2*s))
out = {'identity: Theta_{1/2}(2k) * phi(1/2+ik) * (1-2ik)/(1+2ik) + 1': []}
for k in [mpf('0.3'), mpf('2.7'), mpf('7.0673625'), mpc('5.1', '0.4'), mpc('11', '-0.1')]:
    v = Theta(2*k, mpf(1)/2)*phi(mpf(1)/2 + 1j*k)*(1 - 2j*k)/(1 + 2j*k) + 1
    out['identity: Theta_{1/2}(2k) * phi(1/2+ik) * (1-2ik)/(1+2ik) + 1'].append({'k': str(k), 'abs': float(abs(v))})
out['abs_phi_on_line'] = float(abs(phi(mpc('0.5', '3.3'))))
# resonances of phi: poles at s = rho/2, i.e. k = gamma/2 + i/4 (convention s = 1/2 + i k), E = 2k = gamma + i/2
g1 = zetazero(1).imag
k1 = g1/2 + 0.25j
out['1/phi at k = gamma_1/2 + i/4'] = float(abs(1/phi(mpf(1)/2 + 1j*k1)))
out['Theta_{1/2} pole check: 1/Theta at E = gamma_1 - i/2'] = float(abs(1/Theta(g1 - 0.5j, mpf(1)/2)))
out['lambda = 1/4 + k^2 at first resonance'] = str(mpf(1)/4 + k1**2)
json.dump(out, open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'hm_modular.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
