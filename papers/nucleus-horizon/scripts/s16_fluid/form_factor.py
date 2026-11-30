# Spectral form factor of the primon gas: |zeta(sigma + i x)|^2 as a function of "time" x.
# Mean-square theorem (Titchmarsh 7.2): mean over x of |zeta(sigma+ix)|^2 -> zeta(2 sigma) for sigma > 1/2.
# For a system with non-degenerate levels the long-time average of |Z(beta+it)|^2 is Z(2 beta) (plateau).
# Run: python form_factor.py  (writes data/s16_fluid/form_factor.json)
import json, os, numpy as np, mpmath as mp
from flint import acb, ctx
ctx.prec = 64
out = []
for sg in (2.0, 1.5, 1.1, 0.9, 0.75, 0.6):
    row = dict(sigma=sg, zeta_2sigma=float(mp.zeta(2 * sg)), windows=[])
    for (a, b) in ((10, 100), (100, 1000), (1000, 4000)):
        xs = np.arange(a + 0.005, b, 0.01)
        v = np.array([float(acb(sg, float(x)).zeta().abs_lower()) ** 2 for x in xs])
        row['windows'].append(dict(window=[a, b], mean_abs2=float(v.mean()), ratio_to_zeta_2sigma=float(v.mean() / row['zeta_2sigma'])))
    out.append(row); print(row, flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's16_fluid', 'form_factor.json'), 'w'), indent=1)
