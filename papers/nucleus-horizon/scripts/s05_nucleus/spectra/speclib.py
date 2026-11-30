"""Spectral statistics on unfolded sequences (unit mean spacing). numpy/scipy only."""
import math, re, numpy as np
from scipy import special, stats
G = 0.5772156649015329
R_REF = dict(Poisson=0.38629, GOE=0.5307, GUE=0.5996)   # Atas-Bogomolny-Giraud-Roux 2013 (numerical large-N values)

# ---------- loading / unfolding ----------
def load_zeros_js(path, nmax=None):
    out = []; started = False
    with open(path) as f:
        for line in f:
            if not started:
                started = 'export const ZEROS_EXTENDED = Object.freeze([' in line; continue
            s = line.strip().rstrip(',')
            if not s or s[0] not in '0123456789': 
                if s.startswith(']'): break
                continue
            out.append(float(s))
            if nmax and len(out) >= nmax: break
    return np.array(out)
def theta_rs(t):
    t = np.asarray(t, float)
    return t/2*np.log(t/(2*math.pi*math.e)) - math.pi/8 + 1/(48*t) + 7/(5760*t**3)
def unfold_zeros(t):            # Riemann-von Mangoldt smooth part  N(t) = theta(t)/pi + 1
    return theta_rs(t)/math.pi + 1
def load_odlyzko_block(path):
    """returns (base:int, offsets:array). Header 'Values of gamma - BASE'."""
    txt = open(path).read(); base = int(re.search(r'gamma - (\d+)', txt).group(1))
    vals = [float(l) for l in txt.splitlines() if re.fullmatch(r'\s*\d+\.\d+\s*', l)]
    return base, np.array(vals)
def unfold_block(base, off):
    """x - x0 with density rho(t)=log(t/2pi)/(2pi) expanded to second order about t0=base+off[0] (third-order term < 1e-20)."""
    t0 = base + float(off[0]); d = off - off[0]
    rho = math.log(t0/(2*math.pi))/(2*math.pi); drho = 1/(2*math.pi*t0)
    return rho*d + 0.5*drho*d*d, t0

# ---------- theory ----------
def wig_goe_pdf(s): return math.pi/2*s*np.exp(-math.pi*s*s/4)
def wig_gue_pdf(s): return 32/math.pi**2*s*s*np.exp(-4*s*s/math.pi)
def wig_goe_cdf(s): return 1 - np.exp(-math.pi*np.asarray(s, float)**2/4)
def wig_gue_cdf(s):
    s = np.asarray(s, float); return special.erf(2*s/math.sqrt(math.pi)) - 4*s/math.pi*np.exp(-4*s*s/math.pi)
def sigma2_gue(L):
    L = np.asarray(L, float); si, ci = special.sici(2*math.pi*L)
    return (np.log(2*math.pi*L) + G + 1 - np.cos(2*math.pi*L) - ci)/math.pi**2 + L*(1 - 2/math.pi*si)
def sigma2_goe(L):
    L = np.asarray(L, float); si1, _ = special.sici(math.pi*L)
    return 2*sigma2_gue(L) + (si1/math.pi)**2 - si1/math.pi
def delta3_from_sigma2(f, L, n=4000):
    """Delta_3(L) = (2/L^4) int_0^L (L^3 - 2 L^2 r + r^3) Sigma^2(r) dr"""
    r = (np.arange(n) + 0.5)*L/n
    return float(2/L**4*np.sum((L**3 - 2*L*L*r + r**3)*f(r))*L/n)
def K_gue(tau): tau = np.abs(np.asarray(tau, float)); return np.minimum(tau, 1.0)
def K_goe(tau):
    tau = np.abs(np.asarray(tau, float)); out = np.empty_like(tau); m = tau <= 1
    out[m] = 2*tau[m] - tau[m]*np.log(1 + 2*tau[m]); t = tau[~m]
    out[~m] = 2 - t*np.log((2*t + 1)/(2*t - 1)); return out
def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
_PR = primes_upto(2_000_000)
def prime_power_terms(xmax, expo=1.0):
    """arrays (log p^r, weight 1/(r^2 p^(r*expo))) for p^r <= xmax"""
    lg, wt = [], []
    for p in _PR[_PR <= xmax]:
        r = 1; q = int(p)
        while q <= xmax:
            lg.append(r*math.log(p)); wt.append(1/(r*r*float(p)**(r*expo))); r += 1; q *= int(p)
    return np.array(lg), np.array(wt)
def sigma2_berry(L, E, tau_star=0.5):
    """Berry 1988 semiclassical number variance of the zeros at height E:
    diagonal prime sum for tau < tau_star, GUE form factor for tau > tau_star.
    Sigma^2 = (2/pi^2) [ sum_{p^r < (E/2pi)^tau*} sin^2(pi L tau_pr)/(r^2 p^r) + int_{tau*}^inf K_GUE(tau) sin^2(pi L tau)/tau^2 dtau ]"""
    L = np.atleast_1d(np.asarray(L, float)); lE = math.log(E/(2*math.pi))
    lg, wt = prime_power_terms(min(math.exp(tau_star*lE), 2e6))
    tau = lg/lE
    diag = np.array([np.sum(wt*np.sin(math.pi*l*tau)**2) for l in L])
    tt = np.linspace(tau_star, 1, 20001)
    mid = np.array([np.trapezoid(np.sin(math.pi*l*tt)**2/tt, tt) for l in L]) if tau_star < 1 else 0
    si, _ = special.sici(2*math.pi*L)
    tail = np.sin(math.pi*L)**2 + math.pi*L*(math.pi/2 - si)
    return 2/math.pi**2*(diag + mid + tail)
def sigma2_bridge_pred(L, a, lE, xmax=2e6):
    """Jittered-lattice prediction for zeros of A_a or B_a at height with log(t/2pi)=lE:
    v(L) = (2/pi^2) sum_{p^r} sin^2(pi L r log p/lE)/(r^2 p^(r(1+2a)))  (variance of the increment of arg zeta(1/2+a+it)/pi),
    Sigma^2(L) = v + E[{L+d}(1-{L+d})], d ~ N(0, v)."""
    L = np.atleast_1d(np.asarray(L, float)); lg, wt = prime_power_terms(xmax, 1 + 2*a)
    v = np.array([2/math.pi**2*np.sum(wt*np.sin(math.pi*l*lg/lE)**2) for l in L])
    z = np.linspace(-6, 6, 2401); pz = np.exp(-z*z/2); pz /= pz.sum()
    fl = np.array([np.sum(pz*((l + math.sqrt(vv)*z) % 1)*(1 - (l + math.sqrt(vv)*z) % 1)) for l, vv in zip(L, v)])
    return v, v + fl

# ---------- statistics ----------
def spacings(x): return np.diff(x)
def ratios(x):
    s = np.diff(x); return np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:])
def r_stat(x, nboot=1000, seed=1):
    """<r> with block-bootstrap standard error (blocks of 20 consecutive ratios, to respect short-range correlation)."""
    r = ratios(x); n = len(r); B = 20 if n >= 200 else 5; nb = n//B
    blocks = r[:nb*B].reshape(nb, B).mean(axis=1); rng = np.random.default_rng(seed)
    bs = blocks[rng.integers(0, nb, size=(nboot, nb))].mean(axis=1)
    return float(r.mean()), float(bs.std(ddof=1)), n
def sigma2(x, Ls, step=None):
    out = []
    for L in Ls:
        st = step or max(0.25, L/8.0)
        m = int((x[-1] - L - x[0])/st)
        if m < 2: out.append(float('nan')); continue
        # uniformly random window origins (fixed seed): a regular grid anchored at a level is biased for near-lattice spectra
        a = x[0] + np.sort(np.random.default_rng(12345 + int(8*L)).uniform(0, x[-1] - L - x[0], m))
        n = np.searchsorted(x, a + L) - np.searchsorted(x, a)
        out.append(float(np.mean((n - L)**2)) if len(a) > 1 else float('nan'))
    return np.array(out)
def delta3_window(xi, L):
    """Dyson-Mehta least-squares statistic for one window of length L; xi = levels relative to window centre."""
    n = len(xi)
    if n == 0: return 0.0
    i = np.arange(1, n + 1); sx = xi.sum(); sxx = (xi*xi).sum()
    return n*n/16.0 - sx*sx/L**2 + 1.5*n*sxx/L**2 - 3.0*sxx*sxx/L**4 + ((n - 2*i + 1)*xi).sum()/L
def delta3(x, Ls, maxwin=1500, seed=3):
    rng = np.random.default_rng(seed); out = []
    for L in Ls:
        a = np.arange(x[0], x[-1] - L, L/4.0)
        if len(a) > maxwin: a = np.sort(rng.choice(a, maxwin, replace=False))
        if len(a) == 0: out.append(float('nan')); continue
        i0 = np.searchsorted(x, a); i1 = np.searchsorted(x, a + L)
        out.append(float(np.mean([delta3_window(x[p:q] - (s + L/2), L) for p, q, s in zip(i0, i1, a)])))
    return np.array(out)
def form_factor(x, taus, M=None):
    """K(tau) = <|sum_j w_j exp(2 pi i tau x_j)|^2>, Hann taper with sum w^2 = 1, over consecutive blocks of M levels.
    The tau=0 peak has width ~ 2/M and is excluded by the caller."""
    N = len(x); M = M or N; nb = N//M
    w = np.hanning(M + 2)[1:-1]; w = w/np.sqrt((w*w).sum()); K = np.zeros(len(taus))
    for b in range(nb):
        xb = x[b*M:(b + 1)*M]; xb = xb - xb[0]
        for c in range(0, len(taus), 256):
            ph = np.exp(2j*math.pi*np.outer(taus[c:c + 256], xb))
            K[c:c + 256] += np.abs(ph @ w)**2
    return K/nb
def band_means(taus, K, bands=((0.1, 0.3), (0.3, 0.6), (0.6, 1.0), (1.0, 1.5), (1.5, 2.5))):
    return [float(K[(taus >= lo) & (taus < hi)].mean()) for lo, hi in bands]
def nnsd_summary(x, ref=None):
    s = spacings(x); d = dict(n=len(s), mean=float(s.mean()), var=float(s.var()), frac_lt_0p1=float((s < 0.1).mean()),
                              frac_lt_0p25=float((s < 0.25).mean()), lag1_corr=float(np.corrcoef(s[:-1], s[1:])[0, 1]))
    for nm, cdf in (('GOE_surmise', wig_goe_cdf), ('GUE_surmise', wig_gue_cdf), ('Poisson', lambda t: 1 - np.exp(-np.asarray(t)))):
        k = stats.kstest(s, cdf); d['KS_' + nm] = [float(k.statistic), float(k.pvalue)]
    if ref:
        for nm, sr in ref.items():
            k = stats.ks_2samp(s, sr); d['KS2_' + nm + '_ensemble'] = [float(k.statistic), float(k.pvalue)]
    h, e = np.histogram(s, bins=np.linspace(0, 4, 41), density=True); d['hist'] = [float(v) for v in h]
    return d
