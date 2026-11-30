#!/usr/bin/env python
"""Statistics of the time delay tau_a(t) on the computed windows: mean, relative fluctuation, comparison with the
prime sum V(a) = (1/2) sum Lambda(n)^2 n^(-1-2a), autocorrelation and its half width, window average of S_a."""
import json, math, os, glob
import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data', 's13_heavy')
NMAX = 20_000_000
# von Mangoldt values up to NMAX
sieve = np.ones(NMAX + 1, dtype=bool); sieve[:2] = False
for p in range(2, int(NMAX ** 0.5) + 1):
    if sieve[p]: sieve[p * p::p] = False
primes = np.nonzero(sieve)[0]
ns, lam = [primes.astype(np.float64)], [np.log(primes)]
for p in primes[primes <= int(NMAX ** 0.5)]:
    q = p * p
    while q <= NMAX:
        ns.append(np.array([float(q)])); lam.append(np.array([math.log(p)])); q *= p
ns = np.concatenate(ns); lam = np.concatenate(lam); o = np.argsort(ns); ns = ns[o]; lam = lam[o]; logn = np.log(ns)


def V(a):
    s = 1 + 2 * a
    head = 0.5 * np.sum(lam ** 2 * ns ** (-s))
    tail = 0.5 * NMAX ** (1 - s) * (math.log(NMAX) / (s - 1) + 1 / (s - 1) ** 2)  # prime number theorem tail
    return head + tail, tail


def acf_pred(a, deltas, X=None):
    """normalised autocorrelation predicted by the diagonal prime sum (n <= X if given)"""
    m = slice(None) if X is None else (ns <= X)
    w = lam[m] ** 2 * ns[m] ** (-1 - 2 * a)
    return np.array([np.sum(w * np.cos(d * logn[m])) for d in deltas]) / np.sum(w)


def hwhm(d, c):
    i = np.argmax(c < 0.5)
    return d[i - 1] + (c[i - 1] - 0.5) / (c[i - 1] - c[i]) * (d[i] - d[i - 1])


def first_zero(d, c):
    i = np.argmax(c < 0)
    return d[i - 1] + c[i - 1] / (c[i - 1] - c[i]) * (d[i] - d[i - 1]) if c[i] < 0 else float('nan')


def load(tag):
    fs = sorted(glob.glob(os.path.join(DATA, f'td_{tag}*.npz')))
    zs = [np.load(f) for f in fs]
    if len(zs) == 1:
        z = zs[0]; return z['t'], z['a'], z['smooth'], z['fin']
    # two adjacent halves sharing the boundary point
    t = np.concatenate([zs[0]['t'], zs[1]['t'][1:]])
    sm = np.concatenate([zs[0]['smooth'], zs[1]['smooth'][:, 1:]], axis=1)
    fi = np.concatenate([zs[0]['fin'], zs[1]['fin'][:, 1:]], axis=1)
    return t, zs[0]['a'], sm, fi


out = dict(V={}, windows=[])
for a in (0.25, 0.5, 1.0):
    v, tail = V(a)
    out['V'][str(a)] = dict(V=v, tail_estimate=tail, fourV=4 * v, gue_equal_width_value=1 / (2 * a * a))
    print(f'V({a}) = {v:.6f} (tail {tail:.2e});  4V = {4*v:.5f};  1/(2a^2) = {1/(2*a*a):.5f}')

hdr = ('t0       a     W     kappa  mean(tau)  L=log(tm/2pi) mean(smooth)  sd(tau)  sd/mean   2sqrtV/mean  trunc-pred  '
       'GUE 1/(sqrt2 pi kappa)  min(tau)/mean  HWHM  HWHM_pred  zero  zero_pred  |<S>|  (t/2pi)^-a')
print(hdr)
for tag in ['1e2', '1e4', '1e6', '1e8', '1e10', '1e12']:
    if not glob.glob(os.path.join(DATA, f'td_{tag}*.npz')):
        continue
    t, AS, sm, fi = load(tag)
    h = t[1] - t[0]; W = t[-1] - t[0]; tm = 0.5 * (t[0] + t[-1])
    for i, a in enumerate(AS):
        tau = sm[i] + fi[i]
        L = math.log(tm / (2 * math.pi)); kappa = a * L / math.pi
        mean = tau.mean(); f = fi[i] - fi[i].mean(); sd = f.std()
        v, _ = V(a)
        # truncated diagonal sum plus plateau term (heuristic): var = 2 sum_{n<=t/2pi} Lambda^2 n^(-1-2a) + (L/a)(t/2pi)^(-2a)
        X = tm / (2 * math.pi); m = ns <= X
        vtr = 2 * np.sum(lam[m] ** 2 * ns[m] ** (-1 - 2 * a)) + (L / a) * X ** (-2 * a)
        # autocorrelation by FFT (zero padded), lags up to 20
        n = len(f); F = np.fft.rfft(f, 2 * n); ac = np.fft.irfft(F * np.conj(F))[:n]
        ac = ac / (n - np.arange(n)); ac = ac / ac[0]
        kmax = min(int(20 / h), n // 4); d = h * np.arange(kmax + 1); c = ac[:kmax + 1]
        cp = acf_pred(a, d); cpt = acf_pred(a, d, X)
        # window average of S = exp(2 i phi), Hann weight, phi from the cubic-spline integral of tau/2
        phi = CubicSpline(t, tau / 2).antiderivative()(t)   # trapezoid phase errors of 6e-3 rad bias the tiny mean by 1 to 4 %
        wgt = np.hanning(n); Sbar = abs(np.sum(wgt * np.exp(2j * phi)) / np.sum(wgt))
        row = dict(t0=float(t[0]), a=float(a), W=float(W), step=float(h), kappa=kappa, mean_tau=float(mean), L=L,
                   mean_smooth=float(sm[i].mean()), sd_tau=float(sd), rel_fluct=float(sd / mean), pred_rel=2 * math.sqrt(v) / mean,
                   pred_rel_truncated=math.sqrt(vtr) / mean, var_measured=float(sd ** 2), var_pred_4V=4 * v, var_pred_truncated=float(vtr),
                   gue_rel=1 / (math.sqrt(2) * math.pi * kappa), min_tau=float(tau.min()), min_tau_over_mean=float(tau.min() / mean),
                   max_tau_over_mean=float(tau.max() / mean),
                   hwhm=float(hwhm(d, c)), hwhm_pred=float(hwhm(d, cp)), hwhm_pred_truncated=float(hwhm(d, cpt)),
                   zero=float(first_zero(d, c)), zero_pred=float(first_zero(d, cp)),
                   acf_at=[dict(delta=float(x), measured=float(c[int(round(x / h))]), predicted=float(cp[int(round(x / h))]))
                           for x in (0.25, 0.5, 1, 2, 4.53, 9.06, 18.13) if int(round(x / h)) <= kmax],
                   absSbar=float(Sbar), r_pred=float(X ** (-a)), T_optical=float(1 - X ** (-2 * a)))
        out['windows'].append(row)
        print(f'{tag:5s} {a:5.2f} {W:6.0f} {kappa:6.3f} {mean:9.4f} {L:9.4f} {sm[i].mean():9.4f} {sd:8.4f} {sd/mean:8.4f} '
              f'{2*math.sqrt(v)/mean:8.4f} {math.sqrt(vtr)/mean:8.4f} {row["gue_rel"]:8.4f} {tau.min()/mean:8.3f} '
              f'{row["hwhm"]:6.3f} {row["hwhm_pred"]:6.3f} {row["zero"]:6.3f} {row["zero_pred"]:6.3f} {Sbar:9.2e} {X**(-a):9.2e}')
json.dump(out, open(os.path.join(DATA, 'timedelay_stats.json'), 'w'), indent=1)
