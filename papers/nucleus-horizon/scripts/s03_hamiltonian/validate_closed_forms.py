"""V1 (Paley-Wiener, gamma=1) and V2 (Bessel, gamma=(1-t)^-(2nu+1)) tests of route (M)."""
import os
import json, sys, math, mpmath as mp
from flint import arb
from string_cf import stieltjes_string, to_float, relrad, profile
mp.mp.dps = 40
out = {}
for nu, N, bits in [(-0.5, 200, 1500), (-0.5, 800, 5000), (0.3, 200, 1500), (0.3, 800, 5000), (1.0, 800, 5000)]:
    nuq = mp.mpf(nu)
    if nu == -0.5:
        lam = [(k - mp.mpf(1) / 2) * mp.pi for k in range(1, N + 1)]
    else:
        lam = [mp.besseljzero(nuq, k) for k in range(1, N + 1)]
    x = [mp.nstr(v * v, 38) for v in lam]; mu = ["2"] * N
    Ltot = 1 / (2 * (nuq + 1))
    l0 = Ltot - sum(2 / (v * v) for v in lam)
    r = stieltjes_string(x, mu, prec_bits=bits)
    l = [to_float(v) for v in r["l"]]; m = [to_float(v) for v in r["m"]]
    worst = max(max(relrad(v) for v in r["l"]), max(relrad(v) for v in r["m"]))
    pr = profile(float(l0), l, m)
    p = 2 * nu + 1
    # truth: gamma(t)=(1-t)^-p ; x(t)=(1-(1-t)^(p+1))/(p+1); M(t)=((1-t)^(1-p)-1)/(p-1)  (p!=1)
    def M_of_x(xx):
        s = max(1 - (p + 1) * xx, 0.0) ** (1 / (p + 1))   # s = 1-t
        return (-math.log(s) if abs(p - 1) < 1e-12 else (s ** (1 - p) - 1) / (p - 1)), 1 - s, s ** (-p)
    rows = []
    for k in range(N):
        Mtrue, ttrue, gtrue = M_of_x(pr["x"][k])
        rows.append((k + 1, pr["x"][k], pr["M"][k], Mtrue, pr["t"][k], ttrue, pr["gamma"][k], gtrue))
    def stat(sel):
        eM = max(abs(rw[2] - rw[3]) / max(rw[3], 1e-300) for rw in sel)
        et = max(abs(rw[4] - rw[5]) for rw in sel)
        eg = max(abs(rw[6] / rw[7] - 1) for rw in sel)
        return {"max_rel_err_M(x)": eM, "max_abs_err_t": et, "max_rel_err_gamma": eg}
    inner = [rw for rw in rows if 0.05 <= rw[5] <= 0.9]
    key = f"nu={nu},N={N}"
    out[key] = {"l0_tail": float(l0), "sum_l_plus_l0_minus_L": float(l0) + sum(l) - float(Ltot), "worst_rel_radius": worst,
                "bits": bits, "all": stat(rows[1:-1]), "t_in_[0.05,0.9]": stat(inner),
                "sample": [rows[i] for i in (0, 1, 2, N // 4, N // 2, 3 * N // 4, N - 2, N - 1)]}
    print(key, json.dumps({k: v for k, v in out[key].items() if k != "sample"}), flush=True)
    for rw in out[key]["sample"]:
        print("   k=%d x=%.6g M=%.6g Mtrue=%.6g t=%.5f ttrue=%.5f gam=%.6g gtrue=%.6g" % rw)
json.dump(out, open(os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s03_hamiltonian"), "validate_closed_forms.json"), "w"), indent=1)
