# Cross-check of numbers on which the four exploration notes differ or which the new sections quote.
# Usage: python crosscheck.py [zeros.npy]   (zeros.npy: float64 ordinates of zeta zeros, optional)
import sys, json, math, os
import numpy as np
from mpmath import mp, mpf, mpc, gamma, zeta, pi, log, quad, exp, beta as Beta, zetazero, diff, sqrt, digamma, polygamma
mp.dps = 30
OUT = {}

# 1. reference ensembles: spacing variance and <r>, unfolding by a polynomial fit of the staircase (bulk)
rng = np.random.default_rng(20261201)
def ens(kind, n=600, reps=400):
    rs, sp = [], []
    for _ in range(reps):
        if kind == 'GOE':
            A = rng.normal(size=(n, n)); H = (A + A.T)/2
        else:
            A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); H = (A + A.conj().T)/2
        e = np.linalg.eigvalsh(H)
        lo, hi = n//4, 3*n//4
        c = np.polyfit(e[lo:hi], np.arange(lo, hi), 5)
        u = np.polyval(c, e[lo:hi]); s = np.diff(u)
        sp.extend(s/s.mean())
        s0_ = np.diff(e[lo:hi])            # <r> from the raw spacings (no unfolding)
        rs.extend(np.minimum(s0_[1:], s0_[:-1])/np.maximum(s0_[1:], s0_[:-1]))
    sp = np.array(sp); rs = np.array(rs)
    return dict(var=float(sp.var()), r=float(rs.mean()), r_se=float(rs.std()/math.sqrt(len(rs)/2)), n=len(sp))
OUT['GOE_mc'] = ens('GOE'); OUT['GUE_mc'] = ens('GUE')
OUT['wigner_surmise_var'] = dict(GOE=4/math.pi - 1, GUE=3*math.pi/8 - 1)

# 2. zeros 1..1200
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    g = np.load(sys.argv[1])[:1200]
else:
    mp.dps = 20; g = np.array([float(zetazero(n).imag) for n in range(1, 1201)]); mp.dps = 30
unf = g/(2*np.pi)*np.log(g/(2*np.pi*np.e)) + 7/8
s = np.diff(unf); s = s/s.mean()
r = np.minimum(s[1:], s[:-1])/np.maximum(s[1:], s[:-1])
OUT['zeros_1_1200'] = dict(var=float(s.var()), r=float(r.mean()), frac_below_quarter=float((s < .25).mean()))

# 3. Veneziano three-channel identity: B(a,b)+B(b,c)+B(c,a) = prod Gamma_inf, a+b+c=1
def Ginf(s): return pi**(-s/2)*gamma(s/2)/(pi**(-(1-s)/2)*gamma((1-s)/2))
a, b = mpc('0.2', '0.7'), mpc('0.5', '-1.1'); c = 1 - a - b
lhs = Beta(a, b) + Beta(b, c) + Beta(c, a); rhs = Ginf(a)*Ginf(b)*Ginf(c)
OUT['veneziano_three_channel_relerr'] = float(abs(lhs/rhs - 1))

# 4. flux of grad log|zeta| through a circle of radius 1/2 around the first zero
rho = mpc('0.5', zetazero(1).imag)
def integrand(th):
    z = rho + mpf('0.5')*exp(1j*th)
    return (diff(zeta, z)/zeta(z)*mpf('0.5')*exp(1j*th)).real     # Re( zeta'/zeta * dz/(i dtheta) )
OUT['flux_first_zero'] = float(quad(integrand, [0, pi/2, pi, 3*pi/2, 2*pi]))

# 5. subtracted Planck Mellin transform at s = 1/2+3i and at the first zero
def planck(s, X=mpf(40)):
    # int_0^inf x^(s-1) [1/(e^x-1) - 1/x] dx for 0 < Re s < 1; the tail of -x^(s-2) beyond X is X^(s-1)/(s-1)
    # (0, eps): term-by-term integral of the series -1/2 + x/12 - x^3/720 + x^5/30240 - x^7/1209600;
    # (eps, X): variable u = log x, in which the integrand oscillates with fixed frequency Im s
    eps = mpf(1)/100
    head = -eps**s/(2*s) + eps**(s+1)/(12*(s+1)) - eps**(s+3)/(720*(s+3)) + eps**(s+5)/(30240*(s+5)) - eps**(s+7)/(1209600*(s+7))
    f = lambda u: exp(s*u)*(1/mp.expm1(exp(u)) - exp(-u))
    g = lambda x: x**(s-1)/mp.expm1(x)
    return head + quad(f, mp.linspace(log(eps), log(X), 120)) + quad(g, [X, 2*X, 4*X, mp.inf]) + X**(s-1)/(s-1)
for name, s0 in (('1/2+3i', mpc('0.5', '3')), ('first zero', mpc('0.5', zetazero(1).imag))):
    v = planck(s0)
    OUT['planck_strip_' + name] = dict(abs_integral=float(abs(v)), abs_residual=float(abs(v - gamma(s0)*zeta(s0))), abs_gamma=float(abs(gamma(s0))))

# 6. effective number of rungs: N_var(a, infinity) = (sum L^2 n^{-1-2a})^2 / sum L^4 n^{-2-4a}
def primes_upto(n):
    sv = np.ones(n+1, bool); sv[:2] = False
    for i in range(2, int(n**.5)+1):
        if sv[i]: sv[i*i::i] = False
    return np.nonzero(sv)[0]
P = primes_upto(10**7).astype(float)
def lam_sum(k, e):                      # sum_{p,m} (log p)^k p^{-m e}, tail by the prime number theorem
    x = P**(-e); tot = float(np.sum(np.log(P)**k * x/(1 - x)))
    X = 1e7; f = lambda u: mp.log(u)**(k-1)*u**(-e)
    return tot + float(quad(f, [X, mp.inf]))
C4 = lam_sum(4, 2.0)
OUT['C4'] = C4
for a_ in (0.5, 0.25, 0.1):
    w2 = lam_sum(2, 1 + 2*a_); w4 = lam_sum(4, 2 + 4*a_)
    OUT['Nvar_inf_a=%g' % a_] = w2*w2/w4
    OUT['V_a=%g' % a_] = w2/2
OUT['Nvar_small_a_coefficient_1/(16 C4)'] = 1/(16*C4)

# 7. liquid-drop terms of U-238, paper coefficients (MeV)
A, Z = 238, 92; aV, aS, aC, asym = 15.75, 17.8, 0.711, 23.7
ld = dict(volume=aV*A, surface=aS*A**(2/3), coulomb=aC*Z*Z/A**(1/3), symmetry=asym*(A-2*Z)**2/A, pairing=11.18/math.sqrt(A))
ld['total'] = ld['volume'] - ld['surface'] - ld['coulomb'] - ld['symmetry'] + ld['pairing']
ld['measured'] = 1801.69; ld['fissility'] = ld['coulomb']/(2*ld['surface'])
r0 = 1.2; R = r0*A**(1/3); sig = aS/(4*math.pi*r0*r0)
ld.update(R_fm=R, sigma_MeV_fm2=sig, laplace_MeV_fm3=2*sig/R)
hc, e2, m = 197.327, 1.43996, 931.494
for lam in (2, 3, 4):
    C = (lam-1)*(lam+2)*R*R*sig - 3/(2*math.pi)*(lam-1)/(2*lam+1)*Z*Z*e2/R
    B = 3*A*m*R*R/(4*math.pi*lam)/hc**2
    ld['C%d_MeV' % lam] = C; ld['hw%d_MeV' % lam] = math.sqrt(C/B)
ld['pion_range_fm'] = hc/139.570; ld['gap_12/sqrtA'] = 12/math.sqrt(A)
ld['coulomb_barrier_alpha_MeV'] = 2*90*e2/(1.2*(234**(1/3)+4**(1/3)))
OUT['liquid_drop_U238'] = ld

# 8. Hardy-Ramanujan against exact partitions (Bethe formula for one equidistant fermion ladder)
def partitions(N):
    p = [1] + [0]*N
    for k in range(1, N+1):
        for n in range(k, N+1): p[n] += p[n-k]
    return p
p = partitions(1000)
OUT['bethe_over_exact_p(n)'] = {n: float(mp.exp(pi*sqrt(mpf(2*n)/3))/(4*n*sqrt(3))/p[n]) for n in (10, 100, 1000)}

# 9. BCS constant and polygamma
OUT['psi2(1/2)+14zeta(3)'] = float(abs(polygamma(2, mpf(1)/2) + 14*zeta(3)))
OUT['7zeta3/(8pi^2)'] = float(7*zeta(3)/(8*pi**2))

# 10. photon-sphere family and tower, one solar mass
GMc3 = 6.67430e-11*1.98841e30/2.99792458e8**3
OUT['one_solar_mass'] = dict(GM_over_c3_microsec=GMc3*1e6, tower_real_part_Hz=math.log(3)/(8*math.pi)/(2*math.pi*GMc3),
    photon_sphere_spacing_Hz=1/(3*math.sqrt(3))/(2*math.pi*GMc3), damping_time_microsec=6*math.sqrt(3)*GMc3*1e6,
    kappa_per_s=1/(4*GMc3))
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_l_forces', 'crosscheck.json'), 'w'), indent=1, default=str)
print(json.dumps(OUT, indent=1, default=str))
