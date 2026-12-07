"""Post hoc (after the D1 result): exact modes of a rigid-walled cuboid 3.31 x 4.41 x 2.97 m, equal-width Lorentzians,
corner source (weights 1 for all modes; variant: weights 8/4/2 for oblique/tangential/axial normalisation), grid 0.1 Hz.
Same statistics as test 3. Also with dimensions jittered by 1 % (sensitivity). usage: cuboid_posthoc.py OUT.json"""
import sys, json, numpy as np
rng = np.random.default_rng(2); c = 343.0; out = {}
def nmax(y): return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum())
def modes(Lx, Ly, Lz, fmax):
    n = np.arange(0, int(2*fmax*max(Lx, Ly, Lz)/c)+2); X, Y, Z = np.meshgrid(n, n, n, indexing='ij')
    f = (c/2)*np.sqrt((X/Lx)**2 + (Y/Ly)**2 + (Z/Lz)**2); nz = (X > 0).astype(int) + (Y > 0) + (Z > 0)
    m = (f > 0) & (f < fmax); return f[m], nz[m]
def run(dims, Gam, lab):
    f, nz = modes(*dims, 1100.0); res = {}
    for f1, f2 in ((500, 600), (600, 800), (800, 1000)):
        x = np.arange(f1, f2, 0.1); sel = (f > f1-60) & (f < f2+60)
        for wl, w in (('equal', np.ones(sel.sum())), ('2^-nzero', 2.0**(nz[sel]-3))):
            v = (w[None, :]*(Gam/2)/((x[:, None]-f[None, sel])**2 + Gam*Gam/4)).sum(1)
            k = max(3, int(round(20*Gam/0.1))); r = np.convolve(v, np.ones(k)/k, 'same'); y = (v/r)[k//2:len(v)-k//2]; yc = y-y.mean()
            V = 43.35; kap = Gam/(c**3/(4*np.pi*V*(0.5*(f1+f2))**2)); nl = int(4*Gam/0.1)+1
            a = np.array([np.mean(yc[:len(yc)-j]*yc[j:]) for j in range(nl)]); a /= a[0]; lag = np.arange(nl)*0.1/Gam
            res['%d-%d|%s' % (f1, f2, wl)] = {'S4': nmax(y)/(len(y)*0.1)*Gam, 'V4': float(y.var()*np.pi*kap), 'A4_1': float(np.interp(1, lag, a)), 'A4_sqrt3': float(np.interp(3**.5, lag, a)),
                                             'n_modes_in_band': int(((f > f1) & (f < f2)).sum()), 'weyl_kappa': float(kap), 'true_kappa': float(Gam*((f > f1) & (f < f2)).sum()/(f2-f1))}
    out[lab] = res
    for k2, v in res.items(): print(lab, k2, {a: round(b, 3) for a, b in v.items()})
run((3.31, 4.41, 2.97), 0.724, 'nominal')
S = []
for i in range(20):
    d = np.array([3.31, 4.41, 2.97])*(1 + 0.01*rng.standard_normal(3)); f, nz = modes(*d, 1100.0)
    x = np.arange(800, 1000, 0.1); sel = (f > 740) & (f < 1060); Gam = 0.724
    v = ((Gam/2)/((x[:, None]-f[None, sel])**2 + Gam*Gam/4)).sum(1); S.append(nmax(v)/200*Gam)
out['jitter_1pct_800_1000_S4'] = [float(np.mean(S)), float(np.std(S))]; print('jittered dims, 800-1000 Hz, S4 mean, sd:', out['jitter_1pct_800_1000_S4'])
json.dump(out, open(sys.argv[1], 'w'), indent=1)
