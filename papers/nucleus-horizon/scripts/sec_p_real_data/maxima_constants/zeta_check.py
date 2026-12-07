"""The same observables on zeros of the Riemann zeta function (all inside the numerically verified range).
Zeros are unfolded with the smooth counting function; weights/amplitudes where an observable needs them are synthetic
(drawn at random: unitary-class statistics), since zeta has no eigenvectors: those rows test only the level statistics.
usage: zeta_check.py OUT.json ZEROS_1E6.npy ODLYZKO_DIR
"""
import sys, json, numpy as np
outp, f1, od = sys.argv[1], sys.argv[2], sys.argv[3]
rng = np.random.default_rng(5)
def smoothN(t): return t/(2*np.pi)*np.log(t/(2*np.pi*np.e)) + 7/8
def odl(name, base):
    v = []
    for ln in open('%s/%s' % (od, name)):
        s = ln.strip()
        try: v.append(float(s))
        except ValueError: pass
    v = np.array(v); v = v[np.r_[True, np.diff(v) > 0]] if False else v
    return v, base
sets = {}
z = np.load(f1); z = z[(z > 6.0e5)]; sets['first 1.75e6 zeros, heights 6e5 to 1e6'] = (smoothN(z), float(np.log(8e5/(2*np.pi))), None)
for name, base, lab in (('zeros3', 267653395647.0, 'zeros 1e12+1..1e12+1e4'), ('zeros4', 144176897509546973000.0, 'zeros 1e21+1..1e21+1e4'), ('zeros5', 1370919909931995300000.0, 'zeros 1e22+1..1e22+1e4')):
    v, b = odl(name, base); v = v[-10000:] if len(v) > 10000 else v
    L = np.log(b/(2*np.pi)); sets[lab] = (v*L/(2*np.pi), float(L), None)
KAP = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]; MS = [1, 10, 100]; PTS = 24
def nmaxb(y, nb):       # counts in nb blocks, for a block standard error
    m = ((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])); k = len(m)//nb; return m[:k*nb].reshape(nb, k).sum(1)
names = ['v_eq', 'd_inf', 'P_1', 'P_10', 'P_100', 'd_1', 'd_2', 'd_10', 'd_100', 'sigma_1pair', 'sigma_10pairs', 'tau_group', 'v_sig0.10']
out = {'names': names, 'sets': {}}
for lab, (x, L, _) in sets.items():
    x = x - x[0]; n = len(x); res = {}
    sp = np.diff(x); print(lab, 'n', n, 'mean unfolded spacing %.5f' % sp.mean(), 'L=%.3f' % L, flush=True)
    if n > 200000: x = x[:200000]; n = len(x)
    for kap in KAP:
        eta = kap/2; step = kap/PTS; cnt = np.zeros(len(names)); tot = 0.0; blocks = []; mom = []
        R = 60*kap + 30
        xs_all = np.arange(x[0] + 6*kap, x[-1] - 6*kap, step); CH = 2400      # chunk = 100 Gamma
        Wall = None
        P = rng.exponential(1.0, (100, n)); Wf = np.stack([np.ones(n)] + [P[:k].mean(0) for k in MS] + [P[:2].mean(0)], 1); del P
        Af = (rng.standard_normal((n, 10)) + 1j*rng.standard_normal((n, 10)))/np.sqrt(2)
        Af = Af*(rng.standard_normal((n, 10)) + 1j*rng.standard_normal((n, 10)))/np.sqrt(2)   # product of two Gaussians, as psi_a psi_b*
        gf = rng.gamma(100.0, 0.01, n)
        prev = None
        for i in range(0, len(xs_all) - 2, CH):
            xs = xs_all[max(i-1, 0):i+CH+1]           # one point of overlap on each side for the neighbour comparison
            i0, i1 = np.searchsorted(x, [xs[0]-R, xs[-1]+R]); xl = x[i0:i1]; W = Wf[i0:i1]; A = Af[i0:i1]; g = gf[i0:i1]
            Z = xs[:, None] - xl[None, :] + 1j*eta; B = 1/Z; D = -B*B
            Pm = -(B.imag @ W); dm = -(D.real @ W); f = B @ A; fp = D @ A; I = np.abs(f)**2
            Bs = 1/(xs[:, None] - xl[None, :] + 1j*eta*g[None, :])
            Y = np.stack([Pm[:, 0], dm[:, 0], Pm[:, 1], Pm[:, 2], Pm[:, 3], dm[:, 1], dm[:, 4], dm[:, 2], dm[:, 3], I[:, 0], I.sum(1), (fp[:, 0]/f[:, 0]).imag, -Bs.imag.sum(1)], 1)
            m = ((Y[1:-1] > Y[:-2]) & (Y[1:-1] >= Y[2:]))
            cnt += m.sum(0); tot += len(m)*step; blocks.append(m[:, 0].sum()/(len(m)*step) if len(m) > CH//2 else np.nan)
            y = Y[:, 0]/np.pi; mom.append([y.mean(), y.var(), (y**2).mean()])
        blocks = [b for b in blocks if b == b]; mom = np.array(mom); mom = np.array([mom[:, 0].mean(), mom[:, 2].mean() - mom[:, 0].mean()**2])
        dens = cnt/tot*kap
        res[str(kap)] = {'max_x_kappa': dict(zip(names, dens.tolist())), 'n_max': dict(zip(names, cnt.tolist())),
                         'v_eq_block_sem': float(np.std(blocks, ddof=1)/np.sqrt(len(blocks))*kap) if len(blocks) > 1 else None,
                         'a': float(eta*2*np.pi/L), 'var_v': float(mom[1]), 'var_v_class': float(2*(1-np.exp(-2*np.pi*kap))/(2*np.pi*kap)**2)}
        print('  kappa %.1f a=%.3f ' % (kap, eta*2*np.pi/L) + ' '.join('%s=%.4f' % (nm, dv) for nm, dv in zip(names, dens)) + '  v_eq sem %s n %d' % (res[str(kap)]['v_eq_block_sem'], cnt[0]), flush=True)
    out['sets'][lab] = {'L': L, 'n_levels': n, 'res': res}
json.dump(out, open(outp, 'w'), indent=1)
