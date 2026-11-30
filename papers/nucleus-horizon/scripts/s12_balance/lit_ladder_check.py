"""Perfect-ladder facts (i)-(iv) and the shifted-ladder statement, mpmath 40 digits."""
from mpmath import mp, mpf, zeta, pi, quad, nstr, floor, bernpoly, nsum, cos, inf
mp.dps = 40
print('zeta(-1)             ', nstr(zeta(-1), 35), ' +1/12 residual', nstr(zeta(-1) + mpf(1)/12, 3))
print('zeta(2)/(2 pi^2)     ', nstr(zeta(2)/(2*pi**2), 35), ' -1/12 residual', nstr(zeta(2)/(2*pi**2) - mpf(1)/12, 3))
print('int_0^1 (1/2-x)^2    ', nstr(quad(lambda x: (mpf(1)/2 - x)**2, [0, 1]), 35))
saw = lambda y: mpf(1)/2 - (y - floor(y))
for al in ['0.1', '0.25', '0.5', '0.8', '1']:
    al = mpf(al)
    hz = zeta(-1, al)
    b2 = bernpoly(2, al)
    # autocorrelation of the sawtooth at lag al: integrate piecewise
    fr = al - floor(al)
    brk = sorted(set([mpf(0), 1 - fr, mpf(1)]))
    C = quad(lambda y: saw(y)*saw(y + al), brk)
    four = nsum(lambda k: cos(2*pi*k*al)/(2*pi**2*k**2), [1, inf]) if al != 1 else zeta(2)/(2*pi**2)
    print('alpha', nstr(al, 4), ' zeta(-1,alpha)', nstr(hz, 25), ' -B2/2', nstr(-b2/2, 25), ' autocorr', nstr(C, 25), ' Fourier sum', nstr(four, 25),
          ' zeta_H + autocorr =', nstr(hz + C, 3))
