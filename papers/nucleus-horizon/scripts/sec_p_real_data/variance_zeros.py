"""Finite-height variance of the time delay tau_a for a < 1/2, measured on tables of zeros.

Usage:  python variance_zeros.py <zeros6 or zeros6.gz> [<zeros3>]

zeros6: A. M. Odlyzko's table of the first 2,001,052 zeros (one ordinate per line),
        https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ (not stored; 14 MB compressed).
zeros3: the block of 10^4 zeros after zero number 10^12 (stored: data/s05_nucleus/odlyzko/zeros3).
Output: data/sec_p_real_data/variance_zeros.json and the table on standard output.

Measured:  (1/T) int_A^B (tau_a(t) - L(t))^2 dt,  tau_a(t) = sum_gamma 2a/((t-gamma)^2+a^2),  L = log(t/2 pi),
from pair sums (no grid):  int ell_a(t-g) ell_a(t-g') dt = 8 pi a/((g-g')^2+4a^2) over the full line; pairs to
separation R, smooth density L/2pi beyond; cross term (1/T) sum 2 pi L(gamma).
(the pair sums use full-line integrals; the edge and tail terms limit the absolute accuracy to about 5e-5).
Compared with
  old   = 4V(a) - <exp(-2aL)>/(2a^2)                                   (earlier versions of the paper)
  new   = 4V(a) + 2 <exp(-2aL)> zeta(1-2a) zeta(1+2a) A(2a)            (Conrey-Snaith, from the ratios conjecture)
  class = (1 - <exp(-2aL)>)/(2a^2)                                     (sine-kernel points, no primes)
with A(e) = prod_p (1-p^(-1-e))(1-2/p+p^(-1-e))/(1-1/p)^2 = prod_p [1-(1-p^-e)^2/(p-1)^2] and
4V(a) = 2 sum Lambda(n)^2 n^(-1-2a) = 2 sum_K c(K) (log zeta)''(K(1+2a)), c(K) = prod_{p|K} (1-p).
For a >= 1/2 the last term is below 2e-5 and the row tests the pipeline against 4V(a) (a theorem there).
Nothing here tests the Riemann Hypothesis; all zeros used are in the numerically verified range.
"""
import sys, os, gzip, json, re
import numpy as np, mpmath as mp

mp.mp.dps = 30
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'data', 'sec_p_real_data')
AS = (0.05, 0.1, 0.25, 0.5, 1.0)        # the comparison of the formulas concerns a < 1/2; a = 1/2, 1 are identity rows

def sieve(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

PR = sieve(20_000_000).astype(float)

def fourV(a):
    """4V(a) by the identity sum Lambda^2 n^-s = sum_K c(K) g(Ks), g = (log zeta)''; and by the direct sum."""
    s = mp.mpf(1) + 2 * mp.mpf(a)
    g = lambda z: mp.diff(lambda w: mp.log(mp.zeta(w)), z, 2)
    tot = mp.mpf(0)
    for K in range(1, 120):
        c = 1
        for p in (int(q) for q in PR[:40]):
            if K % p == 0: c *= (1 - p)
        tot += c * g(K * s)
    x = PR ** (-1 - 2 * a)
    direct = float(np.sum(np.log(PR) ** 2 * x / (1 - x)))
    N = PR[-1]
    direct += N ** (-2 * a) * (np.log(N) / (2 * a) + 1 / (4 * a * a))      # prime number theorem tail
    return float(2 * tot), 2 * direct

def coef(a):
    """returns 2 zeta(1-2a) zeta(1+2a) A(2a) (negative), and the two forms of A"""
    e = 2 * a
    A1 = float(np.exp(np.sum(np.log1p(-(1 - PR ** -e) ** 2 / (PR - 1) ** 2))))
    A2 = float(np.exp(np.sum(np.log1p(-PR ** (-1 - e)) + np.log1p(-2 / PR + PR ** (-1 - e)) - 2 * np.log1p(-1 / PR))))
    return 2 * float(mp.zeta(1 - e) * mp.zeta(1 + e)) * A1, A1, A2

Lf = lambda t: np.log(t / (2 * np.pi))

def mean_exp(a, lo, hi, off=0.0):
    """window average of (t/2pi)^(-2a) on [lo,hi] (+off), by Gauss-Legendre (analytic integrand)"""
    x, w = np.polynomial.legendre.leggauss(40)
    t = off + lo + (hi - lo) * (x + 1) / 2
    return float(np.sum(w * np.exp(-2 * a * Lf(t))) / 2)

def mean_L2(lo, hi, off=0.0):
    x, w = np.polynomial.legendre.leggauss(40)
    t = off + lo + (hi - lo) * (x + 1) / 2
    return float(np.sum(w * Lf(t) ** 2) / 2)

def measure(g, off, i0, i1, margin, R, nblock):
    """zeros g (ordinate = off + g); window = [g[i0]+margin, g[i1]-margin]; returns per-a results"""
    lo, hi = g[i0] + margin, g[i1] - margin
    edges = np.linspace(lo, hi, nblock + 1)
    jA, jB = np.searchsorted(g, lo), np.searchsorted(g, hi)
    gw = g[jA:jB]; Lw = Lf(off + gw)
    blk = np.minimum(np.searchsorted(edges, gw, side='right') - 1, nblock - 1)
    dens = Lw.max() / (2 * np.pi)
    K = min(int(R * dens * 1.25) + 20, jA, len(g) - jB)
    acc = {a: np.zeros(nblock) for a in AS}
    for k in range(1, K + 1):
        for d in (g[jA + k:jB + k] - gw, gw - g[jA - k:jB - k]):
            m = d <= R
            for a in AS:
                acc[a] += np.bincount(blk[m], weights=8 * np.pi * a / (d[m] ** 2 + 4 * a * a), minlength=nblock)
    assert K == len(g) - jB or (g[jA + K:jB + K] - gw).min() > R, 'K too small'
    assert g[jA] - g[jA - K] > R and g[jB - 1 + K] - g[jB - 1] > R, 'margin too small for R'
    res = {}
    Tb = np.diff(edges); nb = np.bincount(blk, minlength=nblock)
    sumL = np.bincount(blk, weights=Lw, minlength=nblock)
    for a in AS:
        tail = sumL / (2 * np.pi) * 2 * 8 * np.pi * a * (np.pi / 2 - np.arctan(R / (2 * a))) / (2 * a)
        m2 = (acc[a] + nb * 2 * np.pi / a + tail) / Tb
        cross = 2 * np.pi * sumL / Tb
        L2 = np.array([mean_L2(edges[j], edges[j + 1], off) for j in range(nblock)])
        var_b = m2 - 2 * cross + L2
        ex_b = np.array([mean_exp(a, edges[j], edges[j + 1], off) for j in range(nblock)])
        V4, V4d = fourV(a); c, A1, A2 = coef(a)
        var = float(np.sum(var_b * Tb) / np.sum(Tb)); ex = mean_exp(a, lo, hi, off)
        old, new, cls = V4 - ex / (2 * a * a), V4 + ex * c, (1 - ex) / (2 * a * a)
        r_new = var_b - (V4 + ex_b * c)                       # block residuals against the corrected formula
        err = float(np.std(r_new, ddof=1) / np.sqrt(nblock))  # drift-removed error of the mean
        res[a] = dict(a=a, window=[off + lo, off + hi], zeros=int(len(gw)), L_range=[float(Lf(off + lo)), float(Lf(off + hi))],
                      fourV=V4, fourV_direct_sum=V4d, mean_exp=ex, coef_new=c, coef_old=-1 / (2 * a * a), A=A1, A_conrey_snaith_form=A2,
                      measured=var, err_blocks=err, old=old, new=new, class_only=cls,
                      old_rel=old / var - 1, new_rel=new / var - 1, old_in_err=(old - var) / err, new_in_err=(new - var) / err)
    return res

def load_text(path):
    op = gzip.open if path.endswith('.gz') else open
    xs = []
    for line in op(path, 'rt'):
        s = line.strip()
        if re.fullmatch(r'\d+\.\d+', s): xs.append(float(s))
    return np.array(xs)

if __name__ == '__main__':
    out = {}
    g = load_text(sys.argv[1]); assert len(g) >= 2_000_000 and np.all(np.diff(g) > 0)
    # zeros 1,000,001 .. 2,000,000 (the window of the test) and two lower windows of the same table
    for name, i0, i1 in (('zeros 1,000,001-2,000,000', 1_000_000, 1_999_999), ('zeros 200,001-400,000', 200_000, 399_999),
                         ('zeros 50,001-100,000', 50_000, 99_999)):
        out[name] = measure(g, 0.0, i0, i1, 60.0, 400.0, 20)
    if len(sys.argv) > 2:
        x = load_text(sys.argv[2]); assert len(x) == 10000
        out['zeros 10^12+1 .. 10^12+10^4'] = measure(x, 267653395647.0, 0, 9999, 160.0, 150.0, 10)
    print('%-28s %5s %12s %10s %12s %12s %10s %10s %8s %8s' % ('window', 'a', 'measured', 'err', 'old', 'new', 'old rel', 'new rel', 'old/err', 'new/err'))
    for name, r in out.items():
        for a in AS:
            q = r[a]
            print('%-28s %5.2f %12.6f %10.6f %12.6f %12.6f %+10.2e %+10.2e %+8.1f %+8.1f' % (name, a, q['measured'], q['err_blocks'], q['old'], q['new'], q['old_rel'], q['new_rel'], q['old_in_err'], q['new_in_err']))
    q = out['zeros 1,000,001-2,000,000']
    for a in AS:
        print('a=%.2f 4V=%.6f (direct sum %.6f)  <exp(-2aL)>=%.8f  coefficient new %.5f old %.5f  A=%.10f (other form %.10f)' % (
            a, q[a]['fourV'], q[a]['fourV_direct_sum'], q[a]['mean_exp'], q[a]['coef_new'], q[a]['coef_old'], q[a]['A'], q[a]['A_conrey_snaith_form']))
    os.makedirs(OUT, exist_ok=True)
    json.dump({k: {str(a): v for a, v in r.items()} for k, r in out.items()}, open(os.path.join(OUT, 'variance_zeros.json'), 'w'), indent=1)
