"""Datasets, whitening, nuisance projection and the comb / single-tone scans.
The comb is a TEMPLATE with no physical derivation. Theory space: arrays T[l, 3] with columns (TT, EE, TE), raw C_l in muK^2,
l = 0..LMAX. A dataset maps theory space linearly to its data vector (binning windows), carries a covariance, a residual
at the fiducial LCDM model, and nuisance directions that are projected out exactly (flat priors) from residual and template."""
import os, json, numpy as np, scipy.linalg as sla
from scipy.interpolate import CubicSpline
from scipy.special import loggamma, erf
import comblib as cl
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A_GRID = (0.0, 0.125, 0.25, 0.375, 0.5, 0.75, 1.0)
S_GRID = np.arange(3.0/np.log(2), 60.0/np.log(2), 0.1)      # same s grid as the first look (823 values)
T0_GRID = np.arange(0.0, 100.0, 0.025)                      # same t0 grid as the first look (4000 values)

# ---------------------------------------------------------------- response
class Response:
    """R(omega, l, X): response of C_l to delta*exp(i omega ln k/k*). Interpolated in omega after demodulation by
    exp(i omega ln((l+1/2)/LSTAR)) with a cubic spline on the grid of step 0.25."""
    def __init__(self, path, lensed=True, lmax=None, stride=1):
        z = np.load(path); self.ws = z['ws'][::stride]; R = z['RL' if lensed else 'RU'][::stride]
        if lmax is not None: R = R[:, :lmax + 1]
        self.L = R.shape[1]; self.fid = z['fid_lensed' if lensed else 'fid_unlensed'][:self.L]
        self.x = np.log((np.arange(self.L) + 0.5)/cl.LSTAR)
        self.sp = CubicSpline(self.ws, R*np.exp(-1j*self.ws[:, None, None]*self.x[None, :, None]), axis=0)
    def __call__(self, w):
        w = np.atleast_1d(w)
        return self.sp(w)*np.exp(1j*w[:, None, None]*self.x[None, :, None])     # (K, L, 3) complex

def crude_response(w, fid):
    """First-look projection: dC_l/C_l = T(w) exp(i w ln(l/694)), T(w) = Gamma(1-iw/2)Gamma(1/2)/(2Gamma(3/2-iw/2)), all spectra."""
    w = np.atleast_1d(w).astype(float); L = fid.shape[0]
    T = np.exp(loggamma(1 - 0.5j*w) - loggamma(1.5 - 0.5j*w))*np.sqrt(np.pi)/2
    x = np.log(np.maximum(np.arange(L), 1)/cl.LSTAR)
    return T[:, None, None]*np.exp(1j*w[:, None, None]*x[None, :, None])*fid[None]

# ---------------------------------------------------------------- datasets
class Dataset:
    def __init__(self, name, data, cov, M, fid, nuis_theory, nuis_data=()):
        """M: (Ndata, 3L) acting on T.T.reshape(-1) (spectrum-major: TT block, EE block, TE block)."""
        self.name, self.M, self.cov, self.data = name, M, cov, data
        self.N = len(data); self.L = M.shape[1]//3
        self.Lc = np.linalg.cholesky(cov)
        self.model = M @ fid[:self.L].T.reshape(-1)
        self.r_raw = sla.solve_triangular(self.Lc, data - self.model, lower=True)
        Nm = [M @ t[:self.L].T.reshape(-1) for t in nuis_theory] + [np.asarray(v, float) for v in nuis_data]
        self.nuis_raw = np.stack(Nm, 1) if Nm else np.zeros((self.N, 0))
        Nw = sla.solve_triangular(self.Lc, self.nuis_raw, lower=True)
        if Nw.shape[1]:
            U, sv, _ = np.linalg.svd(Nw/np.linalg.norm(Nw, axis=0), full_matrices=False)
            self.Q = U[:, sv > 1e-7*sv[0]]; self.sv = sv
        else: self.Q = np.zeros((self.N, 0)); self.sv = np.zeros(0)
        self.A = sla.solve_triangular(self.Lc, M, lower=True)
        self.A -= self.Q @ (self.Q.T @ self.A)
        self.y = self.r_raw - self.Q @ (self.Q.T @ self.r_raw)
        self.chi2_raw = float(self.r_raw @ self.r_raw); self.chi2_proj = float(self.y @ self.y); self.dof = self.N - self.Q.shape[1]
    def tmpl(self, R):   # R: (K, L', 3) complex or real, L' >= L  ->  (N, K) whitened, nuisance-projected
        return self.A @ R[:, :self.L, :].transpose(0, 2, 1).reshape(R.shape[0], -1).T

class Joint:
    """Independent datasets stacked (block-diagonal covariance)."""
    def __init__(self, parts):
        self.parts = parts; self.name = '+'.join(p.name for p in parts); self.N = sum(p.N for p in parts)
        self.y = np.concatenate([p.y for p in parts]); self.dof = sum(p.dof for p in parts)
        self.chi2_raw = sum(p.chi2_raw for p in parts); self.chi2_proj = sum(p.chi2_proj for p in parts)
    def tmpl(self, R): return np.concatenate([p.tmpl(R) for p in parts], 0) if (parts := self.parts) else None

def load_derivs(path=None):
    z = np.load(path or ROOT + '/out/derivs.npz'); return z['fid'], [z['d_' + k] for k in cl.PARAMS]

def blockmask(T, cols):   # keep only some spectra of a theory-space array
    o = np.zeros_like(T); o[:, cols] = T[:, cols]; return o

def planck_lite(L, fid, derivs, which='TTTEEE', lmin_tt=30):
    """Planck 2018 plik_lite v22 (TT 215 bins l=30-2508, TE 199 and EE 199 bins l=30-1996), C_l units. Mirror: planck-lite-py."""
    d = ROOT + '/data/pliklite_dl/'
    bval, X, sig = np.loadtxt(d + 'cl_cmb_plik_v22.dat', unpack=True)
    blmin = np.loadtxt(d + 'blmin.dat').astype(int); blmax = np.loadtxt(d + 'blmax.dat').astype(int); bw = np.loadtxt(d + 'bweight.dat')
    from scipy.io import FortranFile
    f = FortranFile(d + 'c_matrix_plik_v22.dat', 'r'); cov = f.read_reals(dtype=float).reshape((613, 613)); f.close()
    cov = np.tril(cov) + np.tril(cov, -1).T          # as in the reference reader: lower triangle is authoritative
    nb = (215, 199, 199); col = (0, 2, 1)            # data order TT, TE, EE ; theory columns TT=0, EE=1, TE=2
    M = np.zeros((613, 3*L)); row = 0
    for sp in range(3):
        for i in range(nb[sp]):
            l0, l1 = blmin[i] + 30, blmax[i] + 30
            M[row, col[sp]*L + l0: col[sp]*L + l1 + 1] = bw[blmin[i]:blmax[i] + 1]; row += 1
    sel = {'TTTEEE': np.arange(613), 'TT': np.arange(215), 'TEEE': np.arange(215, 613), 'TE': np.arange(215, 414), 'EE': np.arange(414, 613)}[which]
    # nuisance: 6 LCDM derivatives, overall calibration (all spectra), TE and EE polarisation-efficiency modes
    nt = list(derivs) + [fid]
    if which in ('TTTEEE', 'TEEE'): nt += [blockmask(fid, [2]), blockmask(fid, [1])]
    ds = Dataset('Planck_' + which, X[sel], cov[np.ix_(sel, sel)], M[sel], fid, nt)
    ds.bval = bval[sel]; ds.sig = sig[sel]; ds.sel = sel; ds.cov_full = cov; ds.M_full = M; ds.X_full = X
    return ds

# ---------------------------------------------------------------- scan
def teeth(s, wmax=cl.WMAX):
    t = [(n, L) for n, L in cl.PP if s*np.log(n) <= wmax]
    return np.array([n for n, _ in t], float), np.array([L for _, L in t])

def Umat(ns, Ls, a, t0s):
    """template(t0, a) = sum_n -c_n [cos(t0 ln n) Re R_n - sin(t0 ln n) Im R_n],  c_n = 2 Lambda(n) n^(-1/2-a)."""
    ph = np.outer(t0s, np.log(ns)); c = 2*Ls*ns**(-0.5 - a)
    return np.concatenate([-c*np.cos(ph), c*np.sin(ph)], 1)

def basis(ds, resp, s):
    ns, Ls = teeth(s); Rb = ds.tmpl(resp(s*np.log(ns)))
    return ns, Ls, np.concatenate([Rb.real, Rb.imag], 1)      # (N, 2K)

def point(ds, resp, s, t0, a):
    """eps_hat, sigma, z and the whitened template at one point."""
    ns, Ls, B = basis(ds, resp, s); u = Umat(ns, Ls, a, np.array([t0]))[0]; m = B @ u
    den = float(m @ m); num = float(m @ ds.y)
    return dict(eps=num/den, sigma=den**-0.5, z=num/np.sqrt(den), n_teeth=len(ns)), m

def tone_vec(ds, resp, w, amp, phase):
    """whitened data-space vector of dP/P = amp cos(w ln(k/k*) + phase)."""
    Rb = ds.tmpl(resp(np.array([w])))[:, 0]
    return amp*(np.cos(phase)*Rb.real - np.sin(phase)*Rb.imag)

def comb_vec(ds, resp, s, t0, a, eps):
    return eps*point(ds, resp, s, t0, a)[1]

def tone_scan(ds, resp, ws, Y=None):
    """Free-amplitude, free-phase single log-oscillation at each frequency: Delta chi^2 (2 d.o.f.), amplitude, phase."""
    out = np.zeros((len(ws), 3)); sim = None if Y is None else np.zeros((len(ws), Y.shape[1]), np.float32)
    for i0 in range(0, len(ws), 64):
        w = ws[i0:i0 + 64]; Rb = ds.tmpl(resp(w))
        for j in range(len(w)):
            B = np.stack([Rb[:, j].real, Rb[:, j].imag], 1); G = B.T @ B; b = B.T @ ds.y; c = np.linalg.solve(G, b)
            out[i0 + j] = (b @ c, np.hypot(c[0], c[1]), np.arctan2(-c[1], c[0]))
            if Y is not None:
                bs = B.T @ Y; sim[i0 + j] = np.einsum('is,is->s', bs, np.linalg.solve(G, bs))
    return out, sim

def limit95(eps, sig):
    """95% upper limit on |eps| with t0 marginalised (flat prior on t0 over the grid and on eps):
    posterior = sum_j w_j N(eps_j, sig_j), w_j ~ sig_j exp(z_j^2/2)."""
    z = eps/sig; lw = np.log(sig) + 0.5*z*z; w = np.exp(lw - lw.max()); w /= w.sum()
    lo, hi = 0.0, float(np.max(np.abs(eps) + 6*sig))
    for _ in range(50):
        x = 0.5*(lo + hi); F = float(w @ (0.5*(erf((x - eps)/(sig*np.sqrt(2))) - erf((-x - eps)/(sig*np.sqrt(2))))))
        lo, hi = (x, hi) if F < 0.95 else (lo, x)
    return 0.5*(lo + hi)

def scan(ds, resp, Y=None, inj=None, s_grid=S_GRID, t0s=T0_GRID, a_grid=A_GRID, log=None, want_limits=True, keep=None):
    """Matched filter over (s, t0, a). Y: (N, nsim) whitened unit-variance simulations (nuisance projection is implicit in the
    projected basis). inj: dict name -> (vector (N,), slice of simulation columns) : extra simulation sets Y[:, sl] + vector.
    Returns per-(a, s) data maxima, per-simulation maxima of |z|, and the comb-specificity statistics."""
    import time; tic = time.time()
    nA, nS = len(a_grid), len(s_grid)
    R = dict(zmax=np.zeros((nA, nS)), t0best=np.zeros((nA, nS)), epsbest=np.zeros((nA, nS)), sigbest=np.zeros((nA, nS)),
             sigmed=np.zeros((nA, nS)), lim95=np.zeros((nA, nS)), limmed=np.zeros((nA, nS)), limmax=np.zeros((nA, nS)), sigmax=np.zeros((nA, nS)), tone_dchi2=np.zeros(nS), tone_amp=np.zeros(nS), nteeth=np.zeros(nS, int),
             z2mean=np.zeros((nA, nS)), d1=np.full((nA, nS), -np.inf))
    sets = {}
    if Y is not None: sets['null'] = (None, slice(0, Y.shape[1]))
    for k, v in (inj or {}).items(): sets[k] = v
    S = {k: dict(zmax_a=np.zeros((nA, Y[:, sl].shape[1]), np.float32), d1=np.full(Y[:, sl].shape[1], -np.inf, np.float32),
                 zmax_s=np.zeros((nS, Y[:, sl].shape[1]), np.float32), arg=np.zeros((3, Y[:, sl].shape[1]), np.float32),
                 best=np.zeros(Y[:, sl].shape[1], np.float32)) for k, (v, sl) in sets.items()}
    for i, s in enumerate(s_grid):
        ns, Ls, B = basis(ds, resp, s); K = len(ns); R['nteeth'][i] = K
        G = B.T @ B; b = B.T @ ds.y
        i2 = [0, K]; G2 = G[np.ix_(i2, i2)]; c2 = np.linalg.solve(G2, b[i2]); tone = float(b[i2] @ c2)
        R['tone_dchi2'][i] = tone; R['tone_amp'][i] = np.hypot(*c2)
        bs = {}; tones = {}
        for k, (v, sl) in sets.items():
            x = (B.T @ Y[:, sl]).astype(np.float32)
            if v is not None: x = x + (B.T @ v).astype(np.float32)[:, None]
            bs[k] = x; x2 = x[i2].astype(float); tones[k] = np.einsum('is,is->s', x2, np.linalg.solve(G2, x2)).astype(np.float32)
        for ia, a in enumerate(a_grid):
            U = Umat(ns, Ls, a, t0s); den = np.einsum('ti,ti->t', U @ G, U); num = U @ b; z = num/np.sqrt(den)
            j = int(np.argmax(np.abs(z)))
            R['zmax'][ia, i] = z[j]; R['t0best'][ia, i] = t0s[j]; R['epsbest'][ia, i] = num[j]/den[j]; R['sigbest'][ia, i] = den[j]**-0.5
            R['sigmed'][ia, i] = np.median(den**-0.5); R['z2mean'][ia, i] = np.mean(z*z); R['d1'][ia, i] = z[j]**2 - tone
            ul = np.abs(num/den) + 1.645*den**-0.5; R['limmed'][ia, i] = np.median(ul); R['limmax'][ia, i] = ul.max(); R['sigmax'][ia, i] = np.max(den**-0.5)
            if want_limits: R['lim95'][ia, i] = limit95(num/den, den**-0.5)
            Un = (U/np.sqrt(den)[:, None]).astype(np.float32)
            for k in sets:
                Z = Un @ bs[k]; np.abs(Z, out=Z); zm = Z.max(0); St = S[k]
                St['zmax_a'][ia] = np.maximum(St['zmax_a'][ia], zm); St['zmax_s'][i] = np.maximum(St['zmax_s'][i], zm)
                St['d1'] = np.maximum(St['d1'], zm*zm - tones[k])
                upd = zm > St['best']
                if upd.any():
                    St['best'][upd] = zm[upd]; St['arg'][0, upd] = s; St['arg'][1, upd] = t0s[Z[:, upd].argmax(0)]; St['arg'][2, upd] = a
        if log and i % 40 == 0: print(f'{ds.name} scan {i}/{nS} s={s:.2f} K={K} t={time.time() - tic:.0f}s', file=log, flush=True)
    R['sims'] = S; R['s_grid'] = s_grid; R['a_grid'] = np.array(a_grid)
    ia, i = np.unravel_index(np.argmax(np.abs(R['zmax'])), R['zmax'].shape)
    R['best'] = dict(a=float(a_grid[ia]), s=float(s_grid[i]), t0=float(R['t0best'][ia, i]), z=float(R['zmax'][ia, i]), eps=float(R['epsbest'][ia, i]),
                     sigma=float(R['sigbest'][ia, i]), n_teeth=int(R['nteeth'][i]), tone_dchi2_at_fundamental=float(R['tone_dchi2'][i]))
    ia, i = np.unravel_index(np.argmax(R['d1']), R['d1'].shape)
    R['best_d1'] = dict(a=float(a_grid[ia]), s=float(s_grid[i]), t0=float(R['t0best'][ia, i]), d1=float(R['d1'][ia, i]), z=float(R['zmax'][ia, i]))
    return R

# ---------------------------------------------------------------- other datasets (opened only after PREREG.md)
def _dl_fac(L):
    l = np.arange(L); return l*(l + 1)/(2*np.pi)

def _aberr_mode(fid, L):
    """l dD_l/dl for all spectra, converted back to C_l (aberration / small rescaling of l); projected out for ACT, SPT."""
    f = _dl_fac(L)[:, None]; D = fid[:L]*f; l = np.arange(L)[:, None]
    g = np.gradient(D, axis=0)*l; f[0] = 1; return g/f

def act_dr6_lite(L, fid, derivs, which='TTTEEE', lmin=600, lmax=4000):
    """ACT DR6 CMB-only (foreground-marginalised) bandpowers, D_l units (Louis et al. 2025; likelihood DR6-ACT-lite v1.0).
    Bands with 600 <= l_eff <= lmax kept (official cut 600-6500; upper cut lowered because the response is computed to l=4300)."""
    from astropy.io import fits
    h = fits.open(ROOT + '/data/act_dl/v1.0/dr6_data_cmbonly.fits')
    wins = {int(x.header['SACCNAME']): x.data for x in h if x.name == 'window:Bandpower'}
    cov = np.array(h['covariance'].data, float); col = {'data:cl_00': 0, 'data:cl_0e': 2, 'data:cl_ee': 1}; name = {'data:cl_00': 'TT', 'data:cl_0e': 'TE', 'data:cl_ee': 'EE'}
    rows, data, ell, spec, keep = [], [], [], [], []; f = _dl_fac(L); k = 0
    for ext in ('data:cl_00', 'data:cl_0e', 'data:cl_ee'):
        d = h[ext].data
        for j in range(len(d)):
            w = wins[int(d['window'][j])]; ls = np.asarray(w['values'], int); wt = np.asarray(w['weight'], float)[:, int(d['window_ind'][j])]
            r = np.zeros(3*L); ok = ls < L; r[col[ext]*L + ls[ok]] = wt[ok]*f[ls[ok]]
            lost = np.abs(wt[~ok]).sum()/np.abs(wt).sum()
            use = (lmin <= d['ell'][j] <= lmax) and lost < 1e-3 and name[ext] in {'TTTEEE': ('TT', 'TE', 'EE'), 'TEEE': ('TE', 'EE'), 'TT': ('TT',)}[which]
            rows.append(r); data.append(float(d['value'][j])); ell.append(float(d['ell'][j])); spec.append(name[ext]); keep.append(bool(use)); k += 1
    keep = np.array(keep); M = np.array(rows)[keep]; data = np.array(data)[keep]
    nt = list(derivs) + [fid, blockmask(fid, [2]) + 2*blockmask(fid, [1]), _aberr_mode(fid, fid.shape[0])]
    if which == 'TT': nt.pop(-2)
    ds = Dataset('ACT_' + which, data, cov[np.ix_(keep, keep)], M, fid, nt)
    ds.bval = np.array(ell)[keep]; ds.spec = np.array(spec)[keep]; ds.sig = np.sqrt(np.diag(ds.cov)); return ds

def spt3g_d1_lite(L, fid, derivs, which='TTTEEE'):
    """SPT-3G D1 T&E SPT-lite (Camphuis et al. 2025), D_l units; TT 52 bands l_eff 424-2974, TE and EE 72 bands 424-3974."""
    d = ROOT + '/data/spt_dl/'; bdp = np.loadtxt(d + 'SPT3G_D1_TnE_lite_bdp.txt'); cov = np.loadtxt(d + 'SPT3G_D1_TnE_lite_cov.txt')
    f = _dl_fac(L); rows, ell, spec = [], [], []; col = {'TT': 0, 'TE': 2, 'EE': 1}
    for n in ('TT', 'TE', 'EE'):
        w = np.loadtxt(d + n + '_lxl_window_functions.txt'); ls = w[:, 0].astype(int)
        for j in range(1, w.shape[1]):
            r = np.zeros(3*L); ok = ls < L; r[col[n]*L + ls[ok]] = w[ok, j]*f[ls[ok]]; rows.append(r)
            ell.append(float((w[:, j]*ls).sum()/w[:, j].sum())); spec.append(n)
    spec = np.array(spec); keep = np.ones(len(spec), bool)
    if which == 'TT': keep = spec == 'TT'
    if which == 'TEEE': keep = spec != 'TT'
    nt = list(derivs) + [fid, blockmask(fid, [2]) + 2*blockmask(fid, [1]), _aberr_mode(fid, fid.shape[0])]
    if which == 'TT': nt.pop(-2)
    ds = Dataset('SPT_' + which, bdp[keep], cov[np.ix_(keep, keep)], np.array(rows)[keep], fid, nt)
    ds.bval = np.array(ell)[keep]; ds.spec = spec[keep]; ds.sig = np.sqrt(np.diag(ds.cov)); return ds

def hm_cross_tt(L, fid, derivs, lmax=1500):
    """SMICA HM1 x HM2 TT, own pseudo-C_l (scripts/05_hm_cross.py), binned with the plik_lite TT bins up to lmax, C_l units.
    Diagonal Gaussian covariance: var(C_l) = [(S+N1)(S+N2) + S^2] / ((2l+1) f_eff), f_eff = w2^2/w4, with S+N_i from the
    half-mission auto spectra and S from the fiducial model; binned with the bin weights. Nuisance: LCDM, calibration,
    Poisson (constant C_l), a clustered-source power law (D_l ~ l^0.8) and a beam-width mode (C_l l(l+1))."""
    z = np.load(ROOT + '/out/hm_cross_tt.npz'); d = ROOT + '/data/pliklite_dl/'
    blmin = np.loadtxt(d + 'blmin.dat').astype(int); blmax = np.loadtxt(d + 'blmax.dat').astype(int); bw = np.loadtxt(d + 'bweight.dat')
    nb = int(np.sum(blmax[:215] + 30 <= lmax)); Lh = len(z['cl_cross']); M = np.zeros((nb, 3*L)); Wb = np.zeros((nb, Lh))
    for i in range(nb):
        M[i, blmin[i] + 30: blmax[i] + 31] = bw[blmin[i]:blmax[i] + 1]; Wb[i, blmin[i] + 30: blmax[i] + 31] = bw[blmin[i]:blmax[i] + 1]
    l = np.arange(Lh); S = fid[:Lh, 0]; feff = float(z['w2'])**2/float(z['w4'])
    from scipy.ndimage import uniform_filter1d
    N1 = uniform_filter1d(z['cl_11'] - z['cl_cross'], 51, mode='nearest'); N2 = uniform_filter1d(z['cl_22'] - z['cl_cross'], 51, mode='nearest')
    var = ((S + N1)*(S + N2) + S*S)/((2*l + 1)*feff)
    cov = np.diag((Wb**2) @ var)
    lt = np.arange(fid.shape[0], dtype=float); lt[0] = 1
    def tt(v): o = np.zeros_like(fid); o[:, 0] = v; return o
    nt = list(derivs) + [fid, tt(np.ones_like(lt)), tt(lt**0.8/(lt*(lt + 1))), tt(fid[:, 0]*lt*(lt + 1))]
    ds = Dataset('SMICA_HMxHM_TT', Wb @ z['cl_cross'], cov, M, fid, nt); ds.bval = (M[:, :L] @ np.arange(L))/M[:, :L].sum(1); ds.sig = np.sqrt(np.diag(cov)); return ds
