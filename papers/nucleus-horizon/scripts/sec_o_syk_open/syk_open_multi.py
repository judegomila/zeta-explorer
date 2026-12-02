"""M equivalent orthonormal channels: H_eff = diag(E) - (i gamma/2) Q Q^dagger, Q = orthonormalised first M stored channel vectors
(in the eigenbasis of H).  Per-channel coupling g_c = tanh(pi kappa/(2M)), so that the Moldauer-Simonius overlap
<Gamma>/D = -(M/2 pi) ln(1 - T_c) equals kappa for every M.  M = 0 denotes the picket: every pole at E_n - i kappa/(2 rho_0).
Usage: syk_open_multi.py store.npz out_prefix [--maxreal n] [--Ms 1,2,5,20,100] [--kappas ...] [--cpu]"""
import sys, time, math
import numpy as np
import openlib as ol
src, outp = sys.argv[1], sys.argv[2]
def opt(name, default, typ=str): return typ(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
d = np.load(src); A = d['A']; Eall = d['E']; N = int(d['N'])
label = str(d['label']) if 'label' in d else {0: 'GOE', 2: 'GUE', 6: 'GUE', 4: 'GSE'}[N % 8]
nreal = min(opt('--maxreal', 10**9, int), len(A)); n = Eall.shape[1]
Ms = [int(x) for x in opt('--Ms', '1,2,5,20,100').split(',')] + [0]
KS = [float(x) for x in opt('--kappas', '0.1,0.2,0.34,0.6,1.0,2.0,4.0').split(',')]
cpu = ('--cpu' in sys.argv) or n <= 512
if cpu: xp = np
else:
    import cupy as xp
asnp = (lambda a: a) if cpu else (lambda a: xp.asnumpy(a))
i0, i1 = int(0.4*n), int(0.6*n); nw = i1 - i0; PPL = 32; NLAG = 16*PPL
ybins = np.linspace(-4, 3, 281); tbins = np.linspace(-3, 3, 241)
per = np.zeros((nreal, len(Ms), len(KS), 12)); hy = np.zeros((len(Ms), len(KS), 280)); ht = np.zeros((len(Ms), len(KS), 240))
ac = np.zeros((len(Ms), len(KS), NLAG)); ac2 = np.zeros_like(ac); defect = 0.0
print('file', src, 'N', N, 'class', label, 'levels', n, 'realisations', nreal, 'M', Ms, 'kappa', KS, 'backend', 'numpy' if cpu else 'cupy', flush=True)
t0 = time.time()
for r in range(nreal):
    E = Eall[r]; dens = ol.local_density(E); rho0 = float(ol.rho_of(E[n//2], dens)); Dloc = 1/rho0
    Eg_u = np.arange(E[i0] + 0.3183*Dloc/PPL, E[i1 - 1], Dloc/PPL); rho_u = ol.rho_of(Eg_u, dens); nlev = (Eg_u[-1] - Eg_u[0])*rho_u.mean()
    for im, M in enumerate(Ms):
        if M > 0:
            Q, _ = np.linalg.qr(A[r][:, :M].astype(np.complex128)); Qx = xp.asarray(Q); P = Qx @ Qx.conj().T
        for ik, kap in enumerate(KS):
            if M > 0:
                gc = ol.g_of_kappa(kap, M); gam = 2*gc*n/(math.pi*rho0)
                z = asnp(xp.linalg.eigvals(xp.diag(xp.asarray(E).astype(xp.complex128)) - 0.5j*gam*P))
                defect = max(defect, abs(z.sum() - (E.sum() - 0.5j*gam*M))/(gam*M))
            else:
                gc = 0.0; z = E - 0.5j*kap/rho0
            eps = z.real; Gm = -2*z.imag
            inw = (eps >= E[i0]) & (eps <= E[i1 - 1])
            y = Gm[inw]*ol.rho_of(eps[inw], dens)                  # Gamma/D
            hy[im, ik] += np.histogram(np.log10(np.maximum(y, 1e-300)), ybins)[0]
            ex = (eps[inw][:, None] + 0.5*Gm[inw][:, None]*np.array([-1.0, -0.25, 0.0, 0.25, 1.0])[None, :]).ravel()
            ex = ex[(ex > E[i0]) & (ex < E[i1 - 1])]
            Eg = np.concatenate([Eg_u, ex]); o = np.argsort(Eg, kind='stable')
            tau = asnp(ol.tau_poles(xp.asarray(Eg), xp.asarray(z), xp))
            tu = tau[:len(Eg_u)]/(2*math.pi*rho_u)
            ht[im, ik] += np.histogram(np.log10(np.maximum(tu, 1e-300)), tbins)[0]
            c = ol.acf(tu, NLAG); ac[im, ik] += c; ac2[im, ik] += c*c
            per[r, im, ik] = [y.mean(), np.median(y), y.var(), y.min(), y.max(), tu.mean(), tu.var(), tu.min(), ol.count_maxima(tau[o])/nlev,
                              ol.count_maxima(tau[:len(Eg_u)])/nlev, gc, len(y)]
    if r < 3 or (r + 1) % max(1, nreal//10) == 0: print(f'real {r+1}/{nreal} elapsed {time.time()-t0:.0f}s', flush=True)
np.savez_compressed(outp + '.npz', per=per, hy=hy, ht=ht, acf=ac/nreal, acf2=ac2/nreal, Ms=np.array(Ms), KS=np.array(KS), ybins=ybins, tbins=tbins,
                    N=N, n=n, nreal=nreal, label=label, PPL=PPL, defect=defect)
m = per.mean(axis=0); se = per.std(axis=0)/math.sqrt(nreal)
print('max trace defect', defect)
print('   M  kappa   <Gamma>/D        relvar(Gamma)       relvar(tau)          min tau/mean   maxima/level')
for im, M in enumerate(Ms):
    for ik, kap in enumerate(KS):
        rv = per[:, im, ik, 2]/per[:, im, ik, 0]**2
        print(' %3d  %5.2f  %7.4f+-%.4f  %9.5f+-%.5f  %9.5f+-%.5f  %8.4f  %7.4f+-%.4f' % (M, kap, m[im, ik, 0], se[im, ik, 0], rv.mean(), rv.std()/math.sqrt(nreal),
              m[im, ik, 6], se[im, ik, 6], per[:, im, ik, 7].min(), m[im, ik, 8], se[im, ik, 8]))
print('done', time.time() - t0, 's')
