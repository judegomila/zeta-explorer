"""Pre-registered room tests (PREREG.md). usage: python -I room_test.py FILE.h5 D1|D2 OUT.json"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor", "pyfive-0.4.0"))
import pyfive
path, which, outp = sys.argv[1], sys.argv[2], sys.argv[3]
rng = np.random.default_rng(1)
with pyfive.File(path) as f:
    if which == 'D1':
        fr = f['position_0']['frequency'][:]; Hall = np.concatenate([f['position_%d' % i]['response'][:] for i in range(7)], 1)
        bands = [(500, 600), (600, 800), (800, 1000)]; sub = 4; V = 43.35
    else:
        fr = f['aperture_z1866mm']['frequency'][:]; Hall = f['aperture_z1866mm']['response'][:]
        bands = [(500, 1000), (1000, 2000), (2000, 3000), (3000, 4000), (4000, 5000)]; sub = 10; V = 186.0
d0 = float(fr[1]-fr[0]); H = Hall[:, ::sub]; nrec = H.shape[1]; print('loaded', Hall.shape, 'step', d0, 'receivers used', nrec, flush=True)
GRID = np.array([1/64, 1/16, 1/8, 0.15625, 0.1875, 0.21875, 0.25, 0.3125, 0.375, 0.5])
PS1 = np.array([0.5616, 0.5586, 0.5495, 0.5429, 0.5352, 0.5265, 0.5167, 0.4962, 0.4738, 0.4292])
PS2 = np.array([0.8684, 0.8584, 0.8282, 0.8081, 0.7856, 0.7611, 0.7353, 0.6849, 0.6358, 0.5474])
def nmax(y): return ((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum(0)
def gd(z, d): return np.angle(z[1:]*np.conj(z[:-1]))/(2*np.pi*d)
def stats(Hb, d):
    L = Hb.shape[0]*d; I = np.abs(Hb)**2; g = gd(Hb, d)
    nI, ng = nmax(I).mean()/L, nmax(g).mean()/L
    nb = 10; k = Hb.shape[0]//nb
    bI = np.array([nmax(I[j*k:(j+1)*k]).mean()/(k*d) for j in range(nb)]); bg = np.array([nmax(g[j*k:(j+1)*k]).mean()/(k*d) for j in range(nb)])
    return nI, ng, bI.std(ddof=1)/np.sqrt(nb), bg.std(ddof=1)/np.sqrt(nb), (bg/bI).std(ddof=1)/np.sqrt(nb)
def fit(t, edc_db, lo, hi):
    m = (edc_db <= lo) & (edc_db >= hi)
    if m.sum() < 5 or edc_db.min() > hi: return None
    return float(-60/np.polyfit(t[m], edc_db[m], 1)[0])
out = {'file': os.path.basename(path), 'step': d0, 'n_receivers_used': nrec, 'bands': {}}
for f1, f2 in bands:
    k1, k2 = int(round(f1/d0)), int(round(f2/d0)); Hb = H[k1:k2]; n = k2-k1; B = n*d0
    h = np.fft.ifft(Hb*np.hanning(n)[:, None], axis=0); E = (np.abs(h)**2).sum(1); t = np.arange(n)/B
    ip = int(np.argmax(E[:n//2])); E = E[ip:]; t = t[ip:]-t[ip]
    floor = float(np.median(E[-len(E)//10:])); Es = np.convolve(E, np.ones(9)/9, 'same')
    below = np.nonzero(Es < 10*floor)[0]; it = int(below[0]) if len(below) else len(E)-1
    edc = np.cumsum((E[:it]-floor)[::-1])[::-1]; edc_db = 10*np.log10(np.maximum(edc/edc[0], 1e-30))
    T = fit(t[:it], edc_db, -5, -25); Ta = fit(t[:it], edc_db, -5, -15); Tb = fit(t[:it], edc_db, -15, -35)
    Gam = 3*np.log(10)/(np.pi*T); relG = max(0.03, abs(Ta-Tb)/(2*T)) if (Ta and Tb) else 0.03
    fc = 0.5*(f1+f2); kap = Gam/(343.0**3/(4*np.pi*V*fc**2))
    snr_db = 10*np.log10(E[:it].sum()/(floor*it)); peak_to_floor = 10*np.log10(E.max()/floor)
    # envelope surrogates
    e_meas = np.zeros(n); e_meas[:len(E)] = E/nrec; e_meas[len(E):] = floor/nrec
    rate = 6*np.log(10)/T; e_clean = np.maximum(E-floor, 0)/nrec; e_clean[it:] = e_clean[max(it-5, 0):it].mean()*np.exp(-rate*(t[it:]-t[it-1]))
    ec = np.zeros(n); ec[:len(E)] = e_clean
    def surr(e, dec, nd=200):
        hh = np.sqrt(e)[:, None]*(rng.standard_normal((n, nd)) + 1j*rng.standard_normal((n, nd))); Z = np.fft.fft(hh, axis=0)[::dec]
        m = int(round(2*Gam/(d0*dec))); Z = Z[m:len(Z)-m]; s = stats(Z, d0*dec); return s[0]*Gam, s[1]*Gam
    dec = 1; res = None
    while True:
        d = d0*dec
        if d > Gam/2: res = {'usable': False}; break
        m = int(round(2*Gam/d)); Hd = Hb[::dec]; Hd = Hd[m:len(Hd)-m]
        nI, ng, eI, eg, er = stats(Hd, d); sm = surr(e_meas, dec); sc = surr(ec, dec)
        gate = max(abs(sm[0]/sc[0]-1), abs(sm[1]/sc[1]-1))
        x = d/Gam; fk = 1-0.35/kap; p1 = float(np.interp(x, GRID, PS1)); p2 = float(np.interp(x, GRID, PS2))
        res = {'usable': True, 'decimation': dec, 'd_over_Gamma': x, 'S1': nI*Gam, 'S1_stat': eI*Gam, 'S2': ng*Gam, 'S2_stat': eg*Gam,
               'S3': ng/nI, 'S3_stat': er, 'pred_S1': p1*fk, 'pred_S2': p2*fk, 'pred_S3': p2/p1, 'finite_kappa_factor': fk,
               'surrogate_measured_envelope': sm, 'surrogate_floor_removed': sc, 'noise_gate_rel_diff': gate, 'n_maxima_I_per_receiver': nI*len(Hd)*d}
        tol1 = np.hypot(np.hypot(relG, eI/nI), 0.03); tol2 = np.hypot(np.hypot(relG, eg/ng), 0.03)
        r1, r2, r3 = res['S1']/res['pred_S1']-1, res['S2']/res['pred_S2']-1, res['S3']/res['pred_S3']-1
        res.update({'dev_S1': r1, 'dev_S2': r2, 'dev_S3': r3, 'tol_S1': tol1, 'tol_S2': tol2, 'tol_S3': 0.03})
        w = max(abs(r1)/tol1, abs(r2)/tol2, abs(r3)/0.03); res['verdict'] = 'consistent' if w <= 1 else ('inconsistent' if w > 2 else 'marginal')
        res.setdefault('history', []); 
        if gate <= 0.02: break
        dec *= 2
    # intensity autocorrelation (mean over receivers), lags to 5 Gamma
    I = np.abs(Hb)**2; I = I/I.mean(0) - 1; nl = int(5*Gam/d0)+1
    acfI = np.array([np.mean(I[:len(I)-k]*I[k:]) for k in range(nl)]); acfI = acfI/acfI[0]
    b = {'T60': T, 'T60_5_15': Ta, 'T60_15_35': Tb, 'Gamma_Hz': Gam, 'Gamma_rel_unc': relG, 'kappa_centre': kap, 'snr_db': snr_db, 'peak_to_floor_db': peak_to_floor,
         'result': res, 'acf_I': acfI.tolist(), 'acf_lag_over_Gamma': (np.arange(nl)*d0/Gam).tolist(),
         'E_db': (10*np.log10(E/E.max()))[::max(1, len(E)//400)].tolist(), 't_E': t[::max(1, len(E)//400)].tolist()}
    if which == 'D1':
        Eb = (np.abs(Hall[k1:k2])**2).sum(1); w = max(3, int(round(20*Gam/d0))); run = np.convolve(Eb, np.ones(w)/w, 'same'); m = w//2
        y = (Eb/run)[m:len(Eb)-m]; L = len(y)*d0; yc = y - y.mean(); nl = int(4*Gam/d0)+1
        a = np.array([np.mean(yc[:len(yc)-k]*yc[k:]) for k in range(nl)]); a = a/a[0]; lag = np.arange(nl)*d0/Gam
        nb = 5; k = len(y)//nb; bl = np.array([nmax(y[j*k:(j+1)*k])/(k*d0)*Gam for j in range(nb)])
        b['test3'] = {'S4': float(nmax(y)/L*Gam), 'S4_stat': float(bl.std(ddof=1)/np.sqrt(nb)), 'n_maxima': int(nmax(y)), 'V4': float(y.var()/y.mean()**2*np.pi*kap), 'rel_var': float(y.var()/y.mean()**2),
                      'A4_1': float(np.interp(1.0, lag, a)), 'A4_sqrt3': float(np.interp(3**.5, lag, a)), 'acf': a.tolist(), 'lag': lag.tolist()}
    out['bands']['%d-%d' % (f1, f2)] = b
    print(f1, f2, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in b.items() if k not in ('acf_I', 'acf_lag_over_Gamma', 'E_db', 't_E', 'result', 'test3')}, flush=True)
    print('   ', {k: (np.round(v, 4).tolist() if not isinstance(v, (str, bool)) else v) for k, v in res.items()}, flush=True)
    if which == 'D1': print('    test3', {k: v for k, v in b['test3'].items() if k not in ('acf', 'lag')}, flush=True)
json.dump(out, open(outp, 'w'))
