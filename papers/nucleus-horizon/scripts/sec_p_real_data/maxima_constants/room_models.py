"""Predictions for room transfer functions sampled on a grid (made before the data were analysed).
Part 1: Ericson limit (kappa -> infinity): complex causal Gaussian process, Gamma = 1, counted on grids of step d:
        maxima of |z|^2 and of the finite-difference group delay arg(z[k+1] conj z[k])/d.
Part 2: finite overlap kappa for a cuboid room model (uncorrelated levels, amplitudes = product of three cosines with random
        phases for the receiver, constant for a corner source) and for a chaotic model (GOE-like levels are replaced here by
        the values already simulated in rmt_COE.json); equal widths. Grid step d = Gamma/8 as in the DTU cuboid file.
usage: room_models.py OUT.json
"""
import sys, json, numpy as np
rng = np.random.default_rng(3); out = {}
def nmax(y): return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum())
def gd(z, d): return np.angle(z[1:]*np.conj(z[:-1]))/d
n = 2**22; pts = 64; d0 = 1/pts; span = n*d0; dt = 2*np.pi/span; t = np.arange(n)*dt
acc = {}
for rep in range(6):
    c = np.sqrt(np.exp(-t)*dt)*(rng.standard_normal(n) + 1j*rng.standard_normal(n))/np.sqrt(2); z = np.fft.fft(c)
    for dec in (1, 2, 4, 8, 10, 12, 14, 16, 20, 24, 32):
        zz = z[::dec]; d = d0*dec; L = len(zz)*d
        a = acc.setdefault('%.5f' % d, {'I': [], 'gd': []}); a['I'].append(nmax(np.abs(zz)**2)/L); a['gd'].append(nmax(gd(zz, d))/L)
out['ericson_grid'] = {k: {'I': float(np.mean(v['I'])), 'I_sem': float(np.std(v['I'], ddof=1)/np.sqrt(6)), 'gd': float(np.mean(v['gd'])), 'gd_sem': float(np.std(v['gd'], ddof=1)/np.sqrt(6))} for k, v in acc.items()}
for k, v in out['ericson_grid'].items(): print('step/Gamma', k, 'I %.4f+-%.4f  gd %.4f+-%.4f  ratio %.4f' % (v['I'], v['I_sem'], v['gd'], v['gd_sem'], v['gd']/v['I']))
# Part 2
N = 6000; res = {}
for kap in (3, 4, 6, 8, 11, 16, 24):
    eta = kap/2
    for step_frac, lab in ((8, 'grid Gamma/8'), (32, 'grid Gamma/32')):
        step = kap/step_frac; r = {'I': [], 'gd': [], 'eq': [], 'eqvar': [], 'Isum': []}
        for rep in range(12):
            x = np.sort(rng.uniform(0, N, N)); xs = np.arange(0.1*N, 0.9*N, step)
            A = np.prod(np.cos(rng.uniform(0, 2*np.pi, (N, 3, 24))), 1)*2**1.5       # 24 receivers
            f = np.zeros((len(xs), 24), complex); v = np.zeros(len(xs))
            for i in range(0, len(xs), 1000):
                sel = slice(*np.searchsorted(x, [xs[i]-150*kap-50, xs[min(i+999, len(xs)-1)]+150*kap+50]))
                B = 1/(xs[i:i+1000, None] - x[None, sel] + 1j*eta); f[i:i+1000] = B @ A[sel]; v[i:i+1000] = -B.imag.sum(1)
            L = len(xs)*step
            r['I'].append(np.mean([nmax(np.abs(f[:, j])**2) for j in range(24)])/L*kap)
            r['gd'].append(np.mean([nmax(gd(f[:, j], step)) for j in range(24)])/L*kap)
            r['Isum'].append(nmax((np.abs(f)**2).sum(1))/L*kap)
            r['eq'].append(nmax(v)/L*kap); r['eqvar'].append(v.var()/v.mean()**2*np.pi*kap)
        res['kappa=%g|%s' % (kap, lab)] = {k: [float(np.mean(a)), float(np.std(a, ddof=1)/np.sqrt(len(a)))] for k, a in r.items()}
        print(kap, lab, {k: np.round(a, 4).tolist() for k, a in res['kappa=%g|%s' % (kap, lab)].items()}, flush=True)
out['cuboid_model'] = res
json.dump(out, open(sys.argv[1], 'w'), indent=1)
