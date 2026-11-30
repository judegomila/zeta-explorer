# HORIZON_MODEL item (4): open system with S-matrix Theta_a(E) = Xi(E - ia)/Xi(E + ia), resonances gamma - i a.
# Closed-system levels e_n = zeros of A_a(t) = Re xi(1/2+a+it); reduced widths c_n = 1/phi'(e_n);
# effective Hamiltonian of rank-one coupling: H_eff = diag(e_n) - i v v^T, v_n = sqrt(c_n).
# usage: python hm_toy.py <zeros.npy> <a> <Tmax>
import json, sys, os, math, numpy as np
from mpmath import mp, mpf, mpc, zeta, loggamma, log, pi, psi, re, im, exp, gamma
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
mp.dps = 18
zs = np.load(sys.argv[1]); a = float(sys.argv[2]); Tmax = float(sys.argv[3])
out = {'a': a, 'Tmax': Tmax}
LOGPI = math.log(math.pi)
def w(t):   # complex number with the same phase as xi(1/2+a+it), modulus rescaled
    s = mpc(0.5 + a, t)
    th = float(im(loggamma(s/2))) - t/2*LOGPI
    v = complex(s*(s-1)*zeta(s))
    return v*complex(math.cos(th), math.sin(th))
f = lambda t: w(t).real
step = 0.04
ts = np.arange(step/2, Tmax + step, step)
ws = np.array([w(float(t)) for t in ts])
ph = np.unwrap(np.angle(ws))
ph -= 2*np.pi*round((ph[0])/(2*np.pi))     # xi(1/2+a) > 0, so phi(0+) = 0
out['max_phase_step'] = float(np.max(np.abs(np.diff(ph))))
out['min_phase_step'] = float(np.min(np.diff(ph)))        # > 0 everywhere iff the phase increases on the grid
fr = ws.real
idx = np.nonzero(np.sign(fr[:-1])*np.sign(fr[1:]) < 0)[0]
en = np.array([brentq(f, ts[i], ts[i+1], xtol=1e-12) for i in idx])
en = en[en <= Tmax]
out['n_levels'] = int(len(en))
out['count_from_phase'] = float(np.interp(Tmax, ts, ph)/np.pi + 0.5)   # levels sit at phi = pi/2 mod pi
out['n_zeta_zeros_below_Tmax'] = int(np.sum(zs <= Tmax))
# phase derivative phi'(E) = Re xi'/xi(1/2+a+iE) = sum over +-gamma of a/((E-gamma)^2+a^2)  (first 10^6 zeros, all on the line)
tail = 2*a*(math.log(zs[-1]/(2*math.pi)) + 1)/(2*math.pi*zs[-1])
def phip(E):
    E = np.atleast_1d(E); r = np.empty(len(E))
    for j, e in enumerate(E):
        r[j] = np.sum(a/((e - zs)**2 + a*a) + a/((e + zs)**2 + a*a)) + tail
    return r
def phip_exact(E):
    s = mpc(0.5 + a, E)
    return float(re(1/s + 1/(s-1) - log(pi)/2 + psi(0, s/2)/2 + zeta(s, derivative=1)/zeta(s)))
pp = phip(en)
chk = [abs(pp[j] - phip_exact(en[j])) for j in range(0, len(en), max(1, len(en)//40))]
out['phip_zero_sum_vs_exact_max_abs'] = float(max(chk))
c = 1.0/pp
def s_opt(e):   # optical-model strength: <S> = Theta_a(E + i eta) ~ r e^{+i pi a/2}, r = (E/2pi)^(-a);  pi s = Re (1-<S>)/(1+<S>)
    r = (e/(2*np.pi))**(-a); return (1 - r*r)/(1 + 2*r*math.cos(math.pi*a/2) + r*r)/np.pi
y = c/a                                               # reduced width in units of a (isolated Breit-Wigner limit: c = a = Gamma/2)
half = en > Tmax/4
out['reduced_width_stats_c_over_a'] = {'mean': float(np.mean(y[half])), 'var_over_mean2': float(np.var(y[half])/np.mean(y[half])**2),
                              'min': float(np.min(y[half])), 'max': float(np.max(y[half])), 'n': int(np.sum(half)),
                              'porter_thomas_var_over_mean2': 2.0}
for lo, hi in [(Tmax/8, Tmax/4), (Tmax/4, Tmax/2), (Tmax/2, Tmax)]:
    m = (en > lo) & (en <= hi); mid = np.linspace(lo, hi, 2001)
    out['strength_%g_%g' % (lo, hi)] = {'sum_c_over_window': float(np.sum(c[m])/(hi - lo)), 'optical_formula_mean': float(np.mean(s_opt(mid))),
                                        'isolated_limit_a*density': float(np.mean(a*np.log(mid/(2*np.pi))/(2*np.pi))), 'black_limit_1/pi': 1/math.pi, 'n': int(np.sum(m))}
# check <S>: Theta_a(E + i eta) against r e^{+i pi a/2}
xi = lambda s_: s_*(s_-1)/2*pi**(-s_/2)*gamma(s_/2)*zeta(s_)
rows = []
for E_, eta in [(100.0, 3.0), (1000.0, 3.0), (1000.0, 10.0)]:
    # Theta_a(z) = Xi(z - ia)/Xi(z + ia), Xi(z) = xi(1/2 + i z), z = E + i eta
    z = mpc(E_, eta); th = xi(mpf(1)/2 + 1j*(z - 1j*a))/xi(mpf(1)/2 + 1j*(z + 1j*a))
    r = (E_/(2*math.pi))**(-a)
    rows.append({'E': E_, 'eta': eta, 'abs_Theta': float(abs(th)), 'r=(E/2pi)^-a': r, 'arg_Theta': float(mp.arg(th)), '+pi a/2': math.pi*a/2})
out['optical_average_S'] = rows
hist, edges = np.histogram(y[half]/np.mean(y[half]), bins=np.linspace(0, 4, 81), density=True)
out['width_hist'] = {'edges': edges.tolist(), 'density': hist.tolist()}
def rbar(x):
    d = np.diff(x); r = np.minimum(d[:-1], d[1:])/np.maximum(d[:-1], d[1:]); return float(np.mean(r))
out['r_mean_levels_en'] = rbar(en); out['r_mean_zeta_zeros_same_range'] = rbar(zs[zs <= Tmax])
out['r_mean_reference'] = {'Poisson': 0.3863, 'GOE': 0.5307, 'GUE': 0.5996, 'picket_fence': 1.0}
out['Gamma_over_D'] = [{'E': E_, 'Gamma_over_D=(a/pi)log(E/2pi)': a/math.pi*math.log(E_/(2*math.pi))} for E_ in [14.13, 100, 1e3, 1e6, 1e12, 1e22]]
# effective Hamiltonian, symmetric level set +-e_n ; (i) bare truncation, (ii) far levels coarse-grained into pseudo-levels
def heff_eigs(e_pos, c_pos):
    E_all = np.concatenate([-e_pos[::-1], e_pos]); v = np.sqrt(np.concatenate([c_pos[::-1], c_pos]))
    return np.linalg.eigvals(np.diag(E_all).astype(complex) - 1j*np.outer(v, v))
ub = np.linspace(math.log(Tmax), math.log(1e10), 601); eb = np.exp(0.5*(ub[1:] + ub[:-1])); cb = s_opt(eb)*np.diff(np.exp(ub))
for tag, ee, cc in [('bare', en, c), ('with_bath', np.concatenate([en, eb]), np.concatenate([c, cb]))]:
    ev = heff_eigs(ee, cc)
    rows = []
    for g in zs[:25]:
        j = np.argmin(np.abs(ev - (g - 1j*a)))
        rows.append({'gamma': float(g), 'eig_re': float(ev[j].real), 'eig_im': float(ev[j].imag), 'abs_err': float(abs(ev[j] - (g - 1j*a)))})
    out['Heff_%s_first25' % tag] = rows
    sel = ev[(ev.real > 0) & (ev.real < Tmax/2)]
    zz = zs[zs < Tmax/2 + 5]
    dist = np.array([np.min(np.abs(e - (zz - 1j*a))) for e in sel])
    out['Heff_%s_bulk' % tag] = {'matrix_dim': int(2*len(ee)), 'n_eigs_0_to_Tmax/2': int(len(sel)), 'n_zeros_0_to_Tmax/2': int(np.sum(zs < Tmax/2)), 'max_dist': float(dist.max()),
                        'median_dist': float(np.median(dist)), 'im_min': float(sel.imag.min()), 'im_max': float(sel.imag.max())}
    if tag == 'with_bath': out['fig_eigs'] = {'re': sel.real[:400].tolist(), 'im': sel.imag[:400].tolist()}
# resonance-state norms K_a(w_n,w_n) = |xi(1/2+2a+i gamma_n)|^2/(4 pi a) and neighbour overlaps
out['resonance_norms'] = [{'gamma': float(g), 'K(w,w)': float(abs(xi(mpc(0.5 + 2*a, g)))**2/(4*pi*a))} for g in zs[:5]]
out['neighbour_overlap_first5'] = [float(2*a/math.hypot(2*a, zs[i+1] - zs[i])) for i in range(5)]
Eg = np.linspace(0.5, 80, 1600)
out['fig_time_delay'] = {'E': Eg.tolist(), 'tau': (2*phip(Eg)).tolist(),
    'smooth': [float(2*re(1/mpc(0.5+a, e) + 1/mpc(-0.5+a, e)) + re(psi(0, mpc(0.5+a, e)/2)) - log(pi)) for e in Eg]}
out['levels_first40'] = en[:40].tolist(); out['widths_first40'] = c[:40].tolist()
np.save(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'toy_levels_a%g.npy' % a), np.vstack([en, c]))
json.dump(out, open(os.path.join(HERE, '..', '..', 'data', 's06_horizon', 'hm_toy_a%g_T%g.json' % (a, Tmax)), 'w'), indent=1)
for k in out:
    if not k.startswith('fig') and k not in ('width_hist',): print(k, json.dumps(out[k])[:700])
