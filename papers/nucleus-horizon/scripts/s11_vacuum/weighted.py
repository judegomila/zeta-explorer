"""Width-weighted mode sums.  W_a(s) = sum_{t_n>0} w_n t_n^(-s) = (sin(pi s/2)/pi) int_0^inf mu_a(y) y^(-s) dy  (1 < Re s < 2),
mu_a(y) = -i m_a(iy) = (1 - S)/(1 + S),  S = S_a(iy) = xi(1/2+a-y)/xi(1/2+a+y).
(i) in-strip check at s = 3/2 with the zeros of A_a up to 700 and the tail T^(1-s)/(pi (s-1)), T = a zero of B_a (phase midpoint).
(ii) continuation to s = -1 for a > 2 (absolutely convergent):  W_a(-1) = (2/pi) int_0^inf y S/(1+S) dy."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from vlib import *
from mpmath import quad, nstr, sin, sqrt
mp.dps = 30
out = {}
def S(y, a):
    h = mpf(1)/2 + a
    return xi(h - y)/xi(h + y) if y < h else xi(1 - h + y)/xi(h + y)
s = mpf(3)/2
for astr in ['0.5', '2']:
    a = mpf(astr)
    tA = [mpf(x) for x in json.load(open(_P('out/zeros_a%s_off0.5.json' % astr)))]
    tB = [mpf(x) for x in json.load(open(_P('out/zeros_a%s_off0.json' % astr)))]
    T = tB[-1]; zs = [t for t in tA if t < T]
    direct = sum(t**(-s)/dphi(t, a) for t in zs) + T**(1-s)/(pi*(s-1))
    mu = lambda y: (1 - S(y, a))/(1 + S(y, a))
    # int_0^inf mu y^(-s) dy = int_0^1 (x = sqrt y) + int_1^inf [mu - 1] y^(-s) dy + 1/(s-1)
    I0 = quad(lambda x: 2*x**(1-2*s)*mu(x*x), [0, mpf(1)/2, 1], method='gauss-legendre')
    I1 = quad(lambda y: (mu(y) - 1)*y**(-s), [1, 2, 4, 8, 16, 32, 64, 128, 256], method='gauss-legendre')
    I2 = quad(lambda v: (mu(v**(-2)) - 1)*v**(2*s - 3)*2, [0, mpf(1)/32, mpf(1)/16], method='gauss-legendre')
    mel = sin(pi*s/2)/pi*(I0 + I1 + I2 + 1/(s-1))
    out['instrip_a=' + astr] = dict(s='3/2', n_zeros=len(zs), T=nstr(T, 12), direct=nstr(direct, 15), mellin=nstr(mel, 15), abs_diff=nstr(abs(direct-mel), 3))
    print(out['instrip_a=' + astr])
for astr in ['3', '4']:
    a = mpf(astr)
    f = lambda y: y*S(y, a)/(1 + S(y, a))
    I = quad(f, [0, 1, 2, 4, 8, 16, 32, 64], method='gauss-legendre') + quad(lambda v: f(v**(-2))*2*v**(-3), [0, mpf(1)/16, mpf(1)/8], method='gauss-legendre')
    out['W(-1)_a=' + astr] = nstr(2*I/pi, 20); print(astr, out['W(-1)_a=' + astr])
json.dump(out, open(_P('out/weighted.json'), 'w'), indent=1)
