"""Long-range statistics of zeta zeros: number variance to large L against GUE and Berry's prime sum; form factor at small tau.
Inputs (read only): zeros up to height 10^6 (npy) and Odlyzko's blocks near zero number 10^12, 10^21, 10^22. Output ../data/zeros_longrange.json"""
import sys, os, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P = HERE + '/../../'
sys.path.insert(0, P + 'scripts/s05_nucleus/spectra'); import speclib as S
Z = np.load(sys.argv[1])   # zeros below 10^6: python scripts/s14_path/s4_zeros_rs.py 1000000 zeros_1e6.npy
print('zeros file:', len(Z), Z[0], Z[-1]); out = {}
blocks = {}
x = S.unfold_zeros(Z); print('max |x_n - (n - 1/2)|', np.abs(x - (np.arange(len(x)) + 0.5)).max())
blocks['n=9e5..1e6 (t~5.7e5)'] = (x[900000:1000000], float(np.sqrt(Z[900000]*Z[999999])))
blocks['n=1.65e6..1.75e6 (t~9.7e5)'] = (x[-100000:], float(np.sqrt(Z[-100000]*Z[-1])))
for nm, f in (('n=1e12', 'zeros3'), ('n=1e21', 'zeros4'), ('n=1e22', 'zeros5')):
    base, off = S.load_odlyzko_block(P + 'data/s05_nucleus/odlyzko/' + f); xb, t0 = S.unfold_block(base, off); blocks[nm] = (xb, t0)
def berry(L, E):
    """prime-power diagonal sum over p^r < E/2pi for tau<1 (explicit to 2e6, prime number theorem integral beyond) + K=1 for tau>1."""
    L = np.atleast_1d(np.asarray(L, float)); lE = math.log(E/(2*math.pi)); X = min(math.exp(lE), 2e6)
    lg, wt = S.prime_power_terms(X); tau = lg/lE
    diag = np.array([np.sum(wt*np.sin(math.pi*l*tau)**2) for l in L])
    if math.log(X) < lE:
        u = np.linspace(math.log(X), lE, 400001); diag = diag + np.array([np.trapezoid(np.sin(math.pi*l*u/lE)**2/u, u) for l in L])
    si, _ = __import__('scipy.special', fromlist=['sici']).sici(2*math.pi*L)
    tail = np.sin(math.pi*L)**2 + math.pi*L*(math.pi/2 - si)      # int_1^inf sin^2(pi L t)/t^2 dt
    sat = (np.sum(wt) + (math.log(lE/math.log(X)) if math.log(X) < lE else 0) + 1)/math.pi**2
    return 2/math.pi**2*(diag + tail), sat
for nm, (xb, t0) in blocks.items():
    n = len(xb); Ls = np.unique(np.round(np.concatenate([[1, 2, 5, 10, 20, 30, 50, 100, 200, 500, 1000, 2000, 5000], np.geomspace(0.5, n/8, 60)]), 2)); Ls = Ls[Ls <= n/8]
    s2 = S.sigma2(xb, Ls, step=0.25); b, sat = berry(Ls, t0); gue = S.sigma2_gue(Ls); lE = math.log(t0/(2*math.pi))
    m = Ls >= 2*lE/math.log(2)
    taus = np.linspace(0.004, 2.5, 1249); K = S.form_factor(xb, taus, M=1000 if n <= 10000 else 2000)
    out[nm] = dict(t0=t0, logE=lE, L_sat=lE/math.log(2), n=n, L=Ls.tolist(), sigma2=s2.tolist(), berry=b.tolist(), gue=gue.tolist(),
                   sat_berry_mean=float(sat), sat_measured_mean=float(np.mean(s2[m])), sat_measured_min=float(np.min(s2[m])), sat_measured_max=float(np.max(s2[m])),
                   tau=taus.tolist(), K=K.tolist(), tau_p2=math.log(2)/lE, r=S.r_stat(xb)[:2])
    def at(L0): i = int(np.argmin(np.abs(Ls - L0))); return 'L=%g: %.3f (Berry %.3f, GUE %.3f)' % (Ls[i], s2[i], b[i], gue[i])
    print(nm, 't0 %.4g' % t0, 'L_sat %.1f' % (lE/math.log(2)), 'sat Berry %.3f measured mean %.3f [%.3f, %.3f]' % (sat, out[nm]['sat_measured_mean'], out[nm]['sat_measured_min'], out[nm]['sat_measured_max']),
          '|', at(10), at(100), at(1000), 'rms(meas-Berry) %.4f' % np.sqrt(np.mean((s2 - b)**2)))
json.dump(out, open(HERE + '/../../data/sec_n_hawking/zeros_longrange.json', 'w'))
