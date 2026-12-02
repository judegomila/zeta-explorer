"""Statistics of SYK spectra (and Gaussian controls) written by syk_ed.py / rmt_control.py.
Usage: syk_stats.py label beta in.npy out.json [maxreal]     label e.g. syk32, beta in {1,2,4}; for beta=4 the Kramers pairs are merged.
Unfoldings: E  = ensemble (Chebyshev fit of degree 24 to the pooled staircase, central 90 %),
            S1 = E followed by a per-sample straight-line refit (removes sample-to-sample shift and scale),
            S8 = E followed by a per-sample polynomial refit of degree 8.
Statistics on the central band (quantiles 0.2..0.8 of the block)."""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's05_nucleus', 'spectra'))
import speclib as S
from scipy import stats, special, integrate
label, beta, fin, fout = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
E = np.load(fin); 
if len(sys.argv) > 5: E = E[:int(sys.argv[5])]
R, D = E.shape; out = dict(label=label, beta=beta, n_real=R, block_dim=D)
if beta == 4:
    gap = E[:, 1::2] - E[:, 0::2]; out['kramers_max_gap_over_mean_spacing'] = float(gap.max()/np.diff(E[:, ::2], axis=1).mean())
    E = 0.5*(E[:, 0::2] + E[:, 1::2]); D = D//2
out['n_levels'] = D
# ---- ratio statistic, no unfolding, central 80 %
lo, hi = int(0.1*D), int(0.9*D); s = np.diff(E[:, lo:hi], axis=1)
r = np.minimum(s[:, :-1], s[:, 1:])/np.maximum(s[:, :-1], s[:, 1:]); rr = r.mean(axis=1)
out['r'] = float(rr.mean()); out['r_err'] = float(rr.std(ddof=1)/math.sqrt(R)) if R > 1 else None
# ---- ensemble unfolding
pool = np.sort(E.ravel()); qa, qb = 0.05, 0.95; a, b = pool[int(qa*R*D)], pool[int(qb*R*D)]
step = max(1, (R*D)//400000); ii = np.arange(int(qa*R*D), int(qb*R*D), step)
def fit(deg):
    c = np.polynomial.chebyshev.Chebyshev.fit(pool[ii], (ii + 0.5)/R, deg, domain=[a, b]); return c
cheb = fit(24); res = cheb(pool[ii]) - (ii + 0.5)/R
out['unfold_pooled_staircase_rms_residual_levels'] = float(res.std())
out['unfold_deg24_minus_deg32_max_levels'] = float(np.abs(cheb(pool[ii]) - fit(32)(pool[ii])).max())
b0, b1 = int(0.2*D), int(0.8*D); M = b1 - b0; idx = np.arange(b0, b1) + 0.5
XE = cheb(E[:, b0:b1])                                # (R, M) unfolded positions, mean spacing 1
def refit(X, deg):
    Y = np.empty_like(X); u = (idx - idx.mean())/(M/2); sc = []
    for k in range(R):
        v = (X[k] - X[k].mean())/(M/2)
        c = np.polynomial.chebyshev.chebfit(v, u, deg); Y[k] = np.polynomial.chebyshev.chebval(v, c)*(M/2) + idx.mean()
        sc.append(np.polyfit(idx, X[k], 1)[0])
    return Y, np.array(sc)
XS1, slope = refit(XE, 1); XS8, _ = refit(XE, 8)
out['sample_scale_var'] = float(slope.var()); out['sample_scale_mean'] = float(slope.mean())
out['sample_shift_sd_levels'] = float(XE.mean(axis=1).std())
# ---- spacing distribution (ensemble unfolding)
sp = np.diff(XE, axis=1).ravel(); sp = sp/sp.mean(); out['svar'] = float(sp.var())
def gse_pdf(s): return 2**18/(3**6*math.pi**3)*s**4*np.exp(-64*s*s/(9*math.pi))
sg = np.linspace(0, 6, 6001); gse_cdf_tab = integrate.cumulative_trapezoid(gse_pdf(sg), sg, initial=0)
cdfs = {1: S.wig_goe_cdf, 2: S.wig_gue_cdf, 4: lambda t: np.interp(t, sg, gse_cdf_tab)}
sub = sp[::max(1, len(sp)//200000)]
out['KS_surmise'] = {str(k): float(stats.kstest(sub, c).statistic) for k, c in cdfs.items()}
h, edges = np.histogram(sp, bins=60, range=(0, 3), density=True); out['nnsd_hist'] = h.tolist(); out['nnsd_edges'] = edges.tolist()
# ---- number variance
rng = np.random.default_rng(5)
Ls = np.unique(np.round(np.concatenate([[0.5, 1, 2, 3, 5, 7, 10, 20, 30, 50, 100], np.geomspace(0.5, M/3, 36)]), 2)); Ls = Ls[Ls <= M/3]
def nvar(X):
    v = []; nwin = max(20, min(400, 200000//R))
    for L in Ls:
        a0 = rng.uniform(X[:, [0]] + 0.5, X[:, [-1]] - L - 0.5, size=(R, nwin)); acc = 0.0
        for k in range(R):
            acc += np.mean((np.searchsorted(X[k], a0[k] + L) - np.searchsorted(X[k], a0[k]) - L)**2)
        v.append(acc/R)
    return v
out['L'] = Ls.tolist(); out['sigma2_E'] = nvar(XE); out['sigma2_S1'] = nvar(XS1); out['sigma2_S8'] = nvar(XS8)
def s2_rmt(L):
    L = np.asarray(L, float)
    if beta == 1: return S.sigma2_goe(L)
    if beta == 2: return S.sigma2_gue(L)
    si, _ = special.sici(2*math.pi*L); return 0.5*S.sigma2_gue(2*L) + (si/(2*math.pi))**2
out['sigma2_rmt'] = s2_rmt(Ls).tolist()
# ---- connected form factor, Gaussian window of width M/6 centred in the band
taus = np.concatenate([np.geomspace(2.0/M, 0.05, 60), np.linspace(0.055, 2.5, 180)]); sw = M/6.0
def ff(X):
    A = np.zeros((R, len(taus)), complex); w = np.exp(-(X - idx.mean())**2/(2*sw*sw))
    for k in range(R):
        for c in range(0, len(taus), 32):
            A[k, c:c + 32] = np.exp(2j*math.pi*np.outer(taus[c:c + 32], X[k] - idx.mean())) @ w[k]
    nrm = (w*w).sum(axis=1).mean(); tot = (np.abs(A)**2).mean(axis=0)/nrm; disc = np.abs(A.mean(axis=0))**2/nrm
    return tot, tot - disc*(R/(R - 1) if R > 1 else 1) + tot/(R - 1)*0   # connected = total - |mean|^2 (bias of order 1/R left in)
out['tau'] = taus.tolist()
for nm, X in (('E', XE), ('S1', XS1), ('S8', XS8)):
    t, c = ff(X); out['K_total_' + nm] = t.tolist(); out['K_conn_' + nm] = c.tolist()
def k_rmt(t):
    t = np.abs(np.asarray(t, float))
    if beta == 1: return S.K_goe(t)
    if beta == 2: return S.K_gue(t)
    o = np.ones_like(t); m = t < 2; tm = np.clip(t[m], 1e-12, None)
    o[m] = tm/2 - tm/4*np.log(np.abs(1 - tm) + 1e-300); return o
out['K_rmt'] = k_rmt(taus).tolist()
# ---- raw spectral form factor g(t) = <|Tr exp(-iHt)|^2>/D^2 at beta = 0 (time in units of the inverse spectral half-width)
if label.startswith('syk'):
    Wd = 0.5*(pool[-1] - pool[0]); ts = np.geomspace(0.1, 40*D, 220); g = np.zeros(len(ts)); gm = np.zeros(len(ts), complex)
    for k in range(min(R, 200)):
        z = np.exp(-1j*np.outer(ts/Wd, E[k])).sum(axis=1)/D; g += np.abs(z)**2; gm += z
    n = min(R, 200); out['g_t'] = dict(t=ts.tolist(), g=(g/n).tolist(), g_disc=(np.abs(gm/n)**2).tolist(), half_width=float(Wd), plateau=1.0/D*(2 if beta == 4 else 1))
json.dump(out, open(fout, 'w'))
print(label, 'R', R, 'levels', D, 'r %.4f +- %.4f' % (out['r'], out['r_err'] or 0), 'svar %.4f' % out['svar'], 'KS', out['KS_surmise'],
      'scale var %.3e' % out['sample_scale_var'], 'unfold resid %.3f' % out['unfold_pooled_staircase_rms_residual_levels'], 'deg diff %.3f' % out['unfold_deg24_minus_deg32_max_levels'])
for L, x, y, z, t in zip(Ls, out['sigma2_E'], out['sigma2_S1'], out['sigma2_S8'], out['sigma2_rmt']): print('  L %8.1f  E %9.3f  S1 %8.3f  S8 %8.3f  RMT %6.3f' % (L, x, y, z, t))
