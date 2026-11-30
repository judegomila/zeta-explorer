#!/usr/bin/env python
"""Mean square of zeta on the line Re s = sigma:  I(sigma, T) = int_0^T |zeta(sigma + it)|^2 dt  (Simpson, step h).
Compared with
  sigma > 1/2 :  zeta(2 sigma) T                                   (THEOREM, Titchmarsh Thm 7.2)
  1/2 < sigma < 1 : + (2 pi)^(2 sigma - 1) zeta(2 - 2 sigma)/(2 - 2 sigma) T^(2 - 2 sigma)   (second main term, literature form)
  sigma = 1/2 :  T log(T/2 pi) + (2 gamma - 1) T                   (THEOREM, Hardy-Littlewood; Ingham)
usage: meanvalue.py out.json h Tmax sigma1 sigma2 ...   (environment T_START=1 integrates from t = 1, used for sigma >= 0.9
where the pole at s = 1 lies near or on the path)
"""
import sys, json, math, time, os
import numpy as np
from flint import acb, ctx
from mpmath import mp, zeta as mzeta, pi as mpi, euler

ctx.prec = 64
out, h, Tmax = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
sigmas = [float(x) for x in sys.argv[4:]]
TS = float(os.environ.get('T_START', '0'))
n = int(round(Tmax / h))
n += n % 2
marks = [m for m in (100, 300, 1000, 3000, 10000, 30000) if m <= Tmax]
res = []
for sg in sigmas:
    T0 = time.time()
    f = np.empty(n + 1)
    for k in range(n + 1):
        z = acb(sg, TS + k * h).zeta()
        f[k] = float(z.real) ** 2 + float(z.imag) ** 2
    rows = []
    for T in marks:
        m = int(round((T - TS) / h)); m -= m % 2
        I = h / 3 * (f[0] + f[m] + 4 * f[1:m:2].sum() + 2 * f[2:m:2].sum())
        Ih = 2 * h / 3 * (f[0] + f[m] + 4 * f[2:m:4].sum() + 2 * f[4:m:4].sum()) if m % 4 == 0 else float('nan')
        row = {'T': T, 'T_start': TS, 'I': I, 'I/T': I / T, 'I(step 2h) - I': Ih - I}
        if sg > 0.5:
            z2 = float(mzeta(2 * sg)); row['zeta(2 sigma)'] = z2; row['I/T - zeta(2 sigma)'] = I / T - z2
            if sg < 1:
                c = float((2 * mpi) ** (2 * sg - 1) * mzeta(2 - 2 * sg) / (2 - 2 * sg))
                row['second term / T'] = c * T ** (1 - 2 * sg)
                row['I/T - zeta(2 sigma) - second term/T'] = I / T - z2 - c * T ** (1 - 2 * sg)
        else:
            mt = math.log(T / (2 * math.pi)) + 2 * float(euler) - 1
            row['log(T/2pi) + 2 gamma - 1'] = mt; row['I/T - that'] = I / T - mt
        rows.append(row)
    res.append({'sigma': sg, 'h': h, 'seconds': round(time.time() - T0, 1), 'rows': rows})
    print(json.dumps(res[-1], indent=1), flush=True)
json.dump(res, open(out, 'w'), indent=1)
