"""Certify the working precision of the continued fraction at the top level: redo the first nsteps steps
with Arb balls at two precisions and report the largest relative radius and the largest relative difference to the stored floats."""
import sys, json
from flint import arb, ctx
from string_cf import stieltjes_string
path, nsteps = sys.argv[1], int(sys.argv[2])
r = json.load(open(path)); out = {"file": path.split("/")[-1], "nsteps": nsteps, "levels": []}
for bits in [int(b) for b in sys.argv[3:]]:
    ctx.prec = bits
    x = [arb(arb(v).mid()) ** 2 for v in r["lam"]]; mu = [2 * arb(arb(v).mid()) for v in r["w"]]
    s = stieltjes_string(x, mu, prec_bits=bits, nsteps=nsteps)
    ctx.prec = bits
    def rr(v): return float((v.rad() / abs(v.mid())).upper()) if v.mid() != 0 else float("inf")
    worst = max(max(rr(v) for v in s["l"]), max(rr(v) for v in s["m"]))
    dmax = 0.0
    for k in range(nsteps):
        for v, f in ((s["l"][k], r["l"][k]), (s["m"][k], r["m"][k])):
            dmax = max(dmax, abs(float((v / arb(f) - 1).mid())))
    out["levels"].append({"bits": bits, "worst_rel_radius": worst, "max_rel_diff_to_stored_float": dmax})
    print(out["levels"][-1], flush=True)
json.dump(out, open(path.replace("server/", "").replace(".json", "_precision_check.json"), "w"), indent=1)
