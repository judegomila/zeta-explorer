"""Two-rail side at matched overlap.  tau_a(t) = 2 Re xi'/xi(1/2+a+it) = sum over zeros of 2a/((t-g)^2+a^2), evaluated from the
tabulated zeros below height 10^6 (file of the paper, all on the critical line: verified range) within |g-t| < R, plus the
smooth complement  taubar(t) - 4 rhobar(t) arctan(R/a),  taubar = 2 Re[1/s + 1/(s-1) - (1/2) log pi + (1/2) psi(s/2)].
Outputs zeta_side.json and zeta_side.npz in data/sec_o_syk_open/ (time-delay autocorrelations, reduced widths).
Usage: zeta_side.py zeros_1e6.npy [arb_grid.npz for the cross-check]"""
import sys, json, math, os
import numpy as np, mpmath as mp
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', '..', 'data', 'sec_o_syk_open')
Z = np.load(sys.argv[1]); Z = np.sort(Z)
def taubar(t, a):
    return np.array([float(2*mp.re(1/mp.mpc(0.5 + a, x) + 1/mp.mpc(-0.5 + a, x) - 0.5*mp.log(mp.pi) + 0.5*mp.digamma(mp.mpc(0.5 + a, x)/2))) for x in t])
def tau_grid(t, a, R=300.0, chunk=4000):
    """t ascending grid"""
    tb_nodes = np.linspace(t[0], t[-1], 65); tb = np.interp(t, tb_nodes, taubar(tb_nodes, a))
    rb = np.log(t/(2*math.pi))/(2*math.pi)
    res = np.empty(len(t))
    for c in range(0, len(t), chunk):
        tc = t[c:c + chunk]
        i0, i1 = np.searchsorted(Z, tc[0] - R - 1), np.searchsorted(Z, tc[-1] + R + 1)
        g = Z[i0:i1]; dlt = tc[:, None] - g[None, :]
        L = 2*a/(dlt*dlt + a*a); L[np.abs(dlt) >= R] = 0.0
        res[c:c + chunk] = L.sum(axis=1)
    # zeros with |g-t|<R, smooth complement; the cut at +-R is sharp, its error is O(a S(t)/R^2)
    return res + tb - 4*rb*np.arctan(R/a), res
def acf(x, nlag):
    x = x - x.mean(); n = len(x); f = np.fft.rfft(x, 2*n); c = np.fft.irfft(f*np.conj(f))[:nlag]
    return c/(n - np.arange(nlag))
def count_maxima(t): return int(((t[1:-1] > t[:-2]) & (t[1:-1] >= t[2:])).sum())
def V_of(a, N=2_000_000):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N**0.5) + 1):
        if s[i]: s[i*i::i] = False
    p = np.nonzero(s)[0].astype(float); lp = np.log(p)
    return 0.5*(np.sum(lp**2/(p**(1 + 2*a) - 1)) + (math.log(N)/(2*a) + 1/(2*a)**2)*N**(-2*a))
res = {'cross_check': [], 'rows': []}
# cross-check against the paper's Arb grids
for f in sys.argv[2:]:
    d = np.load(f); a = float(d['a']); t = d['t'][::50][:800]; ref = d['tau'][::50][:800]
    mine, _ = tau_grid(t, a)
    res['cross_check'].append(dict(file=os.path.basename(f), a=a, t0=float(t[0]), t1=float(t[-1]), n=len(t), max_abs_diff=float(np.abs(mine - ref).max()), mean_tau=float(ref.mean())))
    print('cross-check', res['cross_check'][-1], flush=True)
KS = [0.1, 0.2, 0.34, 0.6, 1.0, 2.0, 4.0]
save = {}
for (t0, W) in [(5.0e5, 3000.0), (3.0e4, 3000.0)]:
    Lm = math.log((t0 + W/2)/(2*math.pi)); Dm = 2*math.pi/Lm
    nz = int(np.searchsorted(Z, t0 + W) - np.searchsorted(Z, t0))
    for kap in KS:
        a = math.pi*kap/Lm
        h = min(a/8, Dm/32); t = np.arange(t0, t0 + W, h)
        tau, _ = tau_grid(t, a)
        Lt = np.log(t/(2*math.pi)); tu = tau/Lt
        # blocks for the error bars (10 blocks)
        B = 10; nb = len(t)//B
        rv = [tu[i*nb:(i + 1)*nb].var()/tu[i*nb:(i + 1)*nb].mean()**2 for i in range(B)]
        zb = [int(np.searchsorted(Z, t[(i + 1)*nb - 1]) - np.searchsorted(Z, t[i*nb])) for i in range(B)]
        mx = [count_maxima(tau[i*nb:(i + 1)*nb])/zb[i] for i in range(B)]
        nlag = int(8*Dm/h); c = acf(tu, nlag); lag = np.arange(nlag)*h/Dm
        cn = c/c[0]; ihw = int(np.argmax(cn < 0.5)); hw = lag[ihw - 1] + (cn[ihw - 1] - 0.5)/(cn[ihw - 1] - cn[ihw])*(lag[ihw] - lag[ihw - 1])
        # rail zeros (closed levels of the one-channel form) and reduced widths: phi' = tau/2, phi(t0) from mpmath
        mp.mp.dps = 30
        s0 = mp.mpc(0.5 + a, t0); lx = mp.log(s0*(s0 - 1)/2) - s0/2*mp.log(mp.pi) + mp.loggamma(s0/2) + mp.log(mp.zeta(s0))
        phi0 = float(mp.im(lx))
        phi = phi0 + np.concatenate([[0], np.cumsum(0.25*(tau[1:] + tau[:-1])*h)])
        u = (phi - math.pi/2)/math.pi; k = np.floor(u); cr = np.nonzero(np.diff(k) != 0)[0]
        fr = (k[cr + 1] - u[cr])/(u[cr + 1] - u[cr]); tn = t[cr] + fr*h; tau_n = tau[cr] + fr*(tau[cr + 1] - tau[cr])
        w = 2/tau_n; x = w*np.log(tn/(2*math.pi))/2                        # normalised to the local mean 2/L
        sp = np.diff(tn)*np.log(tn[:-1]/(2*math.pi))/(2*math.pi)
        xb = np.array_split(x, B); wrv = [b.var()/b.mean()**2 for b in xb]
        V = V_of(a)
        row = dict(t0=t0, W=W, kappa=kap, a=a, L=Lm, zeros=nz, step=h, mean_tau_over_L=float(tu.mean()), relvar_tau=float(np.mean(rv)), relvar_tau_se=float(np.std(rv)/math.sqrt(B)),
                   relvar_whole=float(tu.var()/tu.mean()**2), fourV_over_L2=4*V/Lm**2, gue_picket=(1 - math.exp(-2*math.pi*kap))/(2*math.pi**2*kap**2),
                   maxima_per_zero=float(np.mean(mx)), maxima_se=float(np.std(mx)/math.sqrt(B)), min_tau_over_mean=float(tu.min()/tu.mean()), min_tau=float(tau.min()),
                   acf_hwhm_over_D=float(hw), acf_hwhm_over_Gamma=float(hw/kap), acf_min=float(cn.min()), acf_min_lag_over_D=float(lag[int(np.argmin(cn))]),
                   rail_zeros=len(tn), redwidth_mean=float(x.mean()), redwidth_relvar=float(np.mean(wrv)), redwidth_relvar_se=float(np.std(wrv)/math.sqrt(B)),
                   redwidth_min=float(x.min()), redwidth_max=float(x.max()), rail_spacing_var=float(sp.var()/sp.mean()**2), rail_spacing_mean=float(sp.mean()),
                   width_relvar=0.0, phi0=phi0)
        res['rows'].append(row); print(json.dumps(row), flush=True)
        key = 't%g_k%g' % (t0, kap); save[key + '_acf'] = cn[::max(1, nlag//400)]; save[key + '_lag'] = lag[::max(1, nlag//400)]
        save[key + '_x'] = x.astype(np.float32); save[key + '_htau'] = np.histogram(np.log10(tu), np.linspace(-3, 3, 241))[0]
# number variance of the zeros in the window, unfolded with the smooth counting function
def Nsm(t): return t/(2*math.pi)*np.log(t/(2*math.pi*math.e)) + 7/8
for (lo, hi) in [(4.0e5, 6.0e5), (9.0e5, 1.0e6)]:
    g = Z[(Z > lo) & (Z < hi)]; x = Nsm(g); rng = np.random.default_rng(1); nv = {}
    for Lw in [1, 2, 5, 10, 20, 50, 100, 200]:
        st = rng.uniform(x[0], x[-1] - Lw, 20000); cnt = np.searchsorted(x, st + Lw) - np.searchsorted(x, st)
        nv[str(Lw)] = float(cnt.var())
    res.setdefault('number_variance', []).append(dict(lo=lo, hi=hi, n=len(g), sigma2=nv))
    print('number variance', lo, hi, nv)
json.dump(res, open(os.path.join(out, 'zeta_side.json'), 'w'), indent=1); np.savez_compressed(os.path.join(out, 'zeta_side.npz'), **save)
