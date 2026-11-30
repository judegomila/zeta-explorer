"""Jitter energy of a rail: statistics of f(u) = N_rail(u) - u - c in the unfolded variable u = theta_a(t)/pi.
Usage: jitter.py label fileA fileB a tlo thi out.json     (files: text 't u' per line, or npz with zA,zB,xA,xB -> pass same npz twice)
Reports, for each rail: window mean of f, variance (exact piecewise integration), number variance Sigma^2(L), its L-average,
Delta_3(L), autocorrelation C(l), A-B cross-correlation, block-scatter errors, and the prediction 1/12 + v_a."""
import sys, json, math, numpy as np, mpmath
label, fA, fB, a, tlo, thi, out = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
def load(p, r):
    if p.endswith('.npz'):
        d = np.load(p); return d['z' + r], d['x' + r]
    M = np.array([[float(x) for x in l.split()] for l in open(p)]); return M[:, 0], M[:, 1]
mpmath.mp.dps = 30
def v_of(a, lag_phase=None):
    return float(sum(mpmath.primezeta(r*(1 + 2*a))/r**2 for r in range(1, 80))/(2*mpmath.pi**2))
def v_lag(a, w, nmax=200000):
    """(1/2pi^2) sum Lambda(n)^2 cos(w log n)/(n^(1+2a) log^2 n) by direct summation over prime powers"""
    sieve = np.ones(nmax + 1, bool); sieve[:2] = False
    for i in range(2, int(nmax**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    ps = np.nonzero(sieve)[0].astype(float); tot = 0.0
    for r in range(1, 40):
        tot += np.sum(np.cos(w*r*np.log(ps))/np.exp(np.minimum(700, r*(1 + 2*a)*np.log(ps))))/r**2
    return tot/(2*math.pi**2)
res = dict(label=label, a=a, tlo=tlo, thi=thi, v_a=v_of(a), pred=1/12 + v_of(a), rails={})
rng = np.random.default_rng(1)
fgrid = {}
for r, p in (('A', fA), ('B', fB)):
    t, u = load(p, r); m = (t >= tlo) & (t <= thi); t, u = t[m], u[m]
    n = len(u); ua, ub = u[0], u[-1]
    # exact piecewise integration on [u_0, u_{n-1}]: between u_k and u_{k+1}, N = k+1 (relative count), f = k+1 - x - c0, c0 chosen as u_0
    k = np.arange(1, n); lo_ = k - (u[:-1] - ua); hi_ = k - (u[1:] - ua)       # f + const at the two ends of each segment (f decreasing)
    Ltot = ub - ua
    m1 = np.sum((lo_**2 - hi_**2)/2)/Ltot; m2 = np.sum((lo_**3 - hi_**3)/3)/Ltot
    var = m2 - m1*m1
    # block scatter (8 blocks) of the variance
    nb = 8; edges = np.linspace(0, n - 1, nb + 1).astype(int); bv = []
    for i in range(nb):
        s = slice(edges[i], edges[i+1]); l_ = lo_[s]; h_ = hi_[s]; Lb = u[edges[i+1]] - u[edges[i]]
        b1 = np.sum((l_**2 - h_**2)/2)/Lb; b2 = np.sum((l_**3 - h_**3)/3)/Lb; bv.append(b2 - b1*b1)
    # grid sampling
    h = 0.0103739; g = np.arange(ua + 1e-9, ub - 110, h); Ng = np.searchsorted(u, g, side='right').astype(float)
    f = Ng - (g - ua); f -= f.mean(); fgrid[r] = (g, f, ua)
    lags = [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2]
    ac = {}
    for l in lags:
        sh = int(round(l/h)); l_eff = sh*h
        ac[str(l)] = (l_eff, float(np.mean(f[:len(f)-sh]*f[sh:])) if sh else float(np.mean(f*f)))
    # number variance on the grid
    sig = {}; Ls = [0.5, 1, 2, 5, 10, 20, 30, 50, 100]
    g2 = np.arange(ua + 1e-9, ub - 101, 0.137); N0 = np.searchsorted(u, g2, side='right')
    for L in Ls:
        d = np.searchsorted(u, g2 + L, side='right') - N0 - L; sig[str(L)] = float(np.mean(d*d) - np.mean(d)**2)
    Lf = np.arange(0.0371, 100, 0.0371*math.sqrt(2)); acc = []
    for L in Lf:
        d = np.searchsorted(u, g2 + L, side='right') - N0 - L; acc.append(np.mean(d*d) - np.mean(d)**2)
    sig_avg = float(np.mean(acc))
    # Delta_3(L): least-squares line fit of the staircase on windows, sampled on the grid
    d3 = {}
    for L in (10, 30, 100, 300, 1000):
        w = int(round(L/h))
        if 3*w > len(f): continue
        vals = []
        x = (np.arange(w) - (w - 1)/2)*h; sxx = np.sum(x*x)
        for s0 in range(0, len(f) - w, max(1, w//4)):
            y = Ng[s0:s0+w] - (g[s0:s0+w] - ua)
            yb = y.mean(); sl = np.sum(x*y)/sxx
            vals.append(np.mean((y - yb - sl*x)**2))
        d3[str(L)] = (float(np.mean(vals)), float(np.std(vals)/math.sqrt(max(1, len(vals)/4))))
    tm = 0.5*(t[0] + t[-1]); dens = (ub - ua)/(t[-1] - t[0])      # zeros per unit t
    # prediction: f = S + saw(u + S - alpha);  C(l) = v(l) + E[B_2({l + d})]/2, d Gaussian with variance 2(v - v(l))  (d = S(u+l) - S(u))
    def b2mean(l, var):
        if var <= 0: x = l % 1; return x*x - x + 1/6
        z = np.linspace(-8, 8, 4001); wz = np.exp(-z*z/2); wz /= wz.sum(); x = (l + math.sqrt(var)*z) % 1
        return float(np.sum(wz*(x*x - x + 1/6)))
    v0 = v_lag(a, 0.0)
    ac_pred = {}
    for l in lags:
        le = int(round(l/h))*h                     # the lag actually used on the grid
        vl = v_lag(a, le/dens) if l else v0
        ac_pred[str(l)] = float(vl + b2mean(le, 2*(v0 - vl))/2)
    res['rails'][r] = dict(n=n, t_first=float(t[0]), t_last=float(t[-1]), u_len=float(Ltot), var_exact=float(var),
        var_block_mean=float(np.mean(bv)), var_block_sem=float(np.std(bv)/math.sqrt(nb - 1)), residual=float(var - res['pred']),
        var_grid=float(np.mean(f*f)), autocorr=ac, autocorr_pred=ac_pred, sigma2=sig, sigma2_Lavg_0_100=sig_avg, half_sigma2_avg=sig_avg/2,
        delta3=d3, density=float(dens))
# cross-correlation of the two rails on a common grid
gA, fA_, uaA = fgrid['A']; tB, uB = load(fB, 'B'); mB = (tB >= tlo) & (tB <= thi); uB = uB[mB]
g = gA[(gA > uB[0]) & (gA < uB[-1])]; fa = fA_[(gA > uB[0]) & (gA < uB[-1])]
fb = np.searchsorted(uB, g, side='right') - g; fb = fb - fb.mean(); fa = fa - fa.mean()
res['cross_AB_lag0'] = float(np.mean(fa*fb)); res['cross_AB_pred'] = -1/24 + res['v_a']
sh = int(round(0.5/0.0103739)); res['cross_AB_lag_half'] = float(np.mean(fa[:-sh]*fb[sh:])); res['cross_AB_lag_half_pred'] = None
json.dump(res, open(out, 'w'), indent=1)
print(label, 'pred', res['pred'])
for r in 'AB':
    q = res['rails'][r]; print(r, q['n'], 'var', q['var_exact'], '+-', q['var_block_sem'], 'resid', q['residual'], 'sig_avg/2', q['half_sigma2_avg'], 'd3', q['delta3'])
    print('   ac', {k: round(v[1], 6) for k, v in q['autocorr'].items()}); print('   pr', {k: round(v, 6) for k, v in q['autocorr_pred'].items()})
print('cross', res['cross_AB_lag0'], res['cross_AB_pred'], res['cross_AB_lag_half'], res['cross_AB_lag_half_pred'])
