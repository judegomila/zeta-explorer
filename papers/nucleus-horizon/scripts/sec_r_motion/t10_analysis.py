"""Post-processing for Part 1: (a) collision table (deduplicated) and completeness against the real-zero scans;
(b) exact identities of the finite system (gradient flow, dH/dt = -4E, E non-increasing, sum x^2, polynomial heat flow);
(c) decay of the fluctuation modes against the linearised law; (d) pair laws at a collision; (e) mpmath check of one collision."""
import os, json, numpy as np, mpmath as mp, hf
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
out = {}
# (a)
low = [x for x in json.load(open(os.path.join(D, 'collisions_low.json'))) if x['t_c'] is not None]
low.sort(key=lambda x: (-x['t_c'], abs(x['t_c']/x['two_body'] - 1)))
ded = []
for x in low:
    if any(abs(x['x_c'] - y['x_c']) < 1e-5 and abs(x['t_c'] - y['t_c']) < 1e-7 for y in ded): continue
    ded.append(x)
out['collisions_dedup_n'] = len(ded)
fb = json.load(open(os.path.join(D, 'flow_bwd.json'))); zb = np.load(os.path.join(D, 'flow_bwd.npz')); z0 = np.load(os.path.join(D, 'zeros_t0.npy'))
comp = []
for key, v in fb.items():
    t = v['t']; zt = zb[key]
    # zeros of index <= 640 at t = 0; survivors: indices not in a collided pair with t_c > t
    gone = set()
    for x in ded:
        if x['t_c'] > t: gone.update([x['k']-1, x['k']])
    surv = [i for i in range(640) if i not in gone]
    n = len(surv)
    ok = len(zt) >= n
    disp = (zt[:n] - z0[surv]) if ok else None
    comp.append(dict(t=t, pairs_collided_exact=len([x for x in ded if x['t_c'] > t and x['k'] <= 640]), n_surv_expected=n,
                     max_abs_disp=(float(np.abs(disp - np.pi*abs(t)/4).max()) if ok else None), mean_disp=(float(disp.mean()) if ok else None), pred_drift=float(np.pi*abs(t)/4)))
    print(comp[-1])
out['completeness'] = comp
out['table_low'] = [dict(k=x['k'], gamma_k=x['gamma_k'], gamma_k1=x['gamma_k1'], dgamma=x['dgamma'], s_norm=x['s_norm'], two_body=x['two_body'],
                         t_c=x['t_c'], x_c=x['x_c'], lam_CSV=x['lam_CSV'], d2g=x['d2g']) for x in ded[:14]]
# bracket check on all Lehmer pairs of the low table
br = [(x['lam_CSV'] < x['t_c'] < x['two_body']) for x in ded if x['lam_CSV'] is not None and abs(x['t_c']/x['two_body']-1) < 0.5]
out['bracket_holds'] = [int(sum(br)), len(br)]
# (b) finite system
rng = np.random.default_rng(1); N = 24
x0 = np.sort(rng.normal(0, 3, N)); 
def rhs(t, x):
    d = x[:, None] - x[None, :]; np.fill_diagonal(d, np.inf); return 2*(1/d).sum(1)
def Hfun(x):
    d = np.abs(x[:, None] - x[None, :]); np.fill_diagonal(d, 1.0); return -np.log(d).sum()
def Efun(x):
    d = x[:, None] - x[None, :]; np.fill_diagonal(d, np.inf); return (1/d**2).sum()
sol = solve_ivp(rhs, [0, 2.0], x0, rtol=1e-12, atol=1e-13, dense_output=True, method='DOP853')
tt = np.linspace(0, 2, 201); xs = sol.sol(tt).T
Hs = np.array([Hfun(x) for x in xs]); Es = np.array([Efun(x) for x in xs])
dH = np.gradient(Hs, tt)
v2 = np.array([(rhs(0, x)**2).sum() for x in xs])     # |x'|^2 = -dH/dt along the gradient flow
fin = dict(N=N, max_rel_speed2_minus_4E=float(np.abs(v2/(4*Es) - 1).max()), max_rel_dH_plus_4E_finite_difference=float(np.abs((dH[2:-2] + 4*Es[2:-2])/(4*Es[2:-2])).max()), E_monotone=bool(np.all(np.diff(Es) < 0)),
           E0=float(Es[0]), E_end=float(Es[-1]), sum_x_drift=float(np.abs(xs.sum(1) - xs[0].sum()).max()),
           sumsq_err=float(np.abs((xs**2).sum(1) - (xs[0]**2).sum() - 2*N*(N-1)*tt).max()))
# polynomial heat flow P_t = exp(-t d^2) P_0 : roots at t = 0.7
c = np.poly(x0); t1 = 0.7
P = np.poly1d(c); Q = np.poly1d([0.0]); term = P; j = 0
while term.order > 0 or abs(term.coeffs).max() > 0:
    Q = Q + term; j += 1; term = term.deriv(2)*(-t1)/j
    if term.order == 0 and abs(term.coeffs).max() == 0: break
    if j > 40: break
r = np.sort(Q.roots.real); fin['poly_heat_root_err'] = float(np.abs(r - np.sort(sol.sol(t1))).max()); fin['poly_heat_max_imag'] = float(np.abs(Q.roots.imag).max())
out['finite_system'] = fin; print(fin)
# backward: time to first collision of the finite system and local laws
# (c) mode decay
f = np.load(os.path.join(D, 'flow_fwd.npz'))
def Nsm(x, t): return x/(4*np.pi)*np.log(x/(4*np.pi)) - x/(4*np.pi) + 7/8 + t/16*np.log(x/(4*np.pi))
z = f['t0']; sel = np.nonzero((z > 1000) & (z < 1990))[0]; n = len(sel)
rho2 = float((np.log(z[sel]/(4*np.pi))/(4*np.pi)).mean()**2)
def spec(t):
    zt = f['t%g' % t][sel]; u = Nsm(zt, t) - sel; k = np.arange(n)
    u = u - np.polyval(np.polyfit(k, u, 1), k); w = np.hanning(n)
    return np.abs(np.fft.rfft(u*w))**2
P0 = spec(0.0); th = 2*np.pi*np.arange(len(P0))/n
bins = np.linspace(0.2, np.pi, 8); md = []
for t in [0.05, 0.1, 0.2, 0.5, 1.0]:
    Pt = spec(t)
    for a, b in zip(bins[:-1], bins[1:]):
        m = (th >= a) & (th < b); thm = th[m]
        meas = float(Pt[m].sum()/P0[m].sum()); pred = float((P0[m]*np.exp(-2*t*rho2*(2*np.pi*thm - thm**2))).sum()/P0[m].sum())
        md.append(dict(t=t, theta_lo=float(a), theta_hi=float(b), measured=meas, linear_prediction=pred))
out['mode_decay'] = md; out['mode_decay_rho2'] = rho2; out['mode_decay_n'] = int(n)
for m in md: print(m)
# (d) pair laws at the collision of zeros 9 and 10
tr = np.load(os.path.join(D, 'tracks.npz'), allow_pickle=True); ts = tr['ts']; ev = json.load(open(os.path.join(D, 'tracks_events.json')))
e0 = ev[0]; tc = e0['t_c']; xc = e0['x_c']
laws = []
for i, t in enumerate(ts):
    if tc < t <= tc + 0.3 and (round((t - tc)/0.01) % 5 == 0 or t - tc < 0.03):
        r = tr['real'][i]; j = np.argmin(np.abs(r - xc)); 
        pair = np.sort(r[np.argsort(np.abs(r - xc))[:2]]); g = pair[1] - pair[0]
        laws.append(dict(t=float(t), side='real', gap=float(g), g2_over_dt=float(g*g/(t - tc))))
    if tc - 0.3 <= t < tc and (round((tc - t)/0.01) % 5 == 0 or tc - t < 0.03):
        c = tr['cplx'][i]
        if len(c):
            b = c[np.argmin(np.abs(c.real - xc))].imag
            laws.append(dict(t=float(t), side='complex', b=float(b), b2_over_dt=float(b*b/(tc - t))))
out['pair_laws'] = dict(t_c=tc, x_c=xc, rows=laws)
for l in laws: print(l)
# (e) mpmath confirmation of the first collision among the lowest zeros and of the first collision below x = 2000
mp.mp.dps = 60
def Phi_mp(u):
    s = mp.mpf(0)
    for n in range(1, 60):
        term = (2*mp.pi**2*n**4*mp.exp(9*u) - 3*mp.pi*n**2*mp.exp(5*u))*mp.exp(-mp.pi*n*n*mp.exp(4*u))
        s += term
        if abs(term) < mp.mpf(10)**(-mp.mp.dps-10) and n > 3: break
    return s
def Hk(t, x, k):
    f = (lambda u: mp.exp(t*u*u)*Phi_mp(u)*mp.cos(x*u)) if k == 0 else (lambda u: -u*mp.exp(t*u*u)*Phi_mp(u)*mp.sin(x*u)) if k == 1 else (lambda u: -u*u*mp.exp(t*u*u)*Phi_mp(u)*mp.cos(x*u))
    return mp.quad(f, mp.linspace(0, 2.2, 56))
x, t, err = hf.double_zero(xc, tc, xmax=220)
h0, h1, h2 = Hk(mp.mpf(t), mp.mpf(x), 0), Hk(mp.mpf(t), mp.mpf(x), 1), Hk(mp.mpf(t), mp.mpf(x), 2)
out['mp_check_first_low_collision'] = dict(x_c=x, t_c=t, H_over_H2=float(h0/h2), H1_over_H2=float(h1/h2))
print(out['mp_check_first_low_collision'])
json.dump(out, open(os.path.join(D, 'analysis.json'), 'w'), indent=1)
