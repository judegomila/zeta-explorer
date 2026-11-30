# Equation of state of the zeta fluid under the three mechanisms.
#   Phi(sigma)        = log zeta(sigma)                      sigma > 1 (Euler product; total log partition function)
#   mechanism (a)     = log Z_N(sigma), finite prime cutoff  all sigma > 0
#   mechanism (b0)    = log |zeta(sigma)| continued on the real axis
#   mechanism (b)     = log |zeta(sigma + i x)| on a line of height x, and its mean over heights
# Responses: U = -dPhi/dsigma, VarE = d^2 Phi/dsigma^2, C_v = sigma^2 VarE, S = Phi + sigma U.
# Run:  python eos_zeta.py     (writes data/s16_fluid/eos_zeta.json, data/s16_fluid/stability_map.npz)
import json, math, os, sys, time
import mpmath as mp
import numpy as np
from flint import acb, acb_series, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'data', 's16_fluid')
os.makedirs(OUT, exist_ok=True)
R = {}
mp.mp.dps = 40
ns = lambda v, d=30: mp.nstr(v, d)

# ---------------------------------------------------------------- A. sigma > 1, 30 digits
def resp(s):
    z = mp.zeta(s); z1 = mp.zeta(s, derivative=1); z2 = mp.zeta(s, derivative=2)
    Phi = mp.log(z); U = -z1 / z; Var = z2 / z - (z1 / z) ** 2
    return Phi, U, Var, s * s * Var, Phi + s * U
A = []
for s in ['3', '2.5', '2', '1.75', '1.5', '1.25', '1.1', '1.05', '1.01', '1.001', '1.0001']:
    sg = mp.mpf(s); Phi, U, Var, Cv, S = resp(sg); v = sg - 1
    A.append(dict(sigma=s, Phi=ns(Phi), U=ns(U), VarE=ns(Var), Cv=ns(Cv), S=ns(S),
                  Phi_plus_log_v=ns(Phi + mp.log(v), 15), U_minus_1_over_v=ns(U - 1 / v, 15),
                  Cv_v2=ns(Cv * v * v, 15)))
R['A_euler_side'] = A
R['A_note'] = 'log zeta(1+v) = -log v + gamma v + O(v^2); U = 1/v - gamma + O(v); gamma = ' + ns(mp.euler, 20)

# direct Euler product check (float64 primes <= 1e7) with tail bound sum_{p>X} p^-sigma < X^(1-sigma)/(sigma-1)
def sieve(n):
    b = np.ones(n + 1, dtype=bool); b[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]: b[i * i::i] = False
    return np.nonzero(b)[0].astype(np.float64)
PR = sieve(10 ** 7)
chk = []
for sg in (2.0, 3.0, 1.5):
    direct = float(-np.sum(np.log1p(-PR ** (-sg))))
    chk.append(dict(sigma=sg, euler_product_primes_le_1e7=direct, log_zeta=float(mp.log(mp.zeta(sg))),
                    tail_bound=1e7 ** (1 - sg) / (sg - 1)))
R['A_direct_product_check'] = chk

# ---------------------------------------------------------------- B. finite cutoff, mechanism (a)
def cutoff(sg, P):
    x = P ** (-sg); L = np.log(P)
    logZ = float(-np.sum(np.log1p(-x)))
    U = float(np.sum(L * x / (1 - x)))
    Var = float(np.sum(L * L * x / (1 - x) ** 2))
    return logZ, U, Var
B = []
sig_grid = [3, 2, 1.5, 1.25, 1.1, 1.05, 1.01, 1.0, 0.99, 0.95, 0.9, 0.8, 0.75, 0.7, 0.6, 0.55, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05]
for N in (46, 1229, 78498, len(PR)):
    P = PR[:N]
    for sg in sig_grid:
        logZ, U, Var = cutoff(sg, P)
        B.append(dict(N=N, p_N=int(P[-1]), sigma=sg, NP=logZ, P_page=logZ / N, U=U, VarE=Var, Cv=sg * sg * Var,
                      S=logZ + sg * U, marginal_pressure_last_mode=float(-math.log1p(-P[-1] ** (-sg)))))
R['B_cutoff'] = B

# ---------------------------------------------------------------- C. continuation on the real axis
C = []
for s in ['0.99', '0.95', '0.9', '0.8', '0.75', '0.7', '0.6', '0.55', '0.5', '0.4', '0.3', '0.2', '0.1', '0.05', '-0.5', '-1', '-1.9', '-1.99']:
    sg = mp.mpf(s)
    z = mp.zeta(sg); z1 = mp.zeta(sg, derivative=1); z2 = mp.zeta(sg, derivative=2)
    Phi = mp.log(abs(z)); U = -z1 / z; Var = z2 / z - (z1 / z) ** 2
    C.append(dict(sigma=s, zeta=ns(z, 15), Phi=ns(Phi, 20), U=ns(U, 15), VarE=ns(Var, 15), Cv=ns(sg * sg * Var, 15),
                  S=ns(Phi + sg * U, 15)))
R['C_real_axis_continuation'] = C

# ---------------------------------------------------------------- D/H. lines at fixed height; cavitation at zeros
zeros = [mp.zetazero(n) for n in range(1, 11)]
H = []
for n, rho in enumerate(zeros, 1):
    d1 = mp.zeta(rho, derivative=1)
    H.append(dict(n=n, gamma=ns(rho.imag, 20), abs_zeta_prime=ns(abs(d1), 15), log_abs_zeta_prime=ns(mp.log(abs(d1)), 15)))
R['H_zeros'] = H
g1 = zeros[0].imag
D = []
for label, x in (('x = gamma_1', g1), ('x = gamma_1 + 0.3', g1 + mp.mpf('0.3')), ('x = 20', mp.mpf(20))):
    rows = []
    for s in ['1.5', '1.1', '1', '0.9', '0.75', '0.6', '0.55', '0.51', '0.501', '0.5001', '0.49', '0.4', '0.25', '0.1']:
        sg = mp.mpf(s); ss = mp.mpc(sg, x)
        z = mp.zeta(ss); z1 = mp.zeta(ss, derivative=1); z2 = mp.zeta(ss, derivative=2)
        Phi = mp.log(abs(z)); U = -mp.re(z1 / z); Var = mp.re(z2 / z - (z1 / z) ** 2)
        row = dict(sigma=s, Phi=ns(Phi, 12), U=ns(U, 12), VarE=ns(Var, 12), Cv=ns(sg * sg * Var, 12))
        if label == 'x = gamma_1':
            d = sg - mp.mpf('0.5')
            row['Phi_minus_log_abs_delta'] = ns(Phi - mp.log(abs(d)), 12)
            row['VarE_times_delta2'] = ns(Var * d * d, 12)
        rows.append(row)
    D.append(dict(line=label, x=ns(x, 20), rows=rows))
R['D_lines'] = D

# ---------------------------------------------------------------- G. compressibility proxy continued
# Var(Omega) = sum_p x/(1-x)^2 = sum_{k>=1} k P(k sigma), P = prime zeta = sum_m mu(m)/m log zeta(m s).
def mobius(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    return -r if n > 1 else r
MU = [0] + [mobius(m) for m in range(1, 400)]
def rePz(sg):  # real part of prime zeta for real sg > 0, sg != 1/m
    tot = mp.mpf(0)
    for m in range(1, 400):
        if MU[m] == 0: continue
        if m * sg > 60: break
        tot += mp.mpf(MU[m]) / m * mp.log(abs(mp.zeta(m * sg)))
    return tot
def reVarOmega(sg):
    tot = mp.mpf(0)
    for k in range(1, 400):
        if k * sg > 60: break
        tot += k * rePz(k * sg)
    return tot
G = []
for s in ['2', '1.5', '1.1', '1.01', '0.99', '0.9', '0.8', '0.75', '0.7', '0.65', '0.6', '0.55', '0.52', '0.51']:
    sg = mp.mpf(s)
    G.append(dict(sigma=s, Re_prime_zeta=ns(rePz(sg), 12), Re_VarOmega=ns(reVarOmega(sg), 12)))
root_P = mp.findroot(rePz, (mp.mpf('0.6'), mp.mpf('0.95')), solver='bisect', tol=1e-14, verify=False)
vV = [reVarOmega(mp.mpf(k) / 100) for k in range(51, 100)]
root_V = 'none: Re Var(Omega) > 0 on [0.51, 0.99], minimum %s' % ns(min(vV), 8) if min(vV) > 0 else 'sign change present'
def _varE_real(sg):
    z = mp.zeta(sg); z1 = mp.zeta(sg, derivative=1); z2 = mp.zeta(sg, derivative=2); return z2 / z - (z1 / z) ** 2
R['C_real_axis_convexity_lost_at_sigma'] = ns(mp.findroot(_varE_real, (mp.mpf('-0.5'), mp.mpf('0.05')), solver='bisect', tol=1e-20, verify=False), 15)
R['G_compressibility_proxy'] = dict(rows=G, zero_of_Re_prime_zeta=ns(root_P, 15), zero_of_Re_VarOmega=root_V,
    note='for 1/2 < sigma < 1 the continued prime zeta has imaginary part +-pi (log of a negative number): not a variance')

# cutoff version of the same proxy stays positive
R['G_cutoff_proxy_N46'] = [dict(sigma=sg, VarOmega=float(np.sum(PR[:46] ** (-sg) / (1 - PR[:46] ** (-sg)) ** 2))) for sg in (2, 1, 0.75, 0.5)]

# ---------------------------------------------------------------- E. mean over heights (window [T0, T])
ctx.prec = 64
def chi_logabs(sg, t):
    s = mp.mpc(sg, t)
    return float(mp.log(abs(2 ** s * mp.pi ** (s - 1) * mp.sin(mp.pi * s / 2) * mp.gamma(1 - s))))
E = []
T0 = 10.0
for T in (500.0, 2000.0):
    dx = 0.004
    xs = np.arange(T0 + dx / 2, T, dx)
    NT = int(mp.nzeros(T))
    lat = 2 * math.pi * NT / (T - T0)
    for sg in (2.0, 1.5, 1.0, 0.9, 0.75, 0.6, 0.55, 0.5, 0.45, 0.4, 0.25, 0.1, 0.0):
        acc = 0.0; acc2 = 0.0
        for x in xs:
            v = float(acb(sg, float(x)).zeta().abs_lower().log())
            acc += v; acc2 += v * v
        mean = acc / len(xs); var = acc2 / len(xs) - mean * mean
        pred = max(0.0, 0.5 - sg) * lat
        E.append(dict(T0=T0, T=T, dx=dx, sigma=sg, mean_Phi=mean, variance_Phi=var, zeros_below_T=NT,
                      predicted_max0_half_minus_sigma_times_2piN_over_T=pred, residual_times_window=(mean - pred) * (T - T0)))
    print('E done', T, time.strftime('%X'), flush=True)
R['E_height_mean'] = E
R['E_note'] = ('Littlewood lemma: int_{T0}^{T} log|zeta(sigma+ix)| dx = 2 pi int_sigma^inf N(u; T0, T) du + O(log T). '
               'All zeros below 3e12 are on the line, so the integral of N is (1/2 - sigma)_+ N(T) for these windows.')

# ---------------------------------------------------------------- F. stability map: sign of Re (log zeta)''(sigma + i x)
def d2(sg, x):
    c = acb_series([acb(sg, x), 1], prec=3).zeta()
    c0, c1, c2 = c[0], c[1], c[2]
    r = c1 / c0
    return float((2 * c2 / c0 - r * r).real.mid())
sg_ax = np.round(np.arange(0.0, 2.0001, 0.02), 4)
x_ax = np.round(np.arange(0.0, 60.0001, 0.05), 4)
M = np.zeros((len(x_ax), len(sg_ax)))
PHI = np.zeros_like(M)
for i, x in enumerate(x_ax):
    for j, sg in enumerate(sg_ax):
        if abs(sg - 1) < 1e-9 and abs(x) < 1e-9:
            M[i, j] = np.nan; PHI[i, j] = np.nan; continue
        M[i, j] = d2(float(sg), float(x))
        PHI[i, j] = float(acb(float(sg), float(x)).zeta().abs_lower().log()) if True else 0
np.savez_compressed(os.path.join(OUT, 'stability_map.npz'), sigma=sg_ax, x=x_ax, d2=M, phi=PHI)
print('F map done', time.strftime('%X'), flush=True)
frac = []
xs = np.arange(10.0 + 0.01, 1000.0, 0.02)
for sg in (3.0, 2.0, 1.5, 1.2, 1.0, 0.9, 0.75, 0.6, 0.5, 0.4, 0.25):
    vals = np.array([d2(sg, float(x)) for x in xs])
    frac.append(dict(sigma=sg, window='[10,1000]', fraction_of_heights_with_Cv_positive=float(np.mean(vals > 0)),
                     mean_VarE=float(np.mean(vals)), rms_VarE=float(np.sqrt(np.mean(vals ** 2)))))
R['F_fraction_stable'] = frac
# large sigma law: Re(log zeta)'' ~ (log 2)^2 2^-sigma cos(x log 2)
R['F_note'] = 'For sigma > 1: Re (log zeta)\'\'(sigma+ix) = sum Lambda(n) log n n^-sigma cos(x log n); zero mean over x.'

json.dump(R, open(os.path.join(OUT, 'eos_zeta.json'), 'w'), indent=1)
print('written')
