"""Features of the a -> 0 limit profile gamma_0(t) (and small a) at t = (1/2) ln n.
For each n: roughness = rms of the residual of ln gamma after removing a local cubic fit on |t - (1/2)ln n| < h,
compared with the same quantity at midpoints between consecutive thresholds. usage: rung_features.py <Lam> [h]"""
import json, math, os, sys
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s03_hamiltonian")
L = int(sys.argv[1]); h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.012
CE = 0.263
out = {"Lam": L, "half_width": h, "cases": {}}
for tag in ("xi0", "xi_a0.01", "xi_a0.1", "xi_a0.5", "xi_a2"):
    p = os.path.join(D, "server", f"{tag}_L{L}.json")
    if not os.path.exists(p): continue
    r = json.load(open(p)); pr = r["profile"]; g = np.array(pr["gamma"]); t = np.array(pr["t"]) + CE * float(r["l0_tail"]) * g[1]; lg = np.log(g)
    def rough(t0):
        m = np.abs(t - t0) < h
        if m.sum() < 8: return float("nan")
        c = np.polyfit(t[m] - t0, lg[m], 3)
        return float(np.sqrt(np.mean((lg[m] - np.polyval(c, t[m] - t0)) ** 2)))
    rows = []
    for n in range(2, 17):
        t0 = math.log(n) / 2
        if t0 + h > t[-len(t) // 4]: break
        tm = (math.log(n) + math.log(n + 1)) / 4
        rows.append({"n": n, "t": t0, "roughness_at_threshold": rough(t0), "roughness_at_midpoint_to_next": rough(tm)})
    out["cases"][tag] = rows
    print(tag, " ".join("n=%d:%.1e/%.1e" % (x["n"], x["roughness_at_threshold"], x["roughness_at_midpoint_to_next"]) for x in rows))
json.dump(out, open(os.path.join(D, f"rung_features_L{L}.json"), "w"), indent=1)
