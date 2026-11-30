#!/usr/bin/env python
"""Time delay tau_a(t) = 2 Re xi'/xi(1/2 + a + it) and reduced widths w_n = 2/tau_a(t_n) (t_n: zeros of A_a = Re xi)
on a window [t0, t0 + W] for a list of bridge thicknesses a, including a << 1/log t.
Compared with (i) 4 V(a) = 2 sum Lambda(n)^2 n^(-1-2a)  (variance at infinite height; theorem for a > 1/2),
(ii) the truncated form 2 sum_{n <= t/2pi} Lambda(n)^2 n^(-1-2a) + (L/a)(t/2pi)^(-2a)  (heuristic used in HEAVY_LIMIT.md 7.2),
(iii) (1 - e^(-2aL))/(2a^2): the variance for a sine-kernel point process of density L/2pi with Lorentzians of half-width a
     (a comparison process, not zeta), L = log(t/2pi).
usage: delay_small_a.py t0 W out.json a1 a2 ...
"""
import sys, json, math, time
import numpy as np
from flint import acb, acb_series, arb, ctx

ctx.prec = 80
t0, W, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
AS = [float(x) for x in sys.argv[4:]]
logpi = arb.pi().log()
tm = t0 + W / 2
L = math.log(tm / (2 * math.pi))
# von Mangoldt squared up to X = t/2pi for the truncated form
X = int(tm / (2 * math.pi))
lam2 = np.zeros(X + 1)
sv = np.ones(X + 1, dtype=bool); sv[:2] = False
for p in range(2, X + 1):
    if sv[p]:
        sv[p * p::p] = False
        q = p
        while q <= X:
            lam2[q] = math.log(p) ** 2; q *= p
nn = np.arange(1, X + 1, dtype=float)
res = []
for a in AS:
    T0 = time.time()
    h = min(0.02, a / 10)
    n = int(round(W / h)) + 1
    tau = np.empty(n); cph = np.empty(n); fin = np.empty(n)
    for k in range(n):
        t = t0 + k * h
        s = acb(arb(0.5) + arb(a), arb(t))
        z = acb_series([s, 1], prec=2).zeta()
        ld = z[1] / z[0]
        sm = 1 / s + 1 / (s - 1) - logpi / 2 + (s / 2).digamma() / 2
        fin[k] = 2 * float(ld.real.mid())
        tau[k] = fin[k] + 2 * float(sm.real.mid())
        # phase of xi = (1/2) s (s-1) pi^(-s/2) Gamma(s/2) zeta(s)
        lx = (s * (s - 1)).log() - (s / 2) * logpi + (s / 2).lgamma() + z[0].log()
        cph[k] = math.cos(float(lx.imag.mid()))
    # zeros of A_a: sign changes of cos(phase); linear interpolation of the root and of tau
    idx = np.nonzero(cph[:-1] * cph[1:] < 0)[0]
    fr = cph[idx] / (cph[idx] - cph[idx + 1])
    tau_n = tau[idx] + fr * (tau[idx + 1] - tau[idx])
    w = 2.0 / tau_n
    V4_trunc = 2 * float(np.sum(lam2[1:] * nn ** (-1 - 2 * a))) + (L / a) * (tm / (2 * math.pi)) ** (-2 * a)
    rec = {'t0': t0, 'W': W, 'a': a, 'h': h, 'L': L, 'kappa = a L/pi': a * L / math.pi,
           'mean tau': float(tau.mean()), 'var tau': float(tau.var()), 'var of 2 Re zeta\'/zeta': float(fin.var()),
           'min tau': float(tau.min()), 'max tau': float(tau.max()),
           'truncated form': V4_trunc, 'sine-kernel (1-e^-2aL)/(2a^2)': (1 - math.exp(-2 * a * L)) / (2 * a * a),
           'L/a': L / a, '1/(2a^2)': 1 / (2 * a * a),
           'n zeros of A_a': int(len(idx)), 'expected W L/2pi': W * L / (2 * math.pi),
           'mean w/a': float(w.mean() / a), 'relative variance of w': float(w.var() / w.mean() ** 2),
           'min w / mean w': float(w.min() / w.mean()), 'max w / mean w': float(w.max() / w.mean()),
           'seconds': round(time.time() - T0, 1)}
    res.append(rec)
    print(json.dumps(rec), flush=True)
    json.dump(res, open(out, 'w'), indent=1)
