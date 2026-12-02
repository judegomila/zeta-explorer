"""Shared routines for the open-channel study (numpy or cupy through the module argument xp).

Conventions (all energies in the units of the closed Hamiltonian):
  H_eff = H - (i/2) gamma sum_c |c><c|,   <c|c'> = delta_cc' (channel vectors normalised in the analysis)
  K(E)  = (gamma/2) C^dagger (E - H)^{-1} C  (M x M),   S(E) = (1 - iK)/(1 + iK)   [= 1 - i gamma C^dagger (E - H_eff)^{-1} C]
  one channel: w_n = |<n|c>|^2, sum_n w_n = 1;  K = (gamma/2) sum_n w_n/(E - E_n);  S = exp(i theta), theta = -2 arctan K
  time delay tau(E) = -i d/dE log det S = dtheta/dE = gamma sum_n w_n/(E-E_n)^2 / (1 + K^2)   (one channel)
                    = sum_m Gamma_m / ((E - eps_m)^2 + Gamma_m^2/4)   (any M; poles eps_m - i Gamma_m/2 of S)
  coupling g = (pi/2) gamma rho wbar  (rho = level density, wbar = mean of w_n = 1/n);  <S> = (1-g)/(1+g) at the band centre,
  T = 1 - |<S>|^2 = 4g/(1+g)^2,  g_FS = (g + 1/g)/2 = 2/T - 1,  overlap kappa = <Gamma>/D = (1/pi) ln((1+g)/|1-g|)  (Moldauer-Simonius)
"""
import numpy as np, math

def merge_doublets(E, W):
    """E (n,), W (n, k): merge exactly paired levels (Kramers doublets): energies averaged, overlaps summed."""
    return 0.5*(E[0::2] + E[1::2]), W[0::2] + W[1::2]

def local_density(E, lo=0.3, hi=0.7, deg=3):
    """cubic fit of the staircase on the central 40 % of the levels; returns (E0, rho(E) callable coefficients)"""
    n = len(E); i0, i1 = int(lo*n), int(hi*n)
    x0 = E[n//2]; sc = E[i1 - 1] - E[i0]
    p = np.polyfit((E[i0:i1] - x0)/sc, np.arange(i0, i1), deg)
    dp = np.polyder(p)
    return x0, sc, p, dp
def rho_of(Ex, dens):
    x0, sc, p, dp = dens
    return np.polyval(dp, (Ex - x0)/sc)/sc
def stair_of(Ex, dens):
    x0, sc, p, dp = dens
    return np.polyval(p, (Ex - x0)/sc)

def _sums(z, E, w, xp, chunk=2048):
    """S1 = sum w/(z-E), S2 = sum w/(z-E)^2 for an array of complex z"""
    S1 = xp.empty(z.shape, dtype=xp.complex128); S2 = xp.empty(z.shape, dtype=xp.complex128)
    for a in range(0, len(z), chunk):
        R = 1.0/(z[a:a + chunk, None] - E[None, :])
        S1[a:a + chunk] = R @ w; S2[a:a + chunk] = (R*R) @ w
    return S1, S2

def aberth(z, E, w, gam, xp, itmax=30, tol=1e-13, chunk=2048):
    """Ehrlich-Aberth iteration for all roots of P(z) = prod_n (z - E_n) * [1 + (i gamma/2) sum_n w_n/(z - E_n)] (monic, degree n).
    P'/P = sum_n 1/(z - E_n) + f'/f.  The term sum_{j != k} 1/(z_k - z_j) keeps the iterates apart."""
    sc = float(E[-1] - E[0]); n = len(z)
    for it in range(itmax):
        dz = xp.empty_like(z)
        for a in range(0, n, chunk):
            zc = z[a:a + chunk]
            R = 1.0/(zc[:, None] - E[None, :])
            S0 = R.sum(axis=1); S1 = R @ w; S2 = (R*R) @ w
            f = 1 + 0.5j*gam*S1; fp = -0.5j*gam*S2
            Nk = f/(S0*f + fp)
            Dm = zc[:, None] - z[None, :]
            Dm[xp.arange(len(zc)), xp.arange(a, a + len(zc))] = 1.0
            Q = (1.0/Dm).sum(axis=1) - 1.0
            dz[a:a + chunk] = Nk/(1 - Nk*Q)
        z = z - dz
        if float(abs(dz).max()) < tol*sc: break
    return z, float(abs(dz).max())/sc

def sumrule_defect(z, E, w, gam, xp):
    sw = float(w.sum())
    d1 = abs(complex(z.sum()) - (float(E.sum()) - 0.5j*gam*sw))/(abs(gam)*sw + 1e-300)
    t2 = float((E*E).sum()) - 1j*gam*float((w*E).sum()) - 0.25*gam*gam*sw*sw
    d2 = abs(complex((z*z).sum()) - t2)/abs(t2)
    return max(d1, d2)

def track_roots(E, w, gammas, xp, fac=1.10):
    """All n roots of 1 + (i gamma/2) sum_n w_n/(z - E_n) = 0 for an ascending list of gamma, by continuation in gamma
    (predictor dz/dgamma = 1/(gamma f'(z)), Ehrlich-Aberth corrector).  Returns list of arrays and list of sum-rule defects."""
    g = min(gammas[0], 1e-3*float(xp.diff(E).mean())/float(w.mean())/3.0)
    z = E - 0.5j*g*w
    z, _ = aberth(z, E, w, g, xp)
    out, defect = [], []
    for gt in gammas:
        while g < gt*(1 - 1e-12):
            gn = min(gt, g*fac)
            S1, S2 = _sums(z, E, w, xp)
            z = z + (gn - g)/(g*(-0.5j*g*S2))
            g = gn
            z, _ = aberth(z, E, w, g, xp)
        d = sumrule_defect(z, E, w, g, xp)
        out.append(z.copy()); defect.append(d)
    return out, defect

def roots_eig(E, w, gam, xp):
    v = xp.sqrt(w).astype(xp.complex128)
    Heff = xp.diag(E.astype(xp.complex128)) - 0.5j*gam*(v[:, None]*v[None, :])
    return xp.linalg.eigvals(Heff)

def tau_one(Eg, E, w, gam, xp, chunk=4096):
    """one-channel time delay and K on the grid Eg"""
    tau = xp.empty(Eg.shape); K = xp.empty(Eg.shape)
    for a in range(0, len(Eg), chunk):
        R = 1.0/(Eg[a:a + chunk, None] - E[None, :])
        k = 0.5*gam*(R @ w); K[a:a + chunk] = k
        tau[a:a + chunk] = gam*((R*R) @ w)/(1 + k*k)
    return tau, K

def tau_poles(Eg, z, xp, chunk=4096):
    """time delay of det S from the poles z = eps - i Gamma/2"""
    eps = z.real; G = -2*z.imag
    tau = xp.empty(Eg.shape)
    for a in range(0, len(Eg), chunk):
        tau[a:a + chunk] = (G[None, :]/((Eg[a:a + chunk, None] - eps[None, :])**2 + 0.25*G[None, :]**2)).sum(axis=1)
    return tau

def count_maxima(t):
    return int(((t[1:-1] > t[:-2]) & (t[1:-1] >= t[2:])).sum())

def acf(x, nlag):
    x = x - x.mean(); n = len(x)
    f = np.fft.rfft(x, 2*n); c = np.fft.irfft(f*np.conj(f))[:nlag]
    return c/(n - np.arange(nlag))

# ---- reference laws -------------------------------------------------------------------------------------
def _fsA(y, gf):
    return 0.5*(np.exp(-(gf - 1)*y) - np.exp(-(gf + 1)*y))          # exp(-gf y) sinh y, without overflow
def fs_cdf_beta2(y, g):
    """Fyodorov-Sommers, one channel, unitary class: P(y' < y), y = pi Gamma/D, g_FS = (g+1/g)/2;  1 - exp(-g_FS y) sinh(y)/y"""
    gf = 0.5*(g + 1.0/g); y = np.maximum(np.asarray(y, float), 1e-300)
    return np.where(y < 1e-5, gf*y, 1 - _fsA(y, gf)/y)
def fs_pdf_beta2(y, g):
    """density -d/dy [exp(-g_FS y) sinh(y)/y]"""
    gf = 0.5*(g + 1.0/g); y = np.maximum(np.asarray(y, float), 1e-300)
    dA = 0.5*(-(gf - 1)*np.exp(-(gf - 1)*y) + (gf + 1)*np.exp(-(gf + 1)*y))
    return np.where(y < 1e-5, gf, -dA/y + _fsA(y, gf)/y**2)
def kappa_of_g(g):
    return math.log((1 + g)/abs(1 - g))/math.pi
def g_of_kappa(kappa, M=1):
    return math.tanh(math.pi*kappa/(2*M))
def delay_sample(beta, g, n, rng):
    """samples of tau/(2 pi rho) for one channel: tau = tau0/(g_FS + sqrt(g_FS^2-1) cos phi), 1/tau0 ~ Gamma(beta/2+1, scale 2/beta)"""
    gf = 0.5*(g + 1.0/g); u = rng.gamma(beta/2 + 1, 2.0/beta, n); phi = rng.uniform(0, 2*np.pi, n)
    return 1.0/(u*(gf + math.sqrt(max(gf*gf - 1, 0))*np.cos(phi)))
