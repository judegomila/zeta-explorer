"""Numbers for prereg-2 (kind A): equal-width (trace) observable of a rigid spectrum, and port-weighted variants.
v(x) = (1/pi) sum_n h/((x-x_n)^2+h^2) * ... in units: mean spacing 1, FWHM Gamma = kappa, h = kappa/2."""
import numpy as np, json, sys
from scipy import integrate
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def K_gue(t): return np.minimum(t, 1.0)
def K_goe(t):
    t = np.asarray(t, float); o = np.empty_like(t)
    m = t <= 1; o[m] = 2*t[m] - t[m]*np.log(1+2*t[m]); o[~m] = 2 - t[~m]*np.log((2*t[~m]+1)/(2*t[~m]-1)); return o
def K_poi(t): return np.ones_like(np.asarray(t, float))
def mom(K, g, k, extra=lambda t: 1.0):
    f = lambda t: t**k * K(np.array([t]))[0] * np.exp(-g*t) * extra(t)
    return integrate.quad(f, 0, 1, limit=200)[0] + integrate.quad(f, 1, np.inf, limit=200)[0]
out = {'rice_constants': {'cross_section_sqrt3_over_pi': 3**.5/np.pi, 'squared_lorentzian_3_over_pi_sqrt2': 3/(np.pi*2**.5),
       'trace_sqrt5_over_pi': 5**.5/np.pi, 'port_weighted_detS_delay_sqrt30_over_2pi': 30**.5/(2*np.pi),
       'port_weighted_rigid_limit_sqrt42_over_2pi': 42**.5/(2*np.pi)}}
kap = [0.1, 0.2, 0.34, 0.5, 1, 2, 3, 5, 8]
an = {}
for name, K in (('GUE', K_gue), ('GOE', K_goe), ('Poisson', K_poi)):
    rows = []
    for k in kap:
        g = 2*np.pi*k
        m0, m2, m4 = mom(K, g, 0), mom(K, g, 2), mom(K, g, 4)
        var = 2*m0                                  # var of v = tau/<tau>
        rice = np.sqrt(m4/m2)                       # maxima per level (Gaussian Rice)
        # autocorrelation C(e) = int K e^{-g t} cos(2 pi e t) dt, e in spacings; first zero and minimum
        es = np.linspace(0, 6*max(k, .3), 1201)
        C = np.array([mom(K, g, 0, extra=lambda t, e=e: np.cos(2*np.pi*e*t)) for e in es])
        sg = np.nonzero(np.diff(np.sign(C)) != 0)[0]
        e0 = float(es[sg[0]] - C[sg[0]]*(es[sg[0]+1]-es[sg[0]])/(C[sg[0]+1]-C[sg[0]])) if len(sg) else None
        rows.append({'kappa': k, 'var_v': var, 'var_times_2pi2kappa2': var*2*np.pi**2*k*k, 'rice_max_per_level': rice,
                     'rice_times_kappa': rice*k, 'acf_first_zero_over_Gamma': (e0/k if e0 else None),
                     'acf_min_over_C0': float(C.min()/C[0]), 'acf_argmin_over_Gamma': float(es[np.argmin(C)]/k)})
    an[name] = rows
out['analytic'] = an
# port-weighted det S delay in the loss-dominated regime: spectrum t^2 e^{-g t} [ (1-q) + q K ], q = <w>^2/<w^2>
pw = []
for q, lab in ((0.5, 'unitary, 1 port (exponential weights)'), (1/3., 'orthogonal, 1 port (Porter-Thomas)')):
    K = K_gue if q == 0.5 else K_goe
    for k in (1, 2, 3, 5, 8):
        g = 2*np.pi*k; KK = lambda t: (1-q) + q*K(t)
        m2, m4 = mom(KK, g, 4), mom(KK, g, 6)
        pw.append({'case': lab, 'kappa': k, 'rice_times_kappa': float(np.sqrt(m4/m2)*k)})
out['port_weighted_analytic'] = pw
# ---------- direct simulation ----------
def spectrum(N, beta):
    if beta == 2:
        A = rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)); H = (A + A.conj().T)/2; s2 = N
    else:
        A = rng.standard_normal((N, N)); H = (A + A.T)/2; s2 = N/2
    w, V = np.linalg.eigh(H); R = 2*np.sqrt(s2); u = np.clip(w/R, -1, 1)
    return N*(0.5 + (u*np.sqrt(1-u*u) + np.arcsin(u))/np.pi), np.abs(V[0])**2*N     # unfolded levels, port weights
def count_max(y): return int(np.sum((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])))
N, NM = 400, 40
sim = {}
for beta, name in ((2, 'GUE'), (1, 'GOE'), (0, 'Poisson')):
    acc = {k: [0, 0.0, 0.0, 0, 0] for k in kap}; accp = {k: [0, 0] for k in kap}
    for r in range(NM):
        if beta: x, wts = spectrum(N, beta)
        else: x = np.sort(rng.uniform(0, N, N)); wts = rng.exponential(1, N)
        lo, hi = 0.35*N, 0.65*N
        for k in kap:
            h = k/2; dx = min(0.02, h/10); xs = np.arange(lo, hi, dx)
            v = np.zeros(len(xs)); d = np.zeros(len(xs))
            for i in range(0, len(xs), 4000):
                D = xs[i:i+4000, None] - x[None, :]
                v[i:i+4000] = (h/(D*D + h*h)).sum(1)/np.pi
                d[i:i+4000] = (wts[None, :]*(D*D - h*h)/(D*D + h*h)**2).sum(1)
            a = acc[k]; a[0] += count_max(v); a[1] += v.sum(); a[2] += (v*v).sum(); a[3] += len(v); a[4] += 1
            accp[k][0] += count_max(d); accp[k][1] += 1
    L = 0.3*N
    sim[name] = [{'kappa': k, 'max_per_level': acc[k][0]/(acc[k][4]*L), 'max_per_level_times_kappa': acc[k][0]/(acc[k][4]*L)*k,
                  'n_maxima': acc[k][0], 'mean_v': acc[k][1]/acc[k][3], 'var_v': acc[k][2]/acc[k][3] - (acc[k][1]/acc[k][3])**2,
                  'portweighted_delay_max_per_level_times_kappa': accp[k][0]/(accp[k][1]*L)*k, 'portweighted_n_maxima': accp[k][0]} for k in kap]
out['simulation'] = {'N': N, 'matrices': NM, 'window': 'central 30 % of unfolded spectrum', 'results': sim}
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
