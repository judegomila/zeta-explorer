"""Gaussian (Rice) predictions with the exact random-matrix form factors. Units: mean spacing 1, kappa = Gamma (FWHM).
Spectral density of an observable in tau = t/(2 pi) (Heisenberg time = 1):  S(tau) = tau^(2q) [K(tau) + w] exp(-2 pi kappa tau)
  q = 0: Lorentzian-weighted sums (delay, absorption);  q = 1: eta-derivative shapes (determinant delay, loss dominated)
  w = variance of the level weights / mean^2 (0 for equal weights; 2/(beta M) for M positions or weak ports).
usage: analytic.py OUT.json
"""
import sys, json, numpy as np
from scipy import integrate
def K2(t): return np.where(t < 1, t, 1.0)
def K1(t):
    t = np.asarray(t, float); tt = np.maximum(t, 1e-300)
    return np.where(t <= 1, 2*tt - tt*np.log(1+2*tt), 2 - tt*np.log((2*tt+1)/np.maximum(2*tt-1, 1e-300)))
KF = {2: K2, 1: K1, 0: lambda t: np.ones_like(np.asarray(t, float))}
def mom(S, k, extra=None):
    f = (lambda t: (2*np.pi*t)**k*S(t)) if extra is None else (lambda t: (2*np.pi*t)**k*S(t)*extra(t))
    return integrate.quad(f, 0, 1, limit=400)[0] + integrate.quad(f, 1, np.inf, limit=400)[0]
def rice(S): return float(np.sqrt(mom(S, 4)/mom(S, 2))/(2*np.pi))     # maxima per spacing
def acf(S, e):
    return np.array([integrate.quad(lambda t: S(t), 0, 1, weight='cos', wvar=2*np.pi*x, limit=400)[0] +
                     integrate.quad(lambda t: S(t), 1, np.inf, weight='cos', wvar=2*np.pi*x, limit=400)[0] if x > 0 else mom(S, 0) for x in e])
def discrete(S, step):          # maxima per spacing counted on a grid of this step (Gaussian process), exact
    c0, c1, c2 = acf(S, [0, step, 2*step]); rho = (c0 - 2*c1 + c2)/(2*(c0 - c1)); return float((0.25 + np.arcsin(rho)/(2*np.pi))/step)
def spec(beta, kap, q=0, w=0.0): return lambda t: t**(2*q)*(KF[beta](t) + w)*np.exp(-2*np.pi*kap*t)
out = {}
KAP = [0.5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 20, 50]
tab = {}
for beta in (2, 1):
    for kap in KAP:
        r = {'v_eq': rice(spec(beta, kap))*kap, 'd_inf': rice(spec(beta, kap, 1))*kap}
        for M in (1, 2, 5, 10, 20, 50, 100, 200, 500):
            r['P_%d' % M] = rice(spec(beta, kap, 0, 2/(beta*M)))*kap; r['d_%d' % M] = rice(spec(beta, kap, 1, 2/(beta*M)))*kap
        # width disorder, gamma-distributed widths with relative sd s: S = g(u) - g(u/2)^2 + g(u/2)^2 K, u = 2 pi kappa tau
        for s in (0.02, 0.05, 0.1, 0.2, 0.3):
            g = lambda u: (1 + u*s*s)**(-1/s**2)
            S = lambda t: g(2*np.pi*kap*t) - g(np.pi*kap*t)**2 + g(np.pi*kap*t)**2*KF[beta](t)
            r['v_sig%.2f' % s] = rice(S)*kap
        # autocorrelation of v_eq: first zero and minimum
        e = np.linspace(0, 4*kap, 801); C = acf(spec(beta, kap), e); i = np.nonzero(C < 0)[0][0]
        r['acf_zero_over_Gamma'] = float((e[i-1] + (e[i]-e[i-1])*C[i-1]/(C[i-1]-C[i]))/kap)
        r['acf_min'] = float(C.min()/C[0]); r['acf_argmin_over_Gamma'] = float(e[np.argmin(C)]/kap)
        r['var_v'] = float(2*mom(spec(beta, kap), 0))
        r['disc24'] = {nm: discrete(S, kap/24)*kap for nm, S in (('v_eq', spec(beta, kap)), ('d_inf', spec(beta, kap, 1)), ('P_1', spec(beta, kap, 0, 2/beta)), ('d_1', spec(beta, kap, 1, 2/beta)))}
        tab['beta%d|%g' % (beta, kap)] = r
out['rice'] = tab
# pure limits t^p e^{-t}: continuous and discrete-grid densities, Gamma = 1
lim = {}
for p in (0, 1, 2, 3):
    S = lambda t, p=p: t**p*np.exp(-2*np.pi*t)
    lim['p%d' % p] = {'rice': rice(S), 'closed': float(np.sqrt((p+3)*(p+4))/(2*np.pi)), 'grid': {('%g' % (1/k)): discrete(S, 1/k) for k in (48, 32, 24, 16, 12, 8, 6, 4, 3, 2, 1)}}
out['limits'] = lim
# Gaussian smoothing (rms width s, units of Gamma) and white noise for p = 1 (equal-weight delay), Gamma = 1:
# S(t) = t e^{-t} e^{-s^2 t^2} + nu e^{-s^2 t^2},  nu = noise spectral density / signal: nu = (step/Gamma)/SNR * (norm)
sm = {}
for s in (0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0):
    for nu in (0, 1e-5, 1e-4, 1e-3, 1e-2):
        # signal spectrum normalised so that var = int_0^inf t e^{-t} dt = 1 (one-sided in t, Gamma = 1); white noise of per-sample
        # variance sigma^2 on step delta has one-sided density sigma^2 delta/pi; nu = sigma^2 delta/(pi var_signal Gamma)
        I = lambda k: integrate.quad(lambda t: t**k*(t*np.exp(-t) + nu)*np.exp(-s*s*t*t), 0, np.inf, limit=400)[0]
        if s == 0 and nu > 0: continue
        sm['s=%g,nu=%g' % (s, nu)] = float(np.sqrt(I(4)/I(2))/(2*np.pi))
out['smoothing_noise_p1'] = sm
json.dump(out, open(sys.argv[1], 'w'), indent=1)
for k, r in tab.items(): print(k, {a: round(b, 4) for a, b in r.items() if not isinstance(b, dict)})
print(json.dumps(lim, indent=0)); print(sm)
