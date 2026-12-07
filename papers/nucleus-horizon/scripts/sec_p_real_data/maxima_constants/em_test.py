"""Pre-registered electromagnetic tests (PREREG.md part 2). usage: python -I em_test.py E1|E2|E3 DATA_DIR OUT.json"""
import sys, os, json, glob, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor", "pyfive-0.4.0"))
which, ddir, outp = sys.argv[1], sys.argv[2], sys.argv[3]
rng = np.random.default_rng(1)
GRID = np.array([1/64, 1/16, 1/8, 0.15625, 0.1875, 0.21875, 0.25, 0.3125, 0.375, 0.5])
PS1 = np.array([0.5616, 0.5586, 0.5495, 0.5429, 0.5352, 0.5265, 0.5167, 0.4962, 0.4738, 0.4292])
PS2 = np.array([0.8684, 0.8584, 0.8282, 0.8081, 0.7856, 0.7611, 0.7353, 0.6849, 0.6358, 0.5474])
def nmax(y): return ((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum(0)
def gd(z, d): return np.angle(z[1:]*np.conj(z[:-1]))/(2*np.pi*d)
def stats(Hb, d):
    L = Hb.shape[0]*d; I = np.abs(Hb)**2; g = gd(Hb, d); nI, ng = nmax(I).mean()/L, nmax(g).mean()/L
    nb = 10; k = Hb.shape[0]//nb
    bI = np.array([nmax(I[j*k:(j+1)*k]).mean()/(k*d) for j in range(nb)]); bg = np.array([nmax(g[j*k:(j+1)*k]).mean()/(k*d) for j in range(nb)])
    return nI, ng, bI.std(ddof=1)/np.sqrt(nb), bg.std(ddof=1)/np.sqrt(nb), (bg/bI).std(ddof=1)/np.sqrt(nb)
def fit(t, e, lo, hi):
    m = (e <= lo) & (e >= hi)
    return float(-60/np.polyfit(t[m], e[m], 1)[0]) if (m.sum() >= 5 and e.min() <= hi) else None
def width(Hw, d0):
    n = Hw.shape[0]; B = n*d0; h = np.fft.ifft(Hw*np.hanning(n)[:, None], axis=0); E = (np.abs(h)**2).sum(1); t = np.arange(n)/B
    ip = int(np.argmax(E[:n//2])); E = E[ip:]; t = t[ip:]-t[ip]
    floor = float(np.median(E[-len(E)//10:])); Es = np.convolve(E, np.ones(9)/9, 'same'); below = np.nonzero(Es < 10*floor)[0]; it = int(below[0]) if len(below) else len(E)-1
    edc = np.cumsum((E[:it]-floor)[::-1])[::-1]; e = 10*np.log10(np.maximum(edc/edc[0], 1e-30))
    T = fit(t[:it], e, -5, -25); Ta = fit(t[:it], e, -5, -15); Tb = fit(t[:it], e, -15, -35)
    Gam = 3*np.log(10)/(np.pi*T); rel = max(0.03, abs(Ta-Tb)/(2*T)) if (Ta and Tb) else 0.03
    return dict(T60=T, T60_5_15=Ta, T60_15_35=Tb, Gamma=Gam, rel=rel, floor=floor, it=it, E=E, t=t, n=n, snr_db=float(10*np.log10(E[:it].sum()/(floor*it))))
def analyse(Hb, Hw, d0, pred):
    """Hb: observable (nf, nreal); Hw: array used for the width; pred(x=d/Gamma, Gam) -> (pS1, pS2, pS3)"""
    w = width(Hw, d0); Gam = w['Gamma']; n = w['n']; nrec = Hw.shape[1]; E, t, it, floor = w['E'], w['t'], w['it'], w['floor']
    e_meas = np.zeros(n); e_meas[:len(E)] = E/nrec; e_meas[len(E):] = floor/nrec
    rate = 6*np.log(10)/w['T60']; e_clean = np.maximum(E-floor, 0)/nrec; e_clean[it:] = e_clean[max(it-5, 0):it].mean()*np.exp(-rate*(t[it:]-t[it-1]))
    ec = np.zeros(n); ec[:len(E)] = e_clean
    def surr(e, dec, nd=200):
        hh = np.sqrt(e)[:, None]*(rng.standard_normal((n, nd)) + 1j*rng.standard_normal((n, nd))); Z = np.fft.fft(hh, axis=0)[::dec]
        m = int(round(2*Gam/(d0*dec))); Z = Z[m:len(Z)-m]; s = stats(Z, d0*dec); return s[0]*Gam, s[1]*Gam
    dec = 1
    while True:
        d = d0*dec
        if d > Gam/2: res = {'usable': False, 'last_decimation': dec}; break
        m = int(round(2*Gam/d)); Hd = Hb[::dec]; Hd = Hd[m:len(Hd)-m]
        nI, ng, eI, eg, er = stats(Hd, d); sm = surr(e_meas, dec); sc = surr(ec, dec); gate = max(abs(sm[0]/sc[0]-1), abs(sm[1]/sc[1]-1))
        p1, p2, p3 = pred(d/Gam, Gam)
        res = {'usable': True, 'decimation': dec, 'd_over_Gamma': d/Gam, 'S1': nI*Gam, 'S1_stat': eI*Gam, 'S2': ng*Gam, 'S2_stat': eg*Gam, 'S3': ng/nI, 'S3_stat': er,
               'pred_S1': p1, 'pred_S2': p2, 'pred_S3': p3, 'surrogate_measured_envelope': sm, 'surrogate_floor_removed': sc, 'noise_gate_rel_diff': gate,
               'tol_S1': float(np.hypot(np.hypot(w['rel'], eI/nI), 0.03)), 'tol_S2': float(np.hypot(np.hypot(w['rel'], eg/ng), 0.03))}
        if gate <= 0.02: break
        dec *= 2
    res.update({k: w[k] for k in ('T60', 'T60_5_15', 'T60_15_35', 'Gamma', 'rel', 'snr_db')})
    return res
tab = lambda x: (float(np.interp(x, GRID, PS1)), float(np.interp(x, GRID, PS2)))
out = {}
if which == 'E1':
    import pyfive
    f = pyfive.File(glob.glob(ddir + '/*.h5')[0]); fr = f['inf0_Freq'][:]; d0 = float(fr[1]-fr[0])
    H = np.stack([f['inf%d_S21R' % k][:] + 1j*f['inf%d_S21I' % k][:] for k in range(100)], 1); print('loaded', H.shape, d0, flush=True)
    for f1, f2 in ((3.0e9, 3.25e9), (3.25e9, 3.5e9), (3.5e9, 3.75e9), (3.75e9, 4.0e9)):
        k1, k2 = int(round((f1-fr[0])/d0)), int(round((f2-fr[0])/d0)); fc = 0.5*(f1+f2); Delta = 117.3e3*(3.5e9/fc)**2
        def pred(x, Gam):
            p1, p2 = tab(x); kap = Gam/Delta; return p1*(1-0.40/kap), p2*(1-0.35/kap), p2/p1*1.01
        r = analyse(H[k1:k2], H[k1:k2], d0, pred); r['kappa'] = r['Gamma']/Delta; out['%.2f-%.2f GHz' % (f1/1e9, f2/1e9)] = r
elif which == 'E2':
    S11, S21 = [], []
    for s in range(0, 400, 2):
        a = np.loadtxt('%s/subset/Measurements_A1/myTestData_T_0_S_%d.s2p' % (ddir, s), comments=('!', '#'))
        if s == 0:
            hdr = [l for l in open('%s/subset/Measurements_A1/myTestData_T_0_S_0.s2p' % ddir) if l.startswith('#')][0]; print('option line:', hdr.strip(), a.shape, flush=True)
            fmt = hdr.upper().split()
        def cx(c1, c2):
            if 'DB' in fmt: return 10**(c1/20)*np.exp(1j*np.deg2rad(c2))
            if 'MA' in fmt: return c1*np.exp(1j*np.deg2rad(c2))
            return c1 + 1j*c2
        S11.append(cx(a[:, 1], a[:, 2])); S21.append(cx(a[:, 3], a[:, 4])); fr = a[:, 0]
    S11 = np.stack(S11, 1); S21 = np.stack(S21, 1); d0 = float(fr[1]-fr[0])*(1e9 if 'GHZ' in fmt else 1e6 if 'MHZ' in fmt else 1e3 if 'KHZ' in fmt else 1.0)
    S11s = S11 - S11.mean(1, keepdims=True); out['mean_abs_S11_direct'] = float(np.abs(S11.mean(1)).mean()); out['rms_S11_stirred'] = float(np.sqrt((np.abs(S11s)**2).mean()))
    out['mean_abs_S21_unstirred'] = float(np.abs(S21.mean(1)).mean()); out['rms_S21'] = float(np.sqrt((np.abs(S21)**2).mean()))
    def pred(x, Gam): p1, p2 = tab(x); return p1, p2, p2/p1
    out['a_S21'] = analyse(S21, S21, d0, pred); out['b_S11_stirred'] = analyse(S11s, S11s, d0, pred); out['c_S11_raw'] = analyse(S11, S11s, d0, pred)
else:
    from scipy.io import loadmat
    files = sorted(glob.glob(ddir + '/Nonlinear port raw data for submission/20180419 1 port high loss/no diode/*_-10dBm.mat'), key=lambda p: int(os.path.basename(p).split('_')[0]))
    S = []; 
    for p in files: m = loadmat(p); S.append(m['S'].ravel()); fr = m['f'].ravel()*1e9
    S = np.stack(S, 1); d0 = float(fr[1]-fr[0]); Ss = S - S.mean(1, keepdims=True); print('loaded', S.shape, d0, flush=True)
    for f1, f2 in ((4.0e9, 5.0e9), (5.0e9, 6.5e9), (6.5e9, 8.0e9), (8.0e9, 9.5e9)):
        k1, k2 = int(round((f1-fr[0])/d0)), int(round((f2-fr[0])/d0)); fc = 0.5*(f1+f2); kap = 3 + 4*(fc-4.5e9)/5e9
        def pred(x, Gam):
            p1, p2 = tab(x); c = float(np.interp(kap, [2, 3, 5, 8], [0.78, 0.81, 0.855, 0.855])); return p1/0.5616*0.52, p2/0.8684*c, float('nan')
        r = analyse(S[k1:k2], Ss[k1:k2], d0, pred); r['kappa_authors'] = kap
        r['mean_abs_S_avg'] = float(np.abs(S[k1:k2].mean(1)).mean()); r['rms_S_fluct'] = float(np.sqrt((np.abs(Ss[k1:k2])**2).mean())); out['%.1f-%.1f GHz' % (f1/1e9, f2/1e9)] = r
for k, r in out.items():
    if isinstance(r, dict):
        if r.get('usable'):
            for s in ('S1', 'S2', 'S3'): r['dev_'+s] = r[s]/r['pred_'+s]-1 if r['pred_'+s] == r['pred_'+s] else None
        print(k, {a: (np.round(b, 4).tolist() if not isinstance(b, (str, bool, type(None))) else b) for a, b in r.items()}, flush=True)
    else: print(k, r)
json.dump(out, open(outp, 'w'), indent=1)
