"""Exact check of the two-point identity on periodic configurations (M points per period L = M, density 1):
   mean_j FP_{eps->0} [ sum_{x_n > x_j} (x_n - x_j) exp(-eps (x_n - x_j)) - 1/eps^2 ]  =  - < (N(x) - x - mean)^2 >
and of the lag version (origin at x_j - alpha):  = - < F(x) F(x + alpha) >.   mpmath, 130 digits, eps = 1e-25."""
from mpmath import mp, mpf, exp, nstr, floor
import random
mp.dps = 130
random.seed(7)
def run(M, alpha):
    L = mpf(M)
    xs = sorted(mpf(random.random())*L for _ in range(M))
    eps = mpf(10)**(-25); q = exp(-eps*L)
    def img(d):      # sum_{m>=0} (d + mL) exp(-eps (d + mL)),  d > 0
        return exp(-eps*d)*(d/(1 - q) + L*q/(1 - q)**2)
    tot = mpf(0)
    for xj in xs:
        o = xj - alpha
        for xn in xs:
            d = (xn - o) % L
            if d == 0: d = L
            tot += img(d)
    palm = tot/M - 1/eps**2
    # exact < F(x) F(x+alpha) >, F = N - x - mean, piecewise linear: integrate on the merged breakpoints
    pts = sorted(set([mpf(0), L] + xs + [((x - alpha) % L) for x in xs]))
    def N(x): return sum(1 for y in xs if y <= x)
    def Nw(x):        # N on the periodic extension
        k = floor(x/L); return k*M + N(x - k*L)
    # mean of F
    I1 = mpf(0)
    for a_, b_ in zip(pts[:-1], pts[1:]):
        mid = (a_ + b_)/2; I1 += (N(mid))*(b_ - a_) - (b_**2 - a_**2)/2
    m = I1/L
    I2 = mpf(0)
    for a_, b_ in zip(pts[:-1], pts[1:]):
        mid = (a_ + b_)/2
        c1 = N(mid) - m; c2 = Nw(mid + alpha) - alpha - m       # F(x) = c1 - x, F(x+alpha) = c2 - x
        I2 += c1*c2*(b_ - a_) - (c1 + c2)*(b_**2 - a_**2)/2 + (b_**3 - a_**3)/3
    C = I2/L
    return palm, C
for M, alpha in [(1, 0), (1, mpf(1)/2), (1, mpf(3)/10), (5, 0), (12, 0), (12, mpf(1)/2), (40, 0), (40, mpf('0.37'))]:
    palm, C = run(M, mpf(alpha))
    print('M', M, 'alpha', nstr(mpf(alpha), 4), ' palm FP', nstr(palm, 25), ' <F F_alpha>', nstr(C, 25), ' sum', nstr(palm + C, 3))
