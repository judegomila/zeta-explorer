"""Post-processing of route (M) outputs: edge-corrected profiles, self-convergence in the truncation height Lam,
comparison with route (S) at a=2, a->0 scaling, trace-normed eigenvalues, superpotential W and Schroedinger
potentials, string picture. Writes data/hamiltonian/summary.json and profile CSVs.  numpy only."""
import json, math, os, sys, glob
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s03_hamiltonian")
SRV = os.path.join(D, "server")
CE = 0.263   # edge constant calibrated on the closed-form cases (validate_closed_forms.py): t_true - t_lumped = CE * l0 * gamma_edge
AS = ["2", "1", "0.75", "0.5", "0.25", "0.1", "0.01"]
LAMS = [1000, 2000, 4000, 8000]
TG = [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0]

def load(tag, L):
    p = os.path.join(SRV, f"{tag}_L{L}.json")
    if not os.path.exists(p): return None
    r = json.load(open(p))
    pr = r["profile"]
    t = np.array(pr["t"]); g = np.array(pr["gamma"]); l0 = float(r["l0_tail"])
    t = t + CE * l0 * g[1]
    ok = np.isfinite(g) & np.isfinite(t) & (g > 0) & (g < 1e300)
    nv = int(np.argmin(ok)) if not ok.all() else len(g)   # lumps beyond nv overflow float64 (gamma > 1e300): dropped
    r["_nvalid"] = nv
    r["_t"] = t[:nv]; r["_lg"] = np.log(g[:nv]); r["_x"] = np.array(pr["x"])[:nv]; r["_M"] = np.array(pr["M"])[:nv]
    return r

def lg_at(r, tt):
    t, lg = r["_t"], r["_lg"]
    k = len(t) - 3   # drop the last lumps (end effect)
    return float(np.interp(tt, t[:k], lg[:k])) if tt <= t[k - 1] else float("nan")

summary = {"edge_constant": CE, "t_grid": TG, "cases": {}}
runs = {}
for tag in [f"xi_a{a}" for a in AS] + ["xi0"]:
    for L in LAMS:
        r = load(tag, L)
        if r is not None: runs[(tag, L)] = r
for tag in [f"xi_a{a}" for a in AS] + ["xi0"]:
    Ls = [L for L in LAMS if (tag, L) in runs]
    if not Ls: continue
    top = runs[(tag, Ls[-1])]
    c = {"Lams": Ls, "N": {L: runs[(tag, L)]["N"] for L in Ls}, "l0": {L: float(runs[(tag, L)]["l0_tail"]) for L in Ls},
         "string_length_qprime0": float(top["qprime0"]), "n_valid_lumps": {L: runs[(tag, L)]["_nvalid"] for L in Ls}, "t_max": {L: float(runs[(tag, L)]["_t"][-1]) for L in Ls},
         "cf_worst_rel_radius": {L: runs[(tag, L)]["cf_worst_rel_radius"] for L in Ls},
         "n_negative_l_or_m": {L: runs[(tag, L)]["n_negative_l"] + runs[(tag, L)]["n_negative_m"] for L in Ls},
         "min_phi_prime": top["info"].get("min_dphi_grid"), "phase_count": {L: runs[(tag, L)]["info"].get("phase_count") for L in Ls},
         "table": []}
    for tt in TG:
        row = {"t": tt, "ln_gamma": lg_at(top, tt)}
        for L in Ls[:-1]:
            row[f"ln_gamma_L{L}_minus_top"] = lg_at(runs[(tag, L)], tt) - row["ln_gamma"]
        if len(Ls) >= 3:   # Richardson assuming error ~ Lam^-p with p from the last three levels (Lam doubling)
            d1 = lg_at(runs[(tag, Ls[-3])], tt) - lg_at(runs[(tag, Ls[-2])], tt); d2 = lg_at(runs[(tag, Ls[-2])], tt) - row["ln_gamma"]
            row["observed_order_p"] = math.log2(abs(d1 / d2)) if d1 * d2 > 0 else None
        g = math.exp(min(row["ln_gamma"], 700)) if not math.isnan(row["ln_gamma"]) else float("nan")
        row["log10_gamma"] = row["ln_gamma"] / math.log(10)
        row["eig_small_trace_normed"] = 1 / (1 + g * g) if g < 1e150 else 0.0
        row["det_trace_normed"] = (g / (1 + g * g)) ** 2 if g < 1e150 else 0.0
        c["table"].append(row)
    # superpotential W = (1/2) d ln gamma / dt from a smoothed derivative (local linear fit over 2*h lumps)
    t, lg = top["_t"], top["_lg"]; n = len(t) - 3
    h = 6
    tw, W = [], []
    for k in range(h, n - h, 2):
        tt = t[k - h:k + h + 1]; yy = lg[k - h:k + h + 1]
        p = np.polyfit(tt - t[k], yy, 2)
        tw.append(float(t[k])); W.append(float(p[1] / 2))
    c["W_t"] = tw; c["W"] = W
    summary["cases"][tag] = c
    # CSV of the lumped profile at the top level
    with open(os.path.join(D, f"profile_{tag}_L{Ls[-1]}.csv"), "w") as f:
        f.write("# k, t (edge-corrected), gamma, x (string coordinate), M (cumulative mass), l_k, m_k ; H = diag(1/gamma, gamma)\n")
        for k in range(top["_nvalid"]):
            f.write("%d,%.10g,%.10g,%.12g,%.10g,%.10g,%.10g\n" % (k + 1, top["_t"][k], math.exp(top["_lg"][k]),
                                                              top["_x"][k], top["_M"][k], top["l"][k], top["m"][k]))
# (S) vs (M) at a = 2
S = json.load(open(os.path.join(D, "suzuki_det_a2.json")))["rows"]
cmpS = []
for L in LAMS:
    r = runs.get(("xi_a2", L))
    if r is None: continue
    for row in S:
        if abs(row["t"] * 20 - round(row["t"] * 20)) < 1e-9 and row["t"] <= 0.701:
            cmpS.append({"Lam": L, "t": row["t"], "ln_gamma_S": row["log_gamma"], "S_resolution_change": row["rel_change_gamma"],
                         "ln_gamma_M_minus_S": lg_at(r, row["t"]) - row["log_gamma"]})
summary["a2_M_vs_S"] = cmpS
# a -> 0 scaling: ln(a * gamma_a(t)) - ln gamma_0(t)
sc = []
for a in AS:
    for L in LAMS:
        r, r0 = runs.get((f"xi_a{a}", L)), runs.get(("xi0", L))
        if r is None or r0 is None: continue
        sc.append({"a": a, "Lam": L, "rows": [{"t": tt, "ln(a*gamma_a)-ln(gamma_0)": lg_at(r, tt) + math.log(float(a)) - lg_at(r0, tt)} for tt in TG]})
summary["a_to_0_scaling"] = sc
json.dump(summary, open(os.path.join(D, "summary.json"), "w"), indent=1)
# console
for tag, c in summary["cases"].items():
    print(tag, "Lams", c["Lams"], "N", c["N"], "L_string %.6g" % c["string_length_qprime0"], "tmax", {k: round(v, 3) for k, v in c["t_max"].items()})
    for row in c["table"]:
        extra = " ".join("%s=%+.2e" % (k.replace("ln_gamma_", "").replace("_minus_top", ""), v) for k, v in row.items() if k.endswith("_minus_top"))
        print("   t=%.2f log10gamma=%.5f  %s  p=%s" % (row["t"], row["log10_gamma"], extra, row.get("observed_order_p")))
print("a=2 M vs S:")
for r in cmpS: print("  ", r)
