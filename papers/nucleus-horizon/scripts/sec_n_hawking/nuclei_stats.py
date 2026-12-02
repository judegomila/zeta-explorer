"""Spacing and width statistics of s-wave neutron resonances (even-even targets: one sequence J = 1/2+) from ENDF/B-VIII.0 MF2.
Reads ../data/endf_mf2/*.csv, writes ../data/nuclei_stats.json. Uses speclib.py of the paper (read only)."""
import sys, os, glob, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 's05_nucleus', 'spectra'))
import speclib as S
from scipy import stats, special
rng = np.random.default_rng(7)
def goe_levels(n, m=400):                      # central n unfolded levels of an m x m GOE matrix
    a = rng.standard_normal((m, m)); e = np.linalg.eigvalsh((a + a.T)/math.sqrt(2*m))
    x = m*(0.5 + e*np.sqrt(np.clip(4 - e*e, 0, None))/(4*math.pi) + np.arcsin(np.clip(e/2, -1, 1))/math.pi)
    c = m//2; return x[c - n//2:c - n//2 + n]
def rmean(x):
    s = np.diff(x); r = np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:]); return float(r.mean())
def mc_r(n, miss=0.0, trials=400):
    """<r> of n observed levels from GOE with a fraction miss of levels removed at random (uniformly)."""
    out = []
    for _ in range(trials):
        N0 = int(round(n/(1 - miss))); x = goe_levels(N0, max(400, N0 + 200))
        if miss > 0: x = np.sort(rng.choice(x, n, replace=False))
        out.append(rmean(x))
    return float(np.mean(out)), float(np.std(out))
def analyse(E, gn):
    n = len(E); c = np.polyfit(E, np.arange(n) + 0.5, 1); x = np.polyval(c, E)
    s = np.diff(x); s = s/s.mean(); y = gn/np.sqrt(E); y = y/y.mean()
    d = dict(N=n, E_lo=float(E[0]), E_hi=float(E[-1]), D_fit_eV=float(1/c[0]), r=rmean(E), svar=float(s.var()),
             frac_s_lt_0p25=float((s < 0.25).mean()), KS_GOE=float(stats.kstest(s, S.wig_goe_cdf).statistic),
             KS_GOE_p=float(stats.kstest(s, S.wig_goe_cdf).pvalue), KS_GUE_p=float(stats.kstest(s, S.wig_gue_cdf).pvalue),
             KS_Poisson_p=float(stats.kstest(s, lambda t: 1 - np.exp(-np.asarray(t))).pvalue),
             width_relvar=float(y.var()), width_frac_lt_0p1=float((y < 0.1).mean()),
             D_first_half_eV=float((E[n//2] - E[0])/(n//2)), D_second_half_eV=float((E[-1] - E[n//2])/(n - 1 - n//2)))
    if n >= 40:
        d['sigma2_5'] = float(S.sigma2(x, [5.0])[0]); d['delta3_10'] = float(S.delta3(x, [10.0])[0])
    if n >= 80: d['sigma2_10'] = float(S.sigma2(x, [10.0])[0]); d['delta3_20'] = float(S.delta3(x, [20.0])[0])
    g = mc_r(n); d['r_GOE_mc'] = g; d['z_GOE'] = (d['r'] - g[0])/g[1]
    d['z_GUE'] = (d['r'] - 0.5996)/g[1]; d['z_Poisson'] = (d['r'] - 0.3863)/g[1]
    return d
res = {}; pool = {}; META = json.load(open(HERE + '/../../data/sec_n_hawking/endf_mf2/meta.json'))
for f in sorted(glob.glob(HERE + '/../../data/sec_n_hawking/endf_mf2/*.csv')):
    name = os.path.basename(f)[:-4]; a = np.loadtxt(f, delimiter=',', skiprows=2, ndmin=2)
    EH = META[name]['EH']; m = (a[:, 1] == 0) & (a[:, 0] > 0) & (a[:, 0] <= EH); E = a[m, 0]; gn = a[m, 3]; o = np.argsort(E); E, gn = E[o], gn[o]
    if len(E) < 15: res[name] = dict(N=len(E), note='too few levels'); continue
    res[name] = dict(full=analyse(E, gn), first_half=analyse(E[:len(E)//2], gn[:len(E)//2]) if len(E) >= 60 else None)
    s = np.diff(E[:max(len(E)//2, min(len(E), 60))]); pool[name] = np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:])
    d = res[name]['full']; print(name, 'N', d['N'], 'r %.3f' % d['r'], 'GOE mc %.3f+-%.3f' % tuple(d['r_GOE_mc']), 'svar %.3f' % d['svar'],
        'D halves %.2f %.2f' % (d['D_first_half_eV'], d['D_second_half_eV']), 'width relvar %.2f frac<0.1 %.2f' % (d['width_relvar'], d['width_frac_lt_0p1']))
    if res[name]['first_half']: d = res[name]['first_half']; print('   first half N', d['N'], 'r %.3f' % d['r'], 'GOE mc %.3f+-%.3f' % tuple(d['r_GOE_mc']), 'svar %.3f' % d['svar'], 'width relvar %.2f frac<0.1 %.2f' % (d['width_relvar'], d['width_frac_lt_0p1']))
def pooled(names):
    r = np.concatenate([pool[k] for k in names]); bs = [rng.choice(r, len(r)).mean() for _ in range(2000)]
    return dict(nuclides=names, n_ratios=len(r), r=float(r.mean()), r_err=float(np.std(bs)))
tu = [k for k in pool if any(t in k for t in ('Pu', 'Cm', 'Cf'))]
res['pooled_transuranium_lower_halves'] = pooled(tu); res['pooled_all_lower_halves'] = pooled(list(pool))
res['goe_missing_levels_r'] = {str(m): mc_r(200, m, 200) for m in (0.0, 0.05, 0.1, 0.2, 0.3)}
res['porter_thomas_reference'] = dict(relvar=2.0, frac_lt_0p1=float(special.erf(math.sqrt(0.05))))
print(res['pooled_transuranium_lower_halves']); print(res['pooled_all_lower_halves']); print(res['goe_missing_levels_r'])
json.dump(res, open(HERE + '/../../data/sec_n_hawking/nuclei_stats.json', 'w'), indent=1)
