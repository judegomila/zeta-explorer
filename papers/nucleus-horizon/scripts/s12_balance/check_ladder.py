"""Perfect, shifted and displaced ladders: checks of THEORY.md sections 1-2 (mpmath, 40 digits)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from mpmath import mp, mpf, zeta, pi, quad, sin, cos, sqrt, exp, nsum, inf, bernpoly, frac, floor, richardson, polylog, mpc, im, re, lerchphi
mp.dps = 40
out = {}
# (i)-(iv)
out['zeta(-1)'] = str(zeta(-1)); out['zeta(2)/(2 pi^2)'] = str(zeta(2)/(2*pi**2))
out['mean square of 1/2-{x}'] = str(quad(lambda x: (mpf(1)/2 - x)**2, [0, 1]))
out['sum (i)+(ii)'] = str(zeta(-1) + quad(lambda x: (mpf(1)/2 - x)**2, [0, 1]))
# shifted
rows = []
for al in [mpf(1)/10, mpf(1)/4, mpf(1)/2, mpf(3)/4, mpf(1)]:
    hz = zeta(-1, al)
    C = quad(lambda x: (frac(x) - mpf(1)/2)*(frac(x + al) - mpf(1)/2), [0, 1 - al, 1]) if al < 1 else quad(lambda x: (x - mpf(1)/2)**2, [0, 1])
    four = re(polylog(2, exp(2j*pi*al)))/(2*pi**2)
    rows.append(dict(alpha=str(al), hurwitz=str(hz), minus_B2_half=str(-bernpoly(2, al)/2), autocorr=str(C), fourier=str(four), sum=str(hz + C)))
out['shifted'] = rows
# displaced ladder x_n = n + alpha + delta_n, n >= 0, delta_n = c1 sin(w1 n + p1) + c2 cos(w2 n), w1 = 0.7, w2 = sqrt 3 (sqrt 2 gives the small divisor 2 w1 - w2 = -0.014 and a slow eps-extrapolation)
al = mpf(3)/10; c1 = mpf(1)/5; w1 = mpf(7)/10; p1 = mpf(2)/5; c2 = mpf(1)/10; w2 = sqrt(3)
def delta(n): return c1*sin(w1*n + p1) + c2*cos(w2*n)
v = (c1**2 + c2**2)/2
A = c1*im(exp(1j*p1)/(1 - exp(1j*w1))) + c2*re(1/(1 - exp(1j*w2)))       # Abel sum of delta_n, n >= 0
pred = -bernpoly(2, al)/2 + A - v/2
# heat kernel: sum x e^(-eps x) - 1/eps^2, exact resummation by geometric series is not available for the nonlinear dependence,
# so sum directly in double-double style with mp at 30 digits and extrapolate in eps.
def heat(eps):
    N = int(80/eps); s = mpf(0)
    for n in range(N):
        x = n + al + delta(n); s += x*exp(-eps*x)
    return s - 1/eps**2
mp.dps = 30
eps_list = [mpf(1)/2**k for k in range(3, 11)]
vals = [heat(e) for e in eps_list]
# Neville extrapolation to eps = 0 (polynomial in eps)
def neville(xs, ys):
    n = len(xs); P = list(ys)
    for k in range(1, n):
        for i in range(n - k):
            P[i] = (xs[i+k]*P[i] - xs[i]*P[i+1])/(xs[i+k] - xs[i])
    return P[0]
ext = neville(eps_list, vals)
ext2 = neville(eps_list[1:], vals[1:])
out['displaced'] = dict(alpha=str(al), v=str(v), abel_sum_delta=str(A), predicted=str(pred), heat_values=[str(x) for x in vals],
                        extrapolated=str(ext), extrapolated_drop_first=str(ext2), diff=str(ext - pred), lattice_only=str(-bernpoly(2, al)/2))
# zeta regularisation of the same ladder: Z(s) = sum x_n^(-s), continued by subtracting the expansion to third order
# Z(s) = zeta(s,al) - s D1(s+1) + s(s+1)/2 D2(s+2) - s(s+1)(s+2)/6 D3(s+3) + R(s), R convergent near s = -1
mp.dps = 30
def Dk(w, k):
    """sum_n delta_n^k (n+al)^(-w) through Lerch transcendents (delta^k is a trigonometric polynomial)"""
    # delta = sum_j a_j e^(i th_j n): four exponentials
    terms = [(c1*exp(1j*p1)/(2j), w1), (-c1*exp(-1j*p1)/(2j), -w1), (c2/2, w2), (c2/2, -w2)]
    from itertools import product
    tot = mpc(0)
    for combo in product(terms, repeat=k):
        amp = mpf(1); th = mpf(0)
        for a_, t_ in combo: amp = amp*a_; th += t_
        if abs(th) < mpf(10)**-20: tot += amp*zeta(w, al)
        else: tot += amp*lerchphi(exp(1j*th), w, al)
    return tot.real
def Zdirect(s, N=20000):
    """remainder R(s) = sum_n [x_n^(-s) - Taylor to 3rd order], converges like n^(-s-4)"""
    tot = mpf(0)
    for n in range(N):
        b = n + al; d = delta(n)
        tot += (b + d)**(-s) - (b**(-s) - s*d*b**(-s-1) + s*(s+1)/2*d*d*b**(-s-2) - s*(s+1)*(s+2)/6*d**3*b**(-s-3))
    return tot
rows = []
for s in [mpf(-1) + mpf(1)/1000, mpf(-1) - mpf(1)/1000]:
    Z = zeta(s, al) - s*Dk(s+1, 1) + s*(s+1)/2*Dk(s+2, 2) - s*(s+1)*(s+2)/6*Dk(s+3, 3) + Zdirect(s)
    rows.append((str(s), str(Z)))
Zm1 = (mpf(rows[0][1]) + mpf(rows[1][1]))/2
out['displaced_zeta'] = dict(values_at_s=rows, mean=str(Zm1), predicted=str(pred), diff=str(Zm1 - pred),
                             D1_at_0=str(Dk(mpf(10)**-12, 1)), abel=str(A))
json.dump(out, open(_P('out/check_ladder.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
