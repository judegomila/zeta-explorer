"""Rail zeros (stored, unfolded x = theta_a(t)/pi): jitter energy, Steiner identity, rung-averaged vacuum energy,
cross-correlation of the two rails, autocorrelation, Delta_3.  Usage: rails_stats.py a {hi|lo}"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, math, numpy as np
from sympy import primerange
a = sys.argv[1]; win = sys.argv[2]
d = np.load(_P('../data/spectra/bridge_a%s_%s.npz' % (a, win))); af = float(a)
res = dict(a=af, window=win)
def prime_sums(af, rho_lags=None, tmid=None):
    # v_a = (1/(2 pi^2)) sum_{p,r} 1/(r^2 p^(r(1+2a)));  C_S(l) = (1/(2 pi^2)) sum cos(2 pi l r log p/log(t/2pi))/(r^2 p^(r(1+2a)))
    ps = np.array(list(primerange(2, 20000000)), dtype=float); lp = np.log(ps)
    v = 0.0; C = {l: 0.0 for l in (rho_lags or [])}
    LT = math.log(tmid/(2*math.pi)) if tmid else None
    for r in range(1, 60):
        w = np.exp(-r*(1 + 2*af)*lp)/r**2
        if w[0] < 1e-18: break
        v += w.sum()
        for l in C: C[l] += (w*np.cos(2*math.pi*l*r*lp/LT)).sum()
    tail = 0.0
    if af > 0:  # tail p > 2e7 of sum p^-(1+2a) ~ int dx/(x^(1+2a) log x)
        from scipy.special import exp1
        tail = exp1(2*af*math.log(2e7))
    return (v + tail)/(2*math.pi**2), {l: C[l]/(2*math.pi**2) for l in C}, tail/(2*math.pi**2)
lags = [0.25, 0.5, 1.0, 2.0, 5.0, 8.65, 17.3, 30.0]
for rail, off in (('A', 0.5), ('B', 0.0)):
    x = d['x' + rail].astype(np.float64); t = d['z' + rail]
    if win == 'lo': m = t >= 5000; x = x[m]; t = t[m]
    n0 = round(x[0] - off); n = n0 + np.arange(len(x))
    dl = x - (n + off)                      # displacement delta_n = -(1/pi) arg zeta(1/2+a+i t_n)
    r = dict(N=len(x), mean_delta=float(dl.mean()), sem_mean=float(dl.std()/math.sqrt(len(x))), var_delta=float((dl**2).mean()),
             max_abs_delta=float(np.abs(dl).max()))
    # counting fluctuation F(x) = N(x) - (x - c): on (x_n, x_{n+1}): F = (n + 1 - n0 ... ) use F_mid(x_n) = -delta_n
    # exact integral of F^2 over [x_0, x_{N-1}]: on (x_k, x_{k+1}), F(x) = (k + off + 1/2) - x  (so F_mid(x_k) = -delta_k)
    lo = (n[:-1] + off + 0.5) - x[:-1]; hi = (n[:-1] + off + 0.5) - x[1:]
    intF2 = ((lo**3 - hi**3)/3).sum(); intF = ((lo**2 - hi**2)/2).sum(); Lw = x[-1] - x[0]
    r['J_direct'] = float(intF2/Lw); r['mean_F'] = float(intF/Lw)
    steiner = (1/12 + dl[1:-1]**2).sum() + (lo[0]**3 - hi[-1]**3)/3
    # exact: int F^2 = sum over interior rungs (1/12 + delta^2) + boundary: F(x_0+)^3/3 - F(x_{N-1}-)^3/3 with half cells
    r['J_steiner_minus_direct'] = float((steiner - intF2)/Lw)
    r['J_minus_twelfth'] = float(intF2/Lw - 1/12)
    # rung-averaged regularised vacuum energy: E_m(eps) = sum_{n>m} (x_n - x_m) e^{-eps (x_n - x_m)} - 1/eps^2
    Es = {}
    Kmax = int(45/0.005); M = len(x) - Kmax - 1; ms = np.arange(0, M)      # same origins for every eps
    for eps in (0.04, 0.02, 0.01, 0.005):
        K = int(45/eps); acc = np.zeros(len(ms))
        for j in range(1, K + 1):
            g = x[ms + j] - x[ms]; acc += g*np.exp(-eps*g)
        Es[eps] = float((acc - 1/eps**2).mean())
    r['rung_avg_vacuum'] = {str(k): v for k, v in Es.items()}; r['rung_avg_n_origins'] = int(M)
    r['rung_avg_vacuum_extrap'] = float((4*Es[0.005] - Es[0.01])/3)     # error of the rung average is O(eps^2/omega^2)
    r['minus_J_same_origins'] = float(-(1/12 + (dl[:M]**2).mean()))
    r['minus_J_window'] = float(-(1/12 + (dl**2).mean()))
    res[rail] = r
    if rail == 'A': xA, nA, tA = x, n, t
    else: xB, nB = x, n
tmid = float(tA.mean()); res['t_mid'] = tmid; res['log_t_over_2pi'] = math.log(tmid/(2*math.pi))
v, C, tail = prime_sums(af, lags, tmid)
res['v_a_prime_sum'] = v; res['v_tail_part'] = tail; res['J_pred'] = 1/12 + v
# F on a grid for both rails
g = np.arange(max(xA[0], xB[0]) + 1, min(xA[-1], xB[-1]) - 1, 0.01)
FA = (np.searchsorted(xA, g, side='right') + nA[0] + 0.5 - 0.5) - g      # N_A(x) - x with N_A = number of rungs <= x, labelled: F_mid(x_n) = -delta_n
FA = (np.searchsorted(xA, g, side='right') + nA[0]) - g                   # on (x_k, x_k+1): k + 1/2 + 1/2 - x  with k = nA
FB = (np.searchsorted(xB, g, side='right') + nB[0] - 0.5) - g             # on (x_k, x_k+1): k + 0 + 1/2 - x
res['grid'] = dict(J_A=float((FA**2).mean()), J_B=float((FB**2).mean()), mean_FA=float(FA.mean()), mean_FB=float(FB.mean()),
                   cross_AB=float((FA*FB).mean()), cross_pred=v - 1/24, cross_exact_from_J=float(((FA**2).mean() + (FB**2).mean() - 0.25)/2),
                   mean_sq_diff=float(((FA - FB)**2).mean()))
# autocorrelation of F_A
ac = {}
D = lambda l: 2*(v - C[l])
for l in lags:
    k = int(round(l/0.01)); emp = float((FA[:-k]*FA[k:]).mean())
    pred = C[l] + sum(math.cos(2*math.pi*kk*l)*math.exp(-2*math.pi**2*kk*kk*D(l))/(2*math.pi**2*kk*kk) for kk in range(1, 400))
    lat = sum(math.cos(2*math.pi*kk*l)/(2*math.pi**2*kk*kk) for kk in range(1, 4000))
    ac[str(l)] = dict(measured=emp, predicted=pred, C_S=C[l], lattice_only=lat)
res['autocorr_A'] = ac
# Delta_3(L): mean over windows of min over line of mean (F - a - b x)^2
d3 = {}
for L in (30, 100, 300, 1000):
    k = int(L/0.01); nw = len(g)//k; vals = []
    xx = (np.arange(k) - (k - 1)/2)*0.01; sxx = (xx**2).sum()
    for w in range(nw):
        f = FA[w*k:(w+1)*k]; mu = f.mean(); b = (f*xx).sum()/sxx
        vals.append(((f - mu)**2).mean() - b*b*sxx/k)
    d3[str(L)] = (float(np.mean(vals)), nw)
res['Delta3_A'] = d3
json.dump(res, open(_P('out/rails_stats_a%s_%s.json' % (a, win)), 'w'), indent=1)
print(json.dumps(res, indent=1))
