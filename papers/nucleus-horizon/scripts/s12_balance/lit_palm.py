"""Two-point (Palm) vacuum energy of the rail zeros against the mean-square counting fluctuation.
Data: ../data/spectra/bridge_a{a}_{hi,lo}.npz (unfolded positions xA, xB = theta_a(t)/pi at the zeros of A_a, B_a).
Claim tested (general identity for unit-density point sets):
  mean over points y_j of set Y of  [ sum_{x_n in X, x_n > y_j} f(x_n - y_j)  -  int_0^inf f ]  ->  - < F_X F_Y >   (eps -> 0),
  f(r) = r exp(-eps r)  (heat kernel)  or  r exp(-(eps r)^2);  F_X(u) = N_X(u) - u - mean.
X = Y gives  - <F^2>  (minus the 'jitter energy')."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json, math, numpy as np
D = '../data/spectra/'
def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].astype(float)
P = primes_upto(2*10**7)
def sigma2(a):
    """(1/(2 pi^2)) sum_{p,r} r^-2 p^(-r(1+2a)); primes to 2e7 plus tail int x^(-(1+2a))/log x dx"""
    e = 1 + 2*a; tot = 0.0
    for r in range(1, 60):
        tot += float(np.sum(P**(-r*e)))/r**2
    X = 2e7
    from scipy.integrate import quad
    tail = quad(lambda y: math.exp(-2*a*y)/y, math.log(X), np.inf)[0]   # int_X^inf x^(-e) dx/log x, x = e^y
    return (tot + tail)/(2*math.pi**2), tail/(2*math.pi**2)
def fluct(x, lo, hi):
    """exact mean and mean square of F(u) = N(u) - u on [lo, hi] (N counts points <= u, offset irrelevant after centring)"""
    pts = x[(x > lo) & (x < hi)]
    edges = np.concatenate([[lo], pts, [hi]])
    c = np.arange(len(edges) - 1, dtype=float)       # N on each cell (relative)
    a_, b_ = edges[:-1], edges[1:]
    I1 = np.sum(c*(b_ - a_) - (b_**2 - a_**2)/2)
    m = I1/(hi - lo)
    I2 = np.sum(((b_ - (c - m))**3 - (a_ - (c - m))**3)/3)
    return m, I2/(hi - lo), pts
def cross(x, y, lo, hi):
    """exact <F_X F_Y> (both centred) on [lo, hi]"""
    mx, _, px = fluct(x, lo, hi); my, _, py = fluct(y, lo, hi)
    ev = np.concatenate([px, py]); kind = np.concatenate([np.zeros(len(px)), np.ones(len(py))])
    o = np.argsort(ev); ev = ev[o]; kind = kind[o]
    edges = np.concatenate([[lo], ev, [hi]])
    cx = np.concatenate([[0], np.cumsum(kind == 0)]).astype(float) - mx
    cy = np.concatenate([[0], np.cumsum(kind == 1)]).astype(float) - my
    a_, b_ = edges[:-1], edges[1:]
    # int (cx - u)(cy - u) du
    I = np.sum(cx*cy*(b_ - a_) - (cx + cy)*(b_**2 - a_**2)/2 + (b_**3 - a_**3)/3)
    return I/(hi - lo)
def palm(x, y, eps, kind, lo, hi):
    """mean over y_j in [lo, hi - R] of sum_{x_n > y_j} f(x_n - y_j) - int f"""
    R = (40.0/eps) if kind == 'heat' else (6.5/eps)
    ys = y[(y >= lo) & (y <= hi - R)]
    xs = x[(x >= lo)]
    i0 = np.searchsorted(xs, ys, side='right')        # first x strictly greater than y_j
    tot = np.zeros(len(ys)); m = 0
    while True:
        idx = i0 + m
        ok = idx < len(xs)
        r = np.where(ok, xs[np.minimum(idx, len(xs) - 1)] - ys, np.inf)
        if np.all(r > R): break
        w = np.exp(-eps*r) if kind == 'heat' else np.exp(-(eps*r)**2)
        tot += np.where(r <= R, r*w, 0.0); m += 1
    sub = 1/eps**2 if kind == 'heat' else 1/(2*eps**2)
    v = tot - sub
    return float(v.mean()), float(v.std(ddof=1)/math.sqrt(len(v))), len(ys)
out = {}
for win in ['hi', 'lo']:
    for astr in ['0.1', '0.5', '1', '2']:
        z = np.load(_P(D + 'bridge_a%s_%s.npz' % (astr, win))); a = float(astr)
        xA, xB = z['xA'], z['xB']
        if win == 'lo':
            cut = xA[np.searchsorted(z['zA'], 5000.0)]
            xA = xA[xA >= cut]; xB = xB[xB >= cut]
        sh = math.floor(min(xA[0], xB[0])); xA = xA - sh; xB = xB - sh      # shift: avoids cancellation in the cubic terms
        lo = max(xA[0], xB[0]) + 1e-9; hi = min(xA[-1], xB[-1]) - 1e-9
        mA, vA, _ = fluct(xA, lo, hi); mB, vB, _ = fluct(xB, lo, hi); cAB = cross(xA, xB, lo, hi)
        s2, tail = sigma2(a)
        row = dict(n_A=int(len(xA)), window=[float(lo), float(hi)], mean_square_F_A=vA, mean_square_F_B=vB, cross_FA_FB=cAB,
                   prime_sum_sigma2=s2, prime_tail_beyond_2e7=tail, predicted_1_12_plus_sigma2=1/12 + s2, predicted_cross_sigma2_minus_1_24=s2 - 1/24)
        for kind, epss in [('heat', [0.08, 0.04, 0.02]), ('gauss', [0.02, 0.01, 0.005])]:
            for eps in epss:
                row['palm_AA_%s_%g' % (kind, eps)] = palm(xA, xA, eps, kind, lo, hi)
                row['palm_BB_%s_%g' % (kind, eps)] = palm(xB, xB, eps, kind, lo, hi)
                row['palm_A_from_B_%s_%g' % (kind, eps)] = palm(xA, xB, eps, kind, lo, hi)
        out['%s a=%s' % (win, astr)] = row
        print(win, astr, json.dumps(row)); sys.stdout.flush()
# control: perfect ladder and an i.i.d.-jittered ladder (same code path)
rng = np.random.default_rng(1)
x0 = np.arange(20000) + 0.5
for name, x in [('perfect', x0), ('iid jitter sd 0.1', x0 + 0.1*rng.standard_normal(len(x0)))]:
    lo, hi = x[0] + 1e-9, x[-1] - 1e-9
    m, v, _ = fluct(np.sort(x), lo, hi)
    row = dict(mean_square_F=v, palm_heat_0_02=palm(np.sort(x), np.sort(x), 0.02, 'heat', lo, hi), palm_gauss_0_005=palm(np.sort(x), np.sort(x), 0.005, 'gauss', lo, hi))
    out['control ' + name] = row; print(name, row)
json.dump(out, open(_P('lit_palm.json'), 'w'), indent=1)
