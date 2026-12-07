"""Numbers for prereg-1 (kind C): prime-power comb template, Planck 2018 TE and EE.
ONLY the multipole, error columns and the best-fit theory are read here; the measured D_l columns of TE and EE are not loaded."""
import sys, json, numpy as np
from scipy.special import loggamma
dd = sys.argv[1]
th = np.loadtxt(dd + '/COM_PowerSpect_CMB-base-plikHM-TTTEEE-lowl-lowE-lensing-minimum-theory_R3.01.txt')
def T(w): return np.exp(loggamma(1 - 0.5j*w) - loggamma(1.5 - 0.5j*w))*np.sqrt(np.pi)/2
def mangoldt(N):
    o = []
    for n in range(2, N+1):
        p = next(q for q in range(2, n+1) if n % q == 0); k = n
        while k % p == 0: k //= p
        if k == 1: o.append((n, np.log(p)))
    return o
PP = mangoldt(97); WMAX = 100.0
out = {'template': {}}
for a in (0.25, 0.5, 1.0):
    c = {n: 2*L*n**(-0.5-a) for n, L in PP}
    out['template'][str(a)] = {'c_n': {str(n): c[n] for n in (2, 3, 4, 5, 7, 8, 9, 11, 13)}, 'ratio_to_c2': {str(n): c[n]/c[2] for n in (3, 4, 5, 7, 8, 9, 11, 13)}}
out['freq_ratio_to_omega2'] = {str(n): np.log(n)/np.log(2) for n in (3, 4, 5, 7, 8, 9, 11, 13)}
chan = {}
for name, col, f in (('TT', 1, 'COM_PowerSpect_CMB-TT-full_R3.01.txt'), ('TE', 2, 'COM_PowerSpect_CMB-TE-full_R3.01.txt'), ('EE', 3, 'COM_PowerSpect_CMB-EE-full_R3.01.txt')):
    d = np.loadtxt(dd + '/' + f, usecols=(0, 2, 3)); m = d[:, 0] >= 30
    l = d[m, 0]; sig = 0.5*(d[m, 1] + d[m, 2]); thD = np.interp(l, th[:, 0], th[:, col])
    g = thD/sig; x = np.log(l/694.0)
    Q, _ = np.linalg.qr(np.stack([g*x**k for k in range(4)], 1))
    chan[name] = (l, g, x, Q)
out['n_l'] = {k: int(len(v[0])) for k, v in chan.items()}; out['l_max'] = {k: float(v[0][-1]) for k, v in chan.items()}
def fisher(name, s, a, t0s):
    l, g, x, Q = chan[name]; proj = lambda v: v - Q @ (Q.T @ v)
    teeth = [(n, L) for n, L in PP if s*np.log(n) <= WMAX]
    ns = np.array([n for n, _ in teeth], float); Ls = np.array([L for _, L in teeth]); w = s*np.log(ns); Tw = T(w)
    B = np.concatenate([proj(g[:, None]*np.cos(np.outer(x, w))), proj(g[:, None]*np.sin(np.outer(x, w)))], 1); G = B.T @ B
    ph = np.outer(t0s, np.log(ns)) + np.angle(Tw)[None, :]; wt = -2*Ls*ns**(-0.5-a)*np.abs(Tw)
    U = np.concatenate([wt*np.cos(ph), -wt*np.sin(ph)], 1)
    return np.einsum('ti,ti->t', U @ G, U), len(teeth)
t0s = np.arange(0, 100, 0.025)
# (i) replication point from the TT scan (already known): s = 46.528, a = 0.5, eps_TT = 0.0321 +- 0.0080
rep = {}
for a, eTT, sTT in ((0.25, 0.0239, 0.0059), (0.5, 0.0321, 0.0080), (1.0, 0.0528, 0.0133)):
    s = 46.528 if a < 1 else 46.428
    F = {k: fisher(k, s, a, t0s)[0] for k in chan}
    Fpol = F['TE'] + F['EE']
    rep[str(a)] = {'s': s, 'eps_TT': eTT, 'sigma_TT_scan': sTT,
                   'sigma_eps_TT_median_t0': float(np.median(F['TT']**-.5)), 'sigma_eps_TE_median_t0': float(np.median(F['TE']**-.5)),
                   'sigma_eps_EE_median_t0': float(np.median(F['EE']**-.5)), 'sigma_eps_TE+EE_median_t0': float(np.median(Fpol**-.5)),
                   'sigma_eps_TE+EE_min_max_t0': [float((Fpol**-.5).min()), float((Fpol**-.5).max())],
                   'expected_z_in_TE+EE_if_eps_TT_true': float(eTT/np.median(Fpol**-.5))}
out['replication'] = rep
# (ii) blind-scan sensitivity in polarisation, median over t0
sens = {}
for a in (0.25, 0.5, 1.0):
    sens[str(a)] = {}
    for s in (5, 10, 20, 40, 80):
        F = {k: fisher(k, s, a, t0s) for k in chan}
        sens[str(a)][str(s)] = {'n_teeth': F['TT'][1], 'TT': float(np.median(F['TT'][0]**-.5)), 'TE': float(np.median(F['TE'][0]**-.5)),
                                'EE': float(np.median(F['EE'][0]**-.5)), 'TE+EE': float(np.median((F['TE'][0]+F['EE'][0])**-.5)),
                                'TT+TE+EE': float(np.median((F['TT'][0]+F['TE'][0]+F['EE'][0])**-.5))}
out['sigma_eps'] = sens
# (iii) companions of a tone at omega = 32.0 if it is tooth n of a comb (thin-shell C_l-space amplitude ratios)
comp = {}
for n0 in (2, 3, 4, 5, 7):
    s = 32.0/np.log(n0); comp[str(n0)] = {'s': s, 'companions': {}}
    for a in (0.25, 0.5, 1.0):
        comp[str(n0)]['companions'][str(a)] = [{'n': n, 'omega': s*np.log(n), 'P_amp_ratio': (L*n**(-.5-a))/(np.log(n0 if n0 not in (4,) else 2)*n0**(-.5-a)),
              'Cl_amp_ratio': (L*n**(-.5-a)*abs(T(s*np.log(n))))/(np.log(2 if n0 == 4 else n0)*n0**(-.5-a)*abs(T(32.0)))}
              for n, L in PP if n != n0 and s*np.log(n) <= 100 and n <= 13]
out['tone32_companions'] = comp
# TT scan record at those s (already-looked data; from comb_scan.npy)
try:
    cs = np.load(sys.argv[3]); ss = cs[0]
    out['TT_scan_record_max_absz_at_s'] = {str(n0): {'s': 32.0/np.log(n0), 'a0.25': float(cs[1][np.argmin(abs(ss-32/np.log(n0)))]), 'a0.5': float(cs[2][np.argmin(abs(ss-32/np.log(n0)))]), 'a1': float(cs[3][np.argmin(abs(ss-32/np.log(n0)))])} for n0 in (2, 3, 4, 5, 7)}
except Exception as e: out['TT_scan_record'] = str(e)
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
