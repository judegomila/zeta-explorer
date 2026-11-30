# Cardy / Meinardus link: free energy of one oscillator tower and zeta(2), zeta(0), zeta(-1)
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('', 's17_strings')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from mpmath import mp, mpf, mpc, pi, exp, log, zeta, gamma, quad, nsum, inf, sqrt
mp.dps = 40
out = {}
F = lambda b: -nsum(lambda n: log(1-exp(-n*b)), [1, inf])   # log prod (1-e^{-n beta})^{-1}
for b in [mpf('0.3'), mpf('0.1')]:
    out['F(beta)-[zeta(2)/beta + (1/2)log(beta/2pi) - beta/24], beta=%s' % b] = float(F(b) - (zeta(2)/b + log(b/(2*pi))/2 - b/24))
    out['exp(-4 pi^2/beta) beta=%s' % b] = float(exp(-4*pi**2/b))
s = mpf('2.5')
I = quad(lambda b: F(b)*b**(s-1) if b > 0 else 0, [0, mpf(1)/10, 1, 10, 100, 200])
out['Mellin of F at s=2.5 minus Gamma(s) zeta(s) zeta(s+1)'] = float(abs(I - gamma(s)*zeta(s)*zeta(s+1)))
out['zeta(-1) + zeta(2)/(2 pi^2)'] = float(zeta(-1) + zeta(2)/(2*pi**2))
out['2 sqrt(24 zeta(2)) - 4 pi'] = float(2*sqrt(24*zeta(2)) - 4*pi)
out['residue of Gamma(s)zeta(s)zeta(s+1) at s=-1 (= -zeta(-1) zeta(0))'] = float(-zeta(-1)*zeta(0))
# zeta(sigma) < 0 on (0,1)
out['zeta(0.5), zeta(0.9), zeta(0.1)'] = [float(zeta(mpf(x))) for x in ('0.5', '0.9', '0.1')]
# owner's pressure P_N(sigma) = (1/N) sum_{p<=p_N} log 1/(1-p^-sigma)
def primes(n):
    sv = bytearray([1])*(n+1); sv[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5)+1):
        if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
    return [i for i in range(n+1) if sv[i]]
P = primes(10**6)
mp.dps = 20
rows = []
for sig in ['2', '1.1', '1.01', '1']:
    sg = mpf(sig)
    for N in [100, 10000, len(P)]:
        tot = sum(-log(1-mpf(p)**(-sg)) for p in P[:N])
        rows.append({'sigma': sig, 'N': N, 'N*P_N = log zeta_N': float(tot), 'P_N': float(tot/N), 'log zeta(sigma)': None if sig == '1' else float(log(zeta(sg)))})
out['owner_pressure'] = rows
json.dump(out, open(_P('strings_checks3.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
