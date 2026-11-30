# Supplementary checks for STRINGS.md (eta Mellin with accurate small-t values; Rademacher leading term; theta kernel)
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('', 's17_strings')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math
from mpmath import mp, mpf, mpc, pi, exp, log, sqrt, gamma, zeta, quad, besseli, cos, inf
mp.dps = 40
out = {}
chi12 = {1: 1, 5: -1, 7: -1, 11: 1}
def eta_dir(t):
    N = int(math.sqrt(mp.dps*2.4*24/(2*math.pi*float(t)))) + 13
    return sum(chi12.get(n % 12, 0)*exp(-2*pi*n*n*t/24) for n in range(1, N))
def eta_it(t):   # eta(i t); for t < 1 use eta(i/t)/sqrt(t) (inversion checked by direct sums in strings_checks.py)
    t = mpf(t)
    if t == 0: return mpf(0)
    return eta_dir(t) if t >= 1 else eta_dir(1/t)/sqrt(t)
L12 = lambda s: sum(c*zeta(s, mpf(r)/12) for r, c in chi12.items())/mpf(12)**s
for sv in [mpf(3), mpc(0.5, 2.0)]:
    I = quad(lambda t: eta_it(t)*t**(sv/2-1) if t > 0 else 0, [0, mpf(1)/10, 1, 10, 100, 400, 1200])
    out['Mellin eta(it) vs (pi/12)^(-s/2) Gamma(s/2) L(s,chi12), s=%s' % sv] = float(abs(I - (pi/12)**(-sv/2)*gamma(sv/2)*L12(sv)))
# level density of eta^-24: leading Rademacher term d(N) ~ 2 pi (N-1)^(-13/2) I_13(4 pi sqrt(N-1))
NMAX = 3000
sig = [0]*(NMAX+1)
for i in range(1, NMAX+1):
    for j in range(i, NMAX+1, i): sig[j] += i
d = [1] + [0]*NMAX
for n in range(1, NMAX+1):
    d[n] = 24*sum(sig[k]*d[n-k] for k in range(1, n+1))//n
rows = []
for N in [2, 10, 100, 1000, 3000]:
    r = 2*pi*mpf(N-1)**(-mpf(13)/2)*besseli(13, 4*pi*sqrt(mpf(N-1)))
    rows.append({'N': N, 'd(N)/Rademacher_k=1 - 1': float(mpf(d[N])/r - 1)})
out['rademacher'] = rows
# theta kernel: Xi(t) = xi(1/2+it) = 2 int_0^inf Phi(u) cos(tu) du, Phi(u) = 2 sum (2 pi^2 n^4 e^(9u/2) - 3 pi n^2 e^(5u/2)) exp(-pi n^2 e^(2u))
def Phi(u):
    u = mpf(u); tot = mpf(0)
    for n in range(1, 60):
        term = (2*pi**2*n**4*exp(9*u/2) - 3*pi*n*n*exp(5*u/2))*exp(-pi*n*n*exp(2*u))
        tot += term
        if abs(term) < mpf(10)**(-60) and n > 3: break
    return 2*tot
def Phi_neg(u, N=4000):   # direct sum at negative u needs many terms
    u = mpf(u); tot = mpf(0)
    for n in range(1, N):
        tot += (2*pi**2*n**4*exp(9*u/2) - 3*pi*n*n*exp(5*u/2))*exp(-pi*n*n*exp(2*u))
    return 2*tot
out['Phi(0.3)'] = float(Phi(0.3))
out['Phi(0.3)-Phi(-0.3) (direct sums both sides)'] = float(Phi(mpf('0.3')) - Phi_neg(mpf('-0.3')))
xi = lambda s: s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
for t in [mpf(0), mpf(5), mpf('14.134725141734693790457251983562')]:
    I = 2*quad(lambda u: Phi(u)*cos(t*u), [0, 0.5, 1, 2, 4])
    out['2 int Phi cos(tu) - xi(1/2+it), t=%s' % float(t)] = float(abs(I - xi(mpc(0.5, t))))
json.dump(out, open(_P('strings_checks2.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
