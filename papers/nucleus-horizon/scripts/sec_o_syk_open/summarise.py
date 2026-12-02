"""Tables and figures of the open-channel study from one_*.npz, multi_*.npz, nv_*.json, zeta_side.json in data/sec_o_syk_open/.
Writes summary.json and tables.md there.   Usage: summarise.py"""
import os, json, math, glob
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats, optimize
import openlib as ol
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, '..', '..', 'data', 'sec_o_syk_open'); F = os.path.join(D, 'fig')
BETA = {'GOE': 1, 'GUE': 2, 'GSE': 4}
CH = {'WGT': 'Gaussian, T-symmetrised', 'WFT': 'Fock, T-symmetrised', 'WG': 'Gaussian', 'WF': 'Fock', 'FLAT': 'flat (constructed)'}
def nu_of(label, ch, key=''):             # degrees of freedom expected for the reduced widths
    if label == 'GOE': return 1 if (ch in ('WGT', 'WFT') or key.startswith('goe')) else 2
    return {'GUE': 2, 'GSE': 4}[label]
def load_one():
    R = {}
    for f in sorted(glob.glob(os.path.join(D, 'one_*.npz'))):
        d = np.load(f, allow_pickle=True); R[os.path.basename(f)[4:-4]] = d
    return R
def se(x): return float(np.std(x)/math.sqrt(len(x)))
def ks_hist(h, cdf_edges):
    e = np.cumsum(h)/h.sum(); return float(np.abs(e - cdf_edges[1:]).max())
S = {'one': {}, 'multi': {}, 'nv': {}}; T = []
one = load_one()
rng = np.random.default_rng(11)
# ---------------- reduced widths ----------------
T.append('### Reduced widths (closed basis), central 20 % of the levels, normalised to the mean\n')
T.append('| system | class | channel vector | samples x levels | relative variance | chi-square value 2/nu | fraction below 0.1 of the mean | law value | KS distance to chi-square(nu) |')
T.append('|---|---|---|---|---|---|---|---|---|')
for key, d in one.items():
    label = str(d['label']); xb = d['xbins']
    for ch in [str(c) for c in d['names']]:
        if ch == 'FLAT': continue
        xs = d[ch + '_xstat']; rv = xs[:, 1]/xs[:, 0]**2; nu = nu_of(label, ch, key)
        # pooled moments: mean of second moment / mean^2 - 1 (unbiased against the per-window normalisation)
        rvp = float(xs[:, 3].mean()/xs[:, 0].mean()**2 - 1)
        bs = [(lambda i: xs[i, 3].mean()/xs[i, 0].mean()**2 - 1)(rng.integers(0, len(xs), len(xs))) for _ in range(400)]
        h = d[ch + '_hx']; cdf = stats.chi2.cdf(nu*10**xb/xs[:, 0].mean(), nu); ks = ks_hist(h, cdf)
        fb = float(xs[:, 2].mean()); law = float(stats.chi2.cdf(0.1*nu, nu))
        S['one'].setdefault(key, {}).setdefault(ch, {})['reduced'] = dict(relvar=rvp, relvar_se=float(np.std(bs)), nu=nu, frac_below=fb, frac_below_se=se(xs[:, 2]), law=law, ks=ks, samples=len(xs), nw=int(d['nw']), mean=float(xs[:, 0].mean()))
        T.append('| %s | %s | %s | %d x %d | %.4f +- %.4f | %.3f | %.4f +- %.4f | %.4f | %.4f |' % (key, label, CH[ch], len(xs), int(d['nw']), rvp, np.std(bs), 2/nu, fb, se(xs[:, 2]), law, ks))
# ---------------- widths and delays, one channel ----------------
def fs_mix_cdf(y, g, rr):
    edges = np.linspace(0.88, 1.0, 25); c = 0.5*(edges[1:] + edges[:-1]); p = rr/rr.sum()
    return sum(pi*ol.fs_cdf_beta2(y, g*ci) for pi, ci in zip(p, c) if pi > 0)
T.append('\n### One channel: resonance widths against the coupling g (kappa_MS = (1/pi) ln((1+g)/|1-g|))\n')
T.append('| system | channel | g | kappa_MS | <Gamma>/D | median Gamma/D | FS median (unitary) | relvar Gamma | KS to FS (unitary) | maxima of tau per level | <tau>/(2 pi rho) grid | <1/tau> (2 pi rho) | (1+2/beta) g_FS | min tau/(2 pi rho) | Gamma_SR/gamma |')
T.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for key, d in one.items():
    label = str(d['label']); GS = d['GS']; yb = d['ybins']; tb = d['tbins']
    for ch in [str(c) for c in d['names']]:
        per = d[ch + '_per']; nu = 0 if ch == 'FLAT' else nu_of(label, ch, key)
        o = S['one'].setdefault(key, {}).setdefault(ch, {}); o['g'] = []
        o['checks'] = dict(sumrule_defect=float(d[ch + '_defect']), eig_fallbacks=int(d[ch + '_nfallback']), eig_distance_over_D=(float(d[ch + '_eigcheck'].max()) if d[ch + '_eigcheck'].size else None),
                           kform=(float(d[ch + '_kform'].max()) if d[ch + '_kform'].size else None), phase=(float(d[ch + '_phase'].max()) if d[ch + '_phase'].size else None),
                           integral=(d[ch + '_integral'].tolist() if d[ch + '_integral'].size else None), min_tau=float(per[:, :, 6].min()))
        for ig, g in enumerate(GS):
            p = per[:, ig, :]; kms = ol.kappa_of_g(g) if g != 1 else float('inf'); gf = 0.5*(g + 1/g)
            row = dict(g=float(g), kappa_MS=kms, mean=float(p[:, 0].mean()/math.pi), mean_se=se(p[:, 0])/math.pi, median=float(np.median(p[:, 1])/math.pi), median_mean=float(p[:, 1].mean()/math.pi), median_se=se(p[:, 1])/math.pi,
                       relvar=float((p[:, 2]/p[:, 0]**2).mean()), relvar_se=se(p[:, 2]/p[:, 0]**2), maxima=float(p[:, 8].mean()), maxima_se=se(p[:, 8]), tau_mean=float(p[:, 4].mean()), tau_mean_se=se(p[:, 4]),
                       inv_tau=float(p[:, 5].mean()), inv_tau_se=se(p[:, 5]), min_tau=float(p[:, 6].min()), relvar_tau=float(p[:, 7].mean()), relvar_tau_se=se(p[:, 7]), gsr=float(p[:, 10].mean()), gsr_se=se(p[:, 10]),
                       gmean=float(p[:, 15].mean()/math.pi), n_res=float(p[:, 3].sum()))
            hy = d[ch + '_hy'][ig]; ey = np.cumsum(hy)/hy.sum()
            rr = d[ch + '_rratio']; ce = 0.5*(np.linspace(0.88, 1.0, 25)[1:] + np.linspace(0.88, 1.0, 25)[:-1]); pr = rr/rr.sum()
            row['kappa_mix'] = float(sum(p_*ol.kappa_of_g(g*c_) for p_, c_ in zip(pr, ce) if p_ > 0)) if g != 1 else float('inf')   # Moldauer-Simonius value averaged over the local coupling in the window
            row['rho_ratio_mean'] = float((pr*ce).sum())
            if nu == 2:
                cdf = fs_mix_cdf(10**yb, g, d[ch + '_rratio']); row['ks_fs'] = float(np.abs(ey - cdf[1:]).max())
                row['fs_median'] = float(optimize.brentq(lambda y: ol.fs_cdf_beta2(y, g) - 0.5, 1e-9, 1e3)/math.pi)
            if nu in (1, 2, 4) and not (label == 'GOE' and nu == 2):
                beta = nu; row['inv_tau_theory'] = (1 + 2/beta)*gf
                smp = ol.delay_sample(beta, g, 1000000, rng); ht = np.histogram(np.log10(smp), tb)[0]; h = d[ch + '_ht'][ig]
                row['ks_delay'] = float(np.abs(np.cumsum(h)/h.sum() - np.cumsum(ht)/ht.sum()).max())
            o['g'].append(row)
            if g in (0.1, 0.3, 0.5, 0.7, 0.85, 1.0, 1.5, 3.0, 10.0):
                T.append('| %s | %s | %.2f | %.3f | %.4f +- %.4f | %.4f +- %.4f | %s | %.2f | %s | %.3f +- %.3f | %.3f +- %.3f | %.3f +- %.3f | %s | %.2e | %.3f |' % (key, CH[ch], g, kms, row['mean'], row['mean_se'], row['median_mean'], row['median_se'],
                         ('%.4f' % row['fs_median']) if 'fs_median' in row else '-', row['relvar'], ('%.4f' % row['ks_fs']) if 'ks_fs' in row else '-', row['maxima'], row['maxima_se'], row['tau_mean'], row['tau_mean_se'],
                         row['inv_tau'], row['inv_tau_se'], ('%.3f' % row['inv_tau_theory']) if 'inv_tau_theory' in row else '-', row['min_tau'], row['gsr']))
# two-sample KS of SYK against the Gaussian control of the same class (widths and delays), same channel type
ctrl = {'GOE': 'goe2048', 'GUE': 'gue1024'}
T.append('\n### SYK against the Gaussian control of the class (two-sample KS distance of the pooled histograms)\n')
T.append('| system | channel | g | KS widths | KS delays | resonances SYK / control |'); T.append('|---|---|---|---|---|---|')
for key, d in one.items():
    label = str(d['label'])
    if key.startswith('g') or label not in ctrl or ctrl[label] not in one: continue
    c = one[ctrl[label]]; ch = 'WGT' if label == 'GOE' else 'WG'
    for ig, g in enumerate(d['GS']):
        a, b = d[ch + '_hy'][ig], c['WG_hy'][ig]; a2, b2 = d[ch + '_ht'][ig], c['WG_ht'][ig]
        k1 = float(np.abs(np.cumsum(a)/a.sum() - np.cumsum(b)/b.sum()).max()); k2 = float(np.abs(np.cumsum(a2)/a2.sum() - np.cumsum(b2)/b2.sum()).max())
        S['one'][key][ch]['g'][ig].update(ks_ctrl_width=k1, ks_ctrl_delay=k2, n_ctrl=float(b.sum()))
        if g in (0.1, 0.5, 1.0, 3.0): T.append('| %s | %s | %.2f | %.4f | %.4f | %d / %d |' % (key, CH[ch], g, k1, k2, a.sum(), b.sum()))
# ---------------- many channels ----------------
zs = json.load(open(os.path.join(D, 'zeta_side.json')))
T.append('\n### M equivalent channels at fixed overlap kappa (M = 0: picket, all widths equal, on the same levels)\n')
T.append('| system | M | kappa | <Gamma>/D | relvar Gamma | 2/(beta M) | relvar tau | maxima per level | min tau/mean | acf half width / Gamma | acf minimum |'); T.append('|---|---|---|---|---|---|---|---|---|---|---|')
def acf_stats(c, ppl, kap):
    cn = c/c[0]; lag = np.arange(len(c))/ppl
    i = int(np.argmax(cn < 0.5))
    hw = lag[i - 1] + (cn[i - 1] - 0.5)/(cn[i - 1] - cn[i])*(lag[i] - lag[i - 1]) if i > 0 else float('nan')
    return float(hw/kap), float(cn.min()), float(lag[int(np.argmin(cn))])
for f in sorted(glob.glob(os.path.join(D, 'multi_*.npz'))):
    d = np.load(f); key = os.path.basename(f)[6:-4]; label = str(d['label']); beta = BETA[label]; per = d['per']; S['multi'][key] = dict(label=label, n=int(d['n']), nreal=int(d['nreal']), rows=[], defect=float(d['defect']))
    for im, M in enumerate(d['Ms']):
        for ik, kap in enumerate(d['KS']):
            p = per[:, im, ik, :]; rv = p[:, 2]/p[:, 0]**2; hw, cmin, lmin = acf_stats(d['acf'][im, ik], int(d['PPL']), kap)
            row = dict(M=int(M), kappa=float(kap), mean=float(p[:, 0].mean()), mean_se=se(p[:, 0]), relvar=float(rv.mean()), relvar_se=se(rv), relvar_tau=float(p[:, 6].mean()), relvar_tau_se=se(p[:, 6]),
                       maxima=float(p[:, 8].mean()), maxima_se=se(p[:, 8]), min_tau=float(p[:, 7].min()), acf_hw_over_Gamma=hw, acf_min=cmin, acf_min_lag=lmin, gc=float(p[0, 10]))
            S['multi'][key]['rows'].append(row)
            T.append('| %s | %d | %.2f | %.4f +- %.4f | %.5f +- %.5f | %s | %.5f +- %.5f | %.4f +- %.4f | %.4f | %.3f | %.3f |' % (key, M, kap, row['mean'], row['mean_se'], row['relvar'], row['relvar_se'], ('%.5f' % (2/(beta*M))) if M else '0',
                     row['relvar_tau'], row['relvar_tau_se'], row['maxima'], row['maxima_se'], row['min_tau'], hw, cmin))
T.append('\n### Two-rail system at the same overlap (zeros below height 10^6; widths all equal to 2a)\n')
T.append('| window | kappa | a | relvar tau | 4V(a)/L^2 | unitary picket (1-e^{-2 pi kappa})/(2 pi^2 kappa^2) | maxima per zero | min tau/mean | acf half width / Gamma | acf minimum | reduced-width relvar | rail-spacing variance |'); T.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in zs['rows']:
    T.append('| [%g, %g] | %.2f | %.4f | %.5f +- %.5f | %.5f | %.5f | %.4f +- %.4f | %.4f | %.3f | %.3f | %.5f +- %.5f | %.4f |' % (r['t0'], r['t0'] + r['W'], r['kappa'], r['a'], r['relvar_tau'], r['relvar_tau_se'], r['fourV_over_L2'], r['gue_picket'],
             r['maxima_per_zero'], r['maxima_se'], r['min_tau_over_mean'], r['acf_hwhm_over_Gamma'], r['acf_min'], r['redwidth_relvar'], r['redwidth_relvar_se'], r['rail_spacing_var']))
# ---------------- number variance ----------------
T.append('\n### Number variance (per-realisation polynomial unfolding of degree 3 / degree 8 on the central 60 %)\n')
nvs = {os.path.basename(f)[3:-5]: json.load(open(f)) for f in sorted(glob.glob(os.path.join(D, 'nv_*.json')))}
S['nv'] = nvs
Lshow = [1, 10, 50, 100, 200, 500]
T.append('| system | class | <r> | ' + ' | '.join('L=%d' % L for L in Lshow) + ' |'); T.append('|---|---|---|' + '---|'*len(Lshow))
for k, v in nvs.items():
    cells = []
    for L in Lshow:
        if L in v['L']:
            i = v['L'].index(L); cells.append('%.3f / %.3f' % (v['sigma2_p3'][i], v['sigma2_p8'][i]))
        else: cells.append('-')
    T.append('| %s | %s | %.4f +- %.4f | ' % (k, v['label'], v['r_mean'], v['r_se']) + ' | '.join(cells) + ' |')
for z in zs['number_variance']:
    T.append('| zeros in [%g, %g] | - | - | ' % (z['lo'], z['hi']) + ' | '.join(('%.3f' % z['sigma2'][str(L)]) if str(L) in z['sigma2'] else '-' for L in Lshow) + ' |')
S['zeta'] = zs
json.dump(S, open(os.path.join(D, 'summary.json'), 'w'), indent=1); open(os.path.join(D, 'tables.md'), 'w').write('\n'.join(T) + '\n')
print('\n'.join(T))
