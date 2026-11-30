"""Rail zeros, own code. Zeros of A_a: Phi = n+1/2; of B_a: Phi = n (n>=1), Phi = theta_a/pi + S_a.
usage: v2_zeros.py a tlo thi step out.npz"""
import sys, math, numpy as np
from scipy.optimize import brentq
from vlibv import theta, S, Phi
a = float(sys.argv[1]); tlo = float(sys.argv[2]); thi = float(sys.argv[3]); h = float(sys.argv[4]); out = sys.argv[5]
n = int(round((thi - tlo) / h))
ts = [tlo + i * h for i in range(n + 1)]
if ts[0] == 0.0: ts[0] = 1e-12
ph = [Phi(a, t) for t in ts]
assert all(ph[i + 1] > ph[i] for i in range(n)), "phase not monotone on grid"
res = {}
for name, off in (("A", 0.5), ("B", 0.0)):
    zs = []; ks = []
    for i in range(n):
        k0 = math.ceil(ph[i] - off); k1 = math.floor(ph[i + 1] - off)
        for k in range(k0, k1 + 1):
            if k + off <= ph[i] or (name == "B" and k < 1): continue
            c = k + off
            if ph[i + 1] == c: continue
            z = brentq(lambda t: Phi(a, t) - c, ts[i], ts[i + 1], xtol=1e-13, rtol=1e-15)
            zs.append(z); ks.append(k)
    zs = np.array(zs); ks = np.array(ks)
    assert np.all(np.diff(ks) == 1), "missed index"
    u = np.array([theta(a, t) / math.pi for t in zs])
    d = np.array([S(a, t) for t in zs])   # S_a at the zero; position displacement in u is -d
    res[name + "_t"] = zs; res[name + "_u"] = u; res[name + "_k"] = ks; res[name + "_S"] = d
    print(name, len(zs), zs[:3], u[:3], "max|u+S-(k+off)|", np.max(np.abs(u + d - ks - off)))
res["ulo"] = theta(a, ts[0]) / math.pi; res["uhi"] = theta(a, ts[-1]) / math.pi
np.savez(out, **res)
