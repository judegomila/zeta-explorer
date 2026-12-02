"""One open channel: resonance widths, time delays, reduced widths from a stored file of syk_open_gen.py / rmt_open_gen.py.
Usage: syk_open_one.py store.npz out_prefix [--maxreal n] [--nch k] [--cpu] [--check n] [--fac 1.10] [--only WGT,FLAT]
Writes out_prefix.npz (histograms, per-realisation statistics) and prints a short table."""
import sys, time, math, json
import numpy as np
import openlib as ol
src, outp = sys.argv[1], sys.argv[2]
def opt(name, default, typ=int):
    return typ(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
d = np.load(src)
Eall = d['E']; N = int(d['N']) if 'N' in d else 0; t2 = int(d['t2']) if 't2' in d else 0
beta_label = str(d['label']) if 'label' in d else {0: 'GOE', 2: 'GUE', 6: 'GUE', 4: 'GSE'}[N % 8]
nreal = min(opt('--maxreal', 10**9), len(Eall)); nch = opt('--nch', 2); ncheck = opt('--check', 2); FAC = opt('--fac', 1.10, float)
doublet = (beta_label == 'GSE')
n = Eall.shape[1]//2 if doublet else Eall.shape[1]
cpu = ('--cpu' in sys.argv) or n <= 512
if cpu: xp = np
else:
    import cupy as xp
asnp = (lambda a: a) if cpu else (lambda a: xp.asnumpy(a))
GS = [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.85, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0]
keys = [k for k in ['WGT', 'WFT', 'WG', 'WF'] if k in d.files]
if beta_label == 'GSE': keys = ['WG', 'WF']
chans = [(k, j) for k in keys for j in range(nch if k in (keys[0], keys[1] if len(keys) > 1 else keys[0]) or len(keys) <= 2 else 1)] + [('FLAT', 0)]
if '--only' in sys.argv: chans = [c for c in chans if c[0] in sys.argv[sys.argv.index('--only') + 1].split(',')]
names = sorted(set(k for k, _ in chans), key=lambda s: ['WGT', 'WFT', 'WG', 'WF', 'FLAT'].index(s))
print('file', src, 'N', N, 'class', beta_label, 'levels', n, 'realisations', nreal, 'channels', chans, 'backend', 'numpy' if cpu else 'cupy', flush=True)
i0, i1 = int(0.4*n), int(0.6*n); nw = i1 - i0
PPL = 32                                             # uniform grid points per mean spacing
ybins = np.linspace(-9, 5, 281); tbins = np.linspace(-5, 5, 201); xbins = np.linspace(-9, 2.5, 231); NLAG = 8*PPL
R = {}
for nm in names:
    R[nm] = dict(hy=np.zeros((len(GS), 280)), ht=np.zeros((len(GS), 200)), hx=np.zeros(230),
                 per=[], acf=np.zeros((len(GS), NLAG)), acf2=np.zeros((len(GS), NLAG)), nac=0, xstat=[], defect=0.0, nfallback=0, eigcheck=[], rratio=np.zeros(24))
t0 = time.time()
for r in range(nreal):
    E0 = Eall[r]
    for (k, j) in chans:
        if k == 'FLAT': E, w = (ol.merge_doublets(E0, d['WG'][r])[0] if doublet else E0), np.full(n, 1.0/n)
        else:
            W = d[k][r]
            E, W = ol.merge_doublets(E0, W) if doublet else (E0, W)
            w = W[:, j]/W[:, j].sum()
        dens = ol.local_density(E); rho0 = float(ol.rho_of(E[n//2], dens)); Dloc = 1.0/rho0
        res = R[k]
        # reduced widths in the window, normalised to the global mean 1/n
        x = n*w[i0:i1]
        if k != 'FLAT':
            res['hx'] += np.histogram(np.log10(np.maximum(x, 1e-300)), xbins)[0]
            res['xstat'].append([x.mean(), x.var(), (x < 0.1*x.mean()).mean(), (x*x).mean(), (x**3).mean()])
        gammas = [2*g/(math.pi*rho0*(1.0/n)) for g in GS]
        Ex, wx = xp.asarray(E), xp.asarray(w)
        Z, dfc = ol.track_roots(Ex, wx, gammas, xp, fac=FAC)
        if max(dfc) > 1e-7:
            Z, dfc = ol.track_roots(Ex, wx, gammas, xp, fac=1.02)
        for ig in range(len(GS)):
            if dfc[ig] > 1e-7:
                Z[ig] = ol.roots_eig(Ex, wx, gammas[ig], xp); res['nfallback'] += 1; dfc[ig] = ol.sumrule_defect(Z[ig], Ex, wx, gammas[ig], xp)
        res['defect'] = max(res['defect'], max(dfc))
        if r < ncheck and j == 0 and n <= 4096:               # independent check against full complex diagonalisation
            for ig in (3, 8, 11):
                ze = np.sort_complex(asnp(ol.roots_eig(Ex, wx, gammas[ig], xp))); zt = np.sort_complex(asnp(Z[ig]))
                # match by nearest neighbour
                dm = max(np.abs(ze[:, None] - zt[None, :]).min(axis=1).max(), np.abs(ze[:, None] - zt[None, :]).min(axis=0).max()) if n <= 2048 else float(np.abs(np.sort(ze.real) - np.sort(zt.real)).max())
                res['eigcheck'].append(float(dm/Dloc))
        row = []
        Eg_u = np.arange(E[i0] + 0.3183*Dloc/PPL, E[i1 - 1], Dloc/PPL)
        rho_u = ol.rho_of(Eg_u, dens)
        for ig, g in enumerate(GS):
            z = asnp(Z[ig]); gam = gammas[ig]
            eps = z.real; Gm = -2*z.imag
            isr = int(np.argmax(Gm)); Gsr = Gm[isr]
            inw = (eps >= E[i0]) & (eps <= E[i1 - 1]); inw[isr] = inw[isr] and (g <= 1.0)
            y = math.pi*Gm[inw]*ol.rho_of(eps[inw], dens)
            res['hy'][ig] += np.histogram(np.log10(np.maximum(y, 1e-300)), ybins)[0]
            if ig == 0: res['rratio'] += np.histogram(ol.rho_of(eps[inw], dens)/rho0, np.linspace(0.88, 1.0, 25))[0]
            # time delay: uniform grid + points at the resonance centres for the count of maxima
            ex = (eps[inw][:, None] + 0.5*Gm[inw][:, None]*np.array([-1.0, -0.25, 0.0, 0.25, 1.0])[None, :]).ravel()
            ex = ex[(ex > E[i0]) & (ex < E[i1 - 1])]
            Eg = np.concatenate([Eg_u, ex]); o = np.argsort(Eg, kind='stable')
            tau = asnp(ol.tau_poles(xp.asarray(Eg), Z[ig], xp))            # pole form (identity: S = det S for one channel)
            if r < ncheck and j == 0:                                       # K form against pole form on the uniform grid
                tk, _ = ol.tau_one(xp.asarray(Eg_u), Ex, wx, gam, xp); tk = asnp(tk); ok = np.isfinite(tk)
                res.setdefault('kform', []).append(float(np.abs(tk[ok]/tau[:len(Eg_u)][ok] - 1).max()))
                # theorem check: the phase of S advances by exactly 2 pi between consecutive closed levels (pole form)
                zz = asnp(Z[ig]); ee = zz.real; hh = -zz.imag
                ph = np.zeros(nw)
                for a_ in range(0, n, 1024):
                    ph += 2*np.arctan((E[i0:i1][:, None] - ee[None, a_:a_ + 1024])/hh[None, a_:a_ + 1024]).sum(axis=1)
                res.setdefault('phase', []).append(float(np.abs(np.diff(ph)/(2*math.pi) - 1).max()))
            tu = tau[:len(Eg_u)]/(2*math.pi*rho_u)                 # delay in units of 2 pi rho on the uniform grid
            nmax = ol.count_maxima(tau[o]); nmax_u = ol.count_maxima(tau[:len(Eg_u)])
            res['ht'][ig] += np.histogram(np.log10(np.maximum(tu, 1e-300)), tbins)[0]
            nlev = (Eg_u[-1] - Eg_u[0])*rho_u.mean()
            c = ol.acf(tu, NLAG); res['acf'][ig] += c; res['acf2'][ig] += c*c
            ysorted = np.sort(y)
            row.append([y.mean(), np.median(y), y.var(), len(y), tu.mean(), (1/tu).mean(), tu.min(), tu.var(), nmax/nlev, nmax_u/nlev,
                        Gsr/gam, float(np.mean(np.log(tu))), float(np.median(tu)), float((y < 0.1*y.mean()).mean()), dfc[ig],
                        float(np.exp(np.mean(np.log(y))))])
        res['nac'] += 1
        res['per'].append(row)
        # global identity: integral of tau over the real line = 2 pi n  (first realisations, three couplings)
        if r < ncheck and j == 0:
            for ig in ((3, 8, 13) if n <= 4096 else ()):
                z = asnp(Z[ig]); gam = gammas[ig]; Gm = -2*z.imag; eps = z.real
                # exact pole form integrates to 2 pi per pole; numerical quadrature of the K form on a mapped grid
                sc = (E[-1] - E[0]); s = np.linspace(-math.pi/2 + 1e-9, math.pi/2 - 1e-9, 200001)
                tt = np.linspace(-1, 1, 161)[None, :]; span = np.arcsinh(8*Dloc/Gm + 40)[:, None]
                Eq = np.unique(np.concatenate([E[n//2] + sc*np.tan(s), np.linspace(E[0] - 2*sc, E[-1] + 2*sc, 40*n + 1), (eps[:, None] + 0.5*Gm[:, None]*np.sinh(tt*span)).ravel()]))
                tq, _ = ol.tau_one(xp.asarray(Eq), Ex, wx, gam, xp); tq = asnp(tq)
                okq = np.isfinite(tq); Eq, tq = Eq[okq], tq[okq]
                I = float(np.sum(0.5*(tq[1:] + tq[:-1])*np.diff(Eq))) + float(gam*1.0/abs(Eq[0] - E[n//2]) + gam*1.0/abs(Eq[-1] - E[n//2]))
                res.setdefault('integral', []).append([GS[ig], I/(2*math.pi*n), float(tq.min())])
    if r < 3 or (r + 1) % max(1, nreal//10) == 0: print(f'real {r+1}/{nreal} elapsed {time.time()-t0:.0f}s', flush=True)
save = dict(GS=np.array(GS), ybins=ybins, tbins=tbins, xbins=xbins, N=N, n=n, nreal=nreal, label=beta_label, names=np.array(names), PPL=PPL, nw=nw)
for nm in names:
    res = R[nm]
    save[nm + '_hy'] = res['hy']; save[nm + '_ht'] = res['ht']; save[nm + '_hx'] = res['hx']; save[nm + '_per'] = np.array(res['per'])
    save[nm + '_acf'] = res['acf']/max(res['nac'], 1); save[nm + '_acf2'] = res['acf2']/max(res['nac'], 1); save[nm + '_nac'] = res['nac']
    save[nm + '_xstat'] = np.array(res['xstat']); save[nm + '_defect'] = res['defect']; save[nm + '_nfallback'] = res['nfallback']
    save[nm + '_eigcheck'] = np.array(res['eigcheck']); save[nm + '_kform'] = np.array(res.get('kform', [])); save[nm + '_phase'] = np.array(res.get('phase', [])); save[nm + '_integral'] = np.array(res.get('integral', [])); save[nm + '_rratio'] = res['rratio']
np.savez_compressed(outp + '.npz', **save)
for nm in names:
    per = np.array(R[nm]['per']); m = per.mean(axis=0); se = per.std(axis=0)/math.sqrt(len(per))
    print('channel', nm, 'samples', len(per), 'max sum-rule defect', R[nm]['defect'], 'eig fallbacks', R[nm]['nfallback'],
          'max root distance to full diagonalisation / D', (max(R[nm]['eigcheck']) if len(R[nm]['eigcheck']) else None))
    if len(R[nm]['xstat']):
        xs = np.array(R[nm]['xstat']); print('  reduced widths: mean %.4f relvar %.4f +- %.4f frac<0.1 %.4f' % (xs[:, 0].mean(), (xs[:, 1]/xs[:, 0]**2).mean(), (xs[:, 1]/xs[:, 0]**2).std()/math.sqrt(len(xs)), xs[:, 2].mean()))
    if 'kform' in R[nm]: print('  max |tau_K/tau_poles - 1| on the grid:', max(R[nm]['kform']), ' max |phase advance per level/2pi - 1|:', max(R[nm]['phase']))
    if 'integral' in R[nm]: print('  integral tau/(2 pi n), min tau:', R[nm]['integral'])
    print('    g    kappa_MS   <y>/pi      median y/pi  relvar(y)  <tau>/2pi rho     <1/tau>     min tau   maxima/level')
    for ig, g in enumerate(GS):
        km = ol.kappa_of_g(g) if g != 1 else float('inf')
        print('  %5.2f  %7.4f  %8.4f+-%.4f  %8.5f  %9.3f  %7.4f+-%.4f  %8.4f  %9.2e  %6.4f+-%.4f' % (g, km, m[ig, 0]/math.pi, se[ig, 0]/math.pi, m[ig, 1]/math.pi,
              (per[:, ig, 2]/per[:, ig, 0]**2).mean(), m[ig, 4], se[ig, 4], m[ig, 5], per[:, ig, 6].min(), m[ig, 8], se[ig, 8]))
print('done', time.time() - t0, 's')
