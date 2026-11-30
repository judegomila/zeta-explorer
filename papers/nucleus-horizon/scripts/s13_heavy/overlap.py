#!/usr/bin/env python
"""Overlap parameter of the model: kappa(a, t) = 2a / (2 pi / log(t / 2 pi)) = (a / pi) log(t / 2 pi)."""
import json, math, os
from mpmath import mp, mpf, pi, exp, log, nstr
mp.dps = 30
AS = [0.01, 0.1, 0.25, 0.5, 1.0]
TS = [(10, '10'), (1e3, '10^3'), (1e6, '10^6'), (1e12, '10^12'), (1e22, '10^22'), (1e100, '10^100')]
out = dict(table=[], crossing=[])
print('a      ' + ''.join(f'{lab:>10s}' for _, lab in TS) + '    t(kappa=1)=2 pi exp(pi/a)   zeros below (approx)')
for a in AS:
    row = [a / math.pi * math.log(t / (2 * math.pi)) for t, _ in TS]
    tstar = 2 * pi * exp(pi / mpf(a))
    nz = tstar / (2 * pi) * (log(tstar / (2 * pi)) - 1)   # leading term of N(T)
    out['table'].append(dict(a=a, kappa=dict(zip([l for _, l in TS], row))))
    out['crossing'].append(dict(a=a, t_star=nstr(tstar, 8), log10_t_star=float(log(tstar, 10)), N_below_leading=nstr(nz, 6),
                                transmission_at_t_star=1 - math.exp(-2 * math.pi)))
    print(f'{a:<6g} ' + ''.join(f'{x:10.4f}' for x in row) + f'    {nstr(tstar, 6):>14s}   {nstr(nz, 4)}')
# Dirichlet L-functions: kappa = (a/pi) log(q t / 2 pi); conductor at which kappa = 1 for t = 10
print('conductor q with (a/pi) log(q t/2pi) = 1 at t = 10:')
for a in AS:
    q = 2 * pi / 10 * exp(pi / mpf(a))
    out.setdefault('conductor_crossing_t10', []).append(dict(a=a, q=nstr(q, 6)))
    print(f'  a = {a}: q = {nstr(q, 6)}')
# degree d: kappa = d (a/pi) log(t/2pi) (conductor 1): height at which kappa = 1 for a = 0.25
print('degree d (conductor 1), a = 0.25: height with kappa = 1')
for d in [1, 2, 4, 10, 100]:
    t = 2 * pi * exp(pi / (mpf('0.25') * d))
    out.setdefault('degree_crossing_a025', []).append(dict(d=d, t=nstr(t, 6)))
    print(f'  d = {d}: t = {nstr(t, 6)}')
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's13_heavy', 'overlap.json'), 'w'), indent=1)
