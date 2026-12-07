"""Shared definitions for the prime-power comb TEMPLATE test (no physical derivation; a shape only).
P(k) = P0(k) [1 + eps D_a(s ln(k/k*) + t0)],  D_a(t) = -2 sum_{n=p^m} Lambda(n) n^(-1/2-a) cos(t log n)."""
import numpy as np
KSTAR = 0.05          # 1/Mpc, pivot of the comb argument (same convention as the first look: l* ~ k* D_A ~ 694)
LSTAR = 694.0         # demodulation multipole used only for interpolation in omega
WMAX = 100.0          # teeth with omega_n = s log n > WMAX are dropped (as in the first look)
NMAX = 97
# Planck 2018 base LCDM best fit, plikHM TTTEEE+lowl+lowE+lensing (Planck 2018 VI, table 1 "best fit")
FID = dict(ombh2=0.022383, omch2=0.12011, cosmomc_theta=1.040909e-2, tau=0.0543, logA=3.0448, ns=0.96605)
PARAMS = ['ombh2', 'omch2', 'cosmomc_theta', 'tau', 'logA', 'ns']
STEPS = dict(ombh2=0.0001, omch2=0.001, cosmomc_theta=0.000005, tau=0.004, logA=0.01, ns=0.004)

def prime_powers(N=NMAX):
    out = []; isp = np.ones(N + 1, bool); isp[:2] = False
    for p in range(2, N + 1):
        if isp[p]:
            isp[2*p::p] = False; q = p
            while q <= N: out.append((q, float(np.log(p)))); q *= p
    return sorted(out)
PP = prime_powers()

def camb_params(lmax, fid=FID, acc=2, lacc=2, intk=3, lsb=50, lens_acc=2, **over):
    import camb
    f = dict(fid); f.update(over)
    p = camb.set_params(ombh2=f['ombh2'], omch2=f['omch2'], cosmomc_theta=f['cosmomc_theta'], tau=f['tau'], mnu=0.06, nnu=3.046,
                        As=1e-10*np.exp(f['logA']), ns=f['ns'], lmax=lmax, lens_potential_accuracy=lens_acc)
    p.set_accuracy(AccuracyBoost=acc, lSampleBoost=lsb, lAccuracyBoost=lacc)
    p.Accuracy.IntkAccuracyBoost = intk
    p.NonLinear = 'NonLinear_lens'
    return p

def P0(k, fid=FID):
    return 1e-10*np.exp(fid['logA'])*(k/0.05)**(fid['ns'] - 1)

def splined_power(mod, fid=FID, kmin=5e-7, kmax=20.0, dlnk=4e-4):
    """mod(lnk_over_kstar) -> fractional modulation; returns a camb SplinedInitialPower."""
    import camb
    n = int(np.log(kmax/kmin)/dlnk) + 1
    k = kmin*np.exp(dlnk*np.arange(n))
    sp = camb.initialpower.SplinedInitialPower()
    sp.set_scalar_log_regular(k[0], k[-1], P0(k, fid)*(1 + mod(np.log(k/KSTAR))))
    return sp

def comb_D(t, a, nmax=NMAX):
    t = np.asarray(t, float); out = np.zeros_like(t)
    for n, L in PP:
        if n <= nmax: out += -2*L*n**(-0.5 - a)*np.cos(t*np.log(n))
    return out
