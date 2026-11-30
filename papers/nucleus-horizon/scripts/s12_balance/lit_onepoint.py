"""One-point vacuum energy of a rail in the unfolded variable u = theta_a(t)/pi, from the origin t = 0.
V(eps) = sum_n f(u_n) - int_0^inf f,  f(u) = u exp(-(eps u)^2)   [Gaussian regulator; constant term = zeta-regularised value for a lattice]
Exact split (integration by parts, F = N - u = S_a + saw(Phi + c), Phi = u + S_a):
   V(eps) = - int_0^inf f'(u) S_a(u) du  -  int_0^inf f'(u) saw(Phi(u) + c) du  =: -I1(eps) + L(eps)
Perfect ladder: I1 = 0, L -> -B_2(alpha)/2 (alpha = 1/2 for A, 1 for B).
Usage: lit_onepoint.py a T"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/spectra/', 's05_nucleus/spectra'), ('out/', 's12_balance/out'), ('', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, math, json, numpy as np, flint
from flint import acb
from scipy.optimize import brentq
from scipy.integrate import simpson
flint.ctx.prec = 80
a = float(sys.argv[1]); T = float(sys.argv[2]); step = 0.01
LOGPI = math.log(math.pi)
def theta(t):
    s = acb(0.5 + a, t)
    return float((s/2).lgamma().imag) - 0.5*t*LOGPI + math.atan2(t, 0.5 + a) + math.atan2(t, a - 0.5)
def dtheta(t):
    s = acb(0.5 + a, t)
    return float(((s/2).digamma()/2 + 1/s + 1/(s - 1)).real) - 0.5*LOGPI
def w(t):
    z = acb(0.5 + a, t).zeta(); th = theta(t)
    return complex(float(z.real), float(z.imag))*complex(math.cos(th), math.sin(th))
def argz(t):
    z = acb(0.5 + a, t).zeta(); return math.atan2(float(z.imag), float(z.real))
ts = np.arange(0.0, T + step/2, step)
ws = np.array([w(float(t)) for t in ts])
th = np.array([theta(float(t)) for t in ts]); dth = np.array([dtheta(float(t)) for t in ts])
# S_a: for a > 1/2 the principal argument of zeta(1/2+a+it) is the continuous one if |arg| < pi (true when zeta stays in Re > 0; checked below)
az = np.array([argz(float(t)) for t in ts])
assert np.abs(np.diff(az)).max() < 1.0
S = az/math.pi; u = th/math.pi; du = dth/math.pi
def refine(part):
    f = (lambda t: w(t).real) if part == 'A' else (lambda t: w(t).imag)
    v = ws.real if part == 'A' else ws.imag
    idx = np.nonzero(np.sign(v[:-1])*np.sign(v[1:]) < 0)[0]
    idx = idx[idx > 0] if part == 'B' else idx
    return np.array([brentq(f, float(ts[i]), float(ts[i+1]), xtol=1e-13, rtol=1e-15) for i in idx])
out = dict(a=a, T=T, u_max=float(u[-1]))
# prime sum sigma^2
def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].astype(float)
P = primes_upto(10**6)
out['sigma2'] = sum(float(np.sum(P**(-r*(1 + 2*a))))/r**2 for r in range(1, 60))/(2*math.pi**2)
out['first_order_amplitude_2^-(1/2+a)'] = 2**(-(0.5 + a))
for part, alpha in [('A', 0.5), ('B', 1.0)]:
    z = refine(part); un = np.array([theta(t) for t in z])/math.pi
    Sn = np.array([argz(t) for t in z])/math.pi
    lat = un + Sn                                  # should be n + 1/2 (A), n (B)
    off = 0.5 if part == 'A' else 1.0
    assert np.abs(lat - (np.arange(len(z)) + off)).max() < 1e-8, np.abs(lat - (np.arange(len(z)) + off)).max()
    mB2 = -(alpha*alpha - alpha + 1/6)/2
    rows = []
    for eps in [0.04, 0.02, 0.01, 0.005, 6.6/u[-1]]:
        V = float(np.sum(un*np.exp(-(eps*un)**2))) - 1/(2*eps*eps)
        fp = (1 - 2*(eps*u)**2)*np.exp(-(eps*u)**2)
        I1 = float(simpson(fp*S*du, x=ts))
        rows.append(dict(eps=eps, V=V, minus_I1=-I1, lattice_part_L=V + I1, V_minus_perfect=V - mB2, L_minus_perfect=V + I1 - mB2))
    out[part] = dict(n_zeros=len(z), first_zero=float(z[0]), perfect_value=mB2, rows=rows,
                     mean_delta=float(np.mean(-Sn)), mean_delta2=float(np.mean(Sn**2)))
print(json.dumps(out, indent=1)); json.dump(out, open(_P('lit_onepoint_a%s.json' % sys.argv[1]), 'w'), indent=1)
