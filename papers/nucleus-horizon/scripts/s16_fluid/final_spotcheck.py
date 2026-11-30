# Spot check of headline numbers quoted in FLUID_STRINGS.md / sec_fluid.tex / sec_strings.tex (mpmath 30 digits).
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('data/', 's16_fluid'), ('', 's16_fluid')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
from mpmath import *
import json
mp.dps = 30
out = {}
xi = lambda s: s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
out['log|zeta(1/2)|'] = str(log(abs(zeta(mpf(1)/2))))
from sympy import primerange
P46 = list(primerange(2, 200))
out['N46'] = len(P46)
for sg in ('1', '0.5'):
    out['Phi_46(%s)' % sg] = str(sum(-log(1 - mpf(p)**(-mpf(sg))) for p in P46))
out['pi^2/(3 zeta3)'] = str(pi**2/(3*zeta(3)))
out['3 xi(2)/xi(3)'] = str(3*xi(2)/xi(3))
# hagedorn laws
v = mpf('1e-3'); U = -diff(lambda s: log(zeta(s)), 1+v)
out['U-1/v at v=1e-3'] = str(U - 1/v)
# link identities at x=20, a=0.3, nu=1/4
nu = mpf(1)/4; a = mpf('0.3'); x = mpf(20)
H = lambda z: xi(mpf(1)/2 + 1j*z)/8
w = lambda z: -2*nu*diff(lambda y: log(H(y)), z)
s = mpf(1)/2 + a + 1j*x
L = diff(xi, s)/xi(s)
out['Im w - nu tau_a'] = str(abs(im(w(x+1j*a)) - nu*2*re(L)))
wx = diff(w, x+1j*a)
lz2 = diff(lambda q: log(zeta(q)), s, 2)
g = lambda q: log(q*(q-1)/2) - q/2*log(pi) + loggamma(q/2)
g2 = diff(g, s, 2)
out['Re w_x - 2nu(VarE+Re g2)'] = str(abs(re(wx) - 2*nu*(re(lz2) + re(g2))))
# h transform
def h(t):
    return 2*nsum(lambda n: (pi**2*n**4*t**2 - mpf(3)/2*pi*n**2*t)*exp(-pi*n**2*t), [1, inf])
s0 = mpf('0.3') + 7j
I = quad(lambda r: h(exp(r))*exp(r*s0/2), linspace(-8, 8, 33))
out['|int h t^(s/2) - xi(s)|'] = str(abs(I - xi(s0)))
# mean-energy jump 2 pi N(T)/T at T=2000 (window 10..2000)
N2000 = int(nzeros(2000)) if False else None
out['log(2000/(2 pi e))'] = str(log(2000/(2*pi*e)))
# vacuum numbers
out['zeta(-1)'] = str(zeta(-1)); out['hurwitz(-1,1/2)'] = str(zeta(-1, mpf(1)/2))
print(json.dumps(out, indent=1))
json.dump(out, open(_P('data/final_spotcheck.json'), 'w'), indent=1)
