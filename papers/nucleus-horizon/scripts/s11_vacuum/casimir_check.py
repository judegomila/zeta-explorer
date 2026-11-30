"""In-strip check of Z_0(s) = (sin(pi s/2)/pi) int_0^inf y^(-s) (xi'/xi)(1/2+y) dy at s = 3/2 against the direct sum over the
first 10^6 zero ordinates (file given as argument) plus the smooth tail, cut at a point T with N_smooth(T) = N."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import re as _re, json
from vlib import *
from mpmath import quad, nstr, sqrt, sin, findroot, fsum, siegeltheta
mp.dps = 40
s = mpf(3)/2
c1 = mpf(7)/4; c2 = mpf(1)/48
f = lambda y: lam(mpf(1)/2 + y)
remf = lambda y: f(y) - log(y/(2*pi))/2 - c1/y - c2/y**2
I0 = quad(lambda x: 2*x**(1 - 2*s)*f(x*x), [0, mpf(1)/2, sqrt(mpf(1)/2), mpf(9)/10, 1], method='gauss-legendre')
I1 = quad(lambda y: y**(-s)*f(y), [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128], method='gauss-legendre')
Y = mpf(128); v0 = 1/sqrt(Y)
mp.dps = 80
I2 = quad(lambda v: 2*v**(2*s - 3)*remf(v**(-2)), [0, v0/2, v0], method='gauss-legendre')
mp.dps = 40
I3 = Y**(1-s)*((log(Y) - log(2*pi))/(s-1) + 1/(s-1)**2)/2 + c1*Y**(-s)/s + c2*Y**(-s-1)/(s+1)
mellin = sin(pi*s/2)/pi*(I0 + I1 + I2 + I3)
import sys, numpy as _np
# usage: casimir_check.py zeros1e6.npy   (first 10^6 zeta zeros, float64 .npy; see scripts/common/make_zeros.py)
zs = [mpf(float(x)) for x in _np.load(sys.argv[1]).ravel()]
N = len(zs) - 5
Nsm = lambda t: siegeltheta(t)/pi + 1
T = (zs[N-1] + zs[N])/2
direct = fsum(g**(-s) for g in zs[:N])
# tail: int_T^inf t^(-s) dN_smooth, dN_smooth = theta'(t)/pi dt
tail = T**(1-s)*(log(T/(2*pi))/(s-1) + 1/(s-1)**2)/(2*pi) + T**(-s-1)/(48*pi*(s+1))   # theta'(t) = (1/2) log(t/2pi) + 1/(48 t^2) + O(t^-4)
tail = tail - T**(-s)*(N - Nsm(T))    # boundary term: int_T^inf t^(-s) d(N - N_smooth) = -T^(-s) (N(T) - N_smooth(T)) + O(T^(-s-1))
rows = []
for N in [1000, 100000, 500000, 999995]:
    T = (zs[N-1] + zs[N])/2
    d = fsum(g**(-s) for g in zs[:N]); tl = T**(1-s)*(log(T/(2*pi))/(s-1) + 1/(s-1)**2)/(2*pi) + T**(-s-1)/(48*pi*(s+1)) - T**(-s)*(N - Nsm(T))
    rows.append((N, nstr(d + tl, 20), nstr(abs(d + tl - mellin), 3)))
print(rows)
out = dict(rows=rows, s='3/2', n_zeros=N, T=nstr(T, 20), mellin=nstr(mellin, 20), direct_sum=nstr(direct, 20), smooth_tail=nstr(tail, 20),
           direct_total=nstr(direct + tail, 20), abs_diff=nstr(abs(direct + tail - mellin), 3))
print(json.dumps(out, indent=1)); json.dump(out, open(_P('out/casimir_check.json'), 'w'), indent=1)
