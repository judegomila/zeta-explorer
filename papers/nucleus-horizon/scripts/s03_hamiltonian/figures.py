"""Figures of Section 3 (matplotlib, static PNG). Reads data/s03_hamiltonian/*.json; writes data/s03_hamiltonian/fig/."""
import json, math, os, glob
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "..", "data", "s03_hamiltonian"); SRV = os.path.join(D, "server")
FIG = os.path.join(D, "fig"); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.6, "lines.linewidth": 1.6, "axes.edgecolor": "#888888", "axes.labelcolor": "#333333",
                     "xtick.color": "#555555", "ytick.color": "#555555", "figure.dpi": 150, "savefig.bbox": "tight", "legend.frameon": False})
AS = ["2", "1", "0.75", "0.5", "0.25", "0.1", "0.01"]
# a is an ordered magnitude: one hue, light (large a) to dark (small a)
SEQ = ["#9ecae1", "#6baed6", "#4f9bcb", "#3182bd", "#1f6aa8", "#0b4f8a", "#08306b"]
COL = dict(zip(AS, SEQ))
INK = "#333333"; ACC = "#c0392b"
S = json.load(open(os.path.join(D, "summary.json")))
CE = S["edge_constant"]
def top(tag):
    c = S["cases"][tag]; L = c["Lams"][-1]
    r = json.load(open(os.path.join(SRV, f"{tag}_L{L}.json")))
    p = r["profile"]; g = np.array(p["gamma"]); t = np.array(p["t"]) + CE * float(r["l0_tail"]) * g[1]
    ok = np.isfinite(g) & (g > 0) & (g < 1e300); nv = int(np.argmin(ok)) if not ok.all() else len(g)
    r["profile"]["x"] = r["profile"]["x"][:nv]
    return r, t[:nv], np.log(g[:nv]), L
Srows = json.load(open(os.path.join(D, "suzuki_det_a2.json")))["rows"]
Srows = [r for r in Srows if r["t"] <= 0.70001]

# Fig 1: profiles
fig, ax = plt.subplots(figsize=(7.2, 4.6))
Ltop = None
for a in AS:
    if f"xi_a{a}" not in S["cases"]: continue
    r, t, lg, Ltop = top(f"xi_a{a}")
    k = len(t) - 3
    ax.plot(t[:k], lg[:k] / math.log(10), color=COL[a], label=f"a = {a}")
ax.plot([r["t"] for r in Srows[4::5]], [r["log_gamma"] / math.log(10) for r in Srows[4::5]], "o", ms=4.5, mfc="white", mec=ACC, mew=1.2,
        label="a = 2, determinant route (S)")
for n in (2, 3, 4, 5):
    ax.axvline(math.log(n) / 2, color="#bbbbbb", lw=0.6, ls=":")
    ax.text(math.log(n) / 2, 118, f"½ ln {n}", fontsize=7, color="#777777", rotation=90, va="top", ha="right")
ax.set_xlim(0, 1.6); ax.set_ylim(0, 125)
ax.set_xlabel("t  (chain parameter with det H = 1)"); ax.set_ylabel("log10 gamma_a(t)")
ax.set_title(f"H_a(t) = diag(1/gamma_a, gamma_a) for E_a(z) = Xi(z + ia): string route (M), zeros of A_a up to {Ltop}", fontsize=9, color=INK)
ax.legend(loc="upper left", fontsize=8)
fig.savefig(os.path.join(FIG, "fig1_gamma_profiles.png")); plt.close(fig)

# Fig 1b: small t zoom
fig, ax = plt.subplots(figsize=(7.2, 4.2))
for a in AS:
    if f"xi_a{a}" not in S["cases"]: continue
    r, t, lg, Ltop = top(f"xi_a{a}")
    msk = (t < 0.72)
    ax.plot(t[msk], lg[msk] / math.log(10), color=COL[a], label=f"a = {a}")
ax.plot([r["t"] for r in Srows[1::2]], [r["log_gamma"] / math.log(10) for r in Srows[1::2]], "o", ms=3.5, mfc="white", mec=ACC, mew=1.0, label="a = 2, route (S)")
for n in (2, 3, 4):
    ax.axvline(math.log(n) / 2, color="#bbbbbb", lw=0.6, ls=":")
ax.set_xlim(0, 0.72); ax.set_xlabel("t"); ax.set_ylabel("log10 gamma_a(t)")
ax.set_title("Same profiles, 0 < t < 0.72 (dotted: t = ½ ln n, n = 2, 3, 4)", fontsize=9, color=INK)
ax.legend(loc="upper left", fontsize=8, ncol=2)
fig.savefig(os.path.join(FIG, "fig1b_gamma_profiles_small_t.png")); plt.close(fig)

# Fig 2: a -> 0 scaling
if "xi0" in S["cases"]:
    r0, t0, lg0, L0 = top("xi0")
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    for a in AS:
        if f"xi_a{a}" not in S["cases"]: continue
        r, t, lg, L = top(f"xi_a{a}")
        k = len(t) - 3
        tt = np.linspace(0.01, min(t[k - 1], t0[len(t0) - 4], 1.5), 400)
        ax.plot(tt, np.interp(tt, t[:k], lg[:k]) + math.log(float(a)) - np.interp(tt, t0, lg0), color=COL[a], label=f"a = {a}")
    ax.axhline(0, color="#999999", lw=0.8)
    ax.set_yscale("symlog", linthresh=0.01); ax.set_xlim(0, 1.5)
    ax.set_xlabel("t"); ax.set_ylabel("ln(a · gamma_a(t)) − ln gamma_0(t)")
    ax.set_title("Approach to the a → 0 limit string (Weyl function −Xi'/Xi, unit residues at the zeta zeros)", fontsize=9, color=INK)
    ax.legend(fontsize=8, ncol=2)
    fig.savefig(os.path.join(FIG, "fig2_a_to_0_scaling.png")); plt.close(fig)

# Fig 3: superpotential and Schroedinger potentials, a = 2 from (S) (finite differences on the 0.01 grid) + W for all a from (M)
ts = np.array([r["t"] for r in Srows]); lgs = np.array([r["log_gamma"] for r in Srows])
ts = np.concatenate([[0.0], ts]); lgs = np.concatenate([[0.0], lgs])
Wm = (lgs[1:] - lgs[:-1]) / (2 * 0.01); tm = (ts[1:] + ts[:-1]) / 2          # W at midpoints
Wp = (Wm[1:] - Wm[:-1]) / 0.01; tc = ts[1:-1]; Wc = (Wm[1:] + Wm[:-1]) / 2    # W' and W at grid points
fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
ax = axs[0]
for a in AS:
    if f"xi_a{a}" not in S["cases"]: continue
    c = S["cases"][f"xi_a{a}"]
    ax.plot(c["W_t"], c["W"], color=COL[a], label=f"a = {a}")
ax.plot(tm[2::3], Wm[2::3], "o", ms=3, mfc="white", mec=ACC, mew=0.9, label="a = 2, route (S)")
ax.set_xlim(0, 1.2); ax.set_ylim(0, 150); ax.set_xlabel("t"); ax.set_ylabel("W_a(t) = gamma'/(2 gamma)"); ax.legend(fontsize=7, ncol=2)
ax.set_title("Superpotential", fontsize=9, color=INK)
for ax, sgn, name in ((axs[1], -1, "V_+ = W² − W'  (channel A_a)"), (axs[2], +1, "V_- = W² + W'  (channel B_a)")):
    ax.plot(tc, Wc ** 2 + sgn * Wp, color=COL["0.5"])
    ax.plot(tc, Wc ** 2, color="#aaaaaa", lw=1.0, ls="--")
    ax.set_yscale("symlog", linthresh=10); ax.set_xlim(0, 0.7); ax.set_xlabel("t"); ax.set_title("a = 2: " + name, fontsize=9, color=INK)
    ax.axvline(math.log(2) / 2, color="#bbbbbb", lw=0.6, ls=":"); ax.axvline(math.log(3) / 2, color="#bbbbbb", lw=0.6, ls=":")
    ax.text(0.03, 0.93, "solid: potential;  dashed: W²", transform=ax.transAxes, fontsize=7, color="#555555")
fig.savefig(os.path.join(FIG, "fig3_superpotential_schroedinger.png")); plt.close(fig)
json.dump({"t_mid": tm.tolist(), "W_mid": Wm.tolist(), "t": tc.tolist(), "W": Wc.tolist(), "Wprime": Wp.tolist(),
           "V_plus": (Wc ** 2 - Wp).tolist(), "V_minus": (Wc ** 2 + Wp).tolist()}, open(os.path.join(D, "schroedinger_a2_from_S.json"), "w"), indent=1)

# Fig 4: string density rho(x) = gamma^2 against the fraction of the string length
fig, ax = plt.subplots(figsize=(7.2, 4.0))
for a in AS:
    if f"xi_a{a}" not in S["cases"]: continue
    r, t, lg, L = top(f"xi_a{a}")
    x = np.array(r["profile"]["x"]); Ls = float(r["qprime0"])
    k = len(t) - 3
    ax.plot(1 - x[:k] / Ls, 2 * lg[:k] / math.log(10), color=COL[a], label=f"a = {a}")
ax.set_xscale("log"); ax.set_xlim(1, 1e-12); ax.set_ylim(0, 60)
ax.set_xlabel("1 − x/L   (remaining fraction of the string length L = q_a'(0))"); ax.set_ylabel("log10 rho(x),  rho = gamma²")
ax.set_title("Krein string  −phi'' = z² rho(x) phi  of E_a: mass density against position", fontsize=9, color=INK)
ax.legend(fontsize=8, ncol=2)
fig.savefig(os.path.join(FIG, "fig4_string_density.png")); plt.close(fig)

# Fig 5: controls
def ctrl(name):
    p = os.path.join(D, name)
    return json.load(open(p)) if os.path.exists(p) else None
c = ctrl("control_disp_g17.5_d0.3.json")
if c:
    rows = {r["a"]: r for r in c["rows"]}
    pick = [a for a in ("0.31", "0.29999", "0.25", "0.1") if a in rows]
    fig, axs = plt.subplots(1, len(pick), figsize=(3.1 * len(pick), 3.4), sharey=True)
    for ax, a in zip(np.atleast_1d(axs), pick):
        r = rows[a]; k = np.arange(1, len(r["l"]) + 1)
        l = np.array(r["l"]); m = np.array(r["m"])
        ax.plot(k, np.sign(l) * np.log10(1 + np.abs(l) / 1e-8), "o-", ms=3, lw=0.8, color="#3182bd", label="lengths l_k")
        ax.plot(k, np.sign(m) * np.log10(1 + np.abs(m) / 1e-8), "s-", ms=3, lw=0.8, color="#e08214", label="masses m_k")
        ax.axhline(0, color="#555555", lw=0.8)
        ax.set_title(f"a = {a}  ({'positive' if r['first_negative_step'] is None else 'negative at step %d' % r['first_negative_step']})", fontsize=9, color=INK)
        ax.set_xlabel("step k of the continued fraction")
    np.atleast_1d(axs)[0].set_ylabel("sign · log10(1 + |value|/1e-8)"); np.atleast_1d(axs)[0].legend(fontsize=7, loc="upper left")
    fig.suptitle("Control: zeta zeros 1, 2 replaced by the off-line quadruple ±17.5 ± 0.3 i.  Lumped Hamiltonian of E_a, zeros of A_a up to 120", fontsize=9, y=1.02)
    fig.savefig(os.path.join(FIG, "fig5_control_displaced.png")); plt.close(fig)

# Fig 6: validation: (M) - (S) at a = 2 and self-convergence
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
ax = axs[0]
lv = sorted(set(r["Lam"] for r in S["a2_M_vs_S"]))
greys = ["#bdbdbd", "#969696", "#636363", "#252525"]
for L, cc in zip(lv, greys[-len(lv):]):
    rr = [r for r in S["a2_M_vs_S"] if r["Lam"] == L]
    ax.plot([r["t"] for r in rr], [abs(r["ln_gamma_M_minus_S"]) for r in rr], "o-", ms=3, color=cc, label=f"zeros up to {L}")
ax.plot([r["t"] for r in Srows], [abs(r["rel_change_gamma"]) + 1e-17 for r in Srows], color=ACC, lw=1.0, label="(S) change under refinement")
ax.set_yscale("log"); ax.set_xlabel("t"); ax.set_ylabel("|ln gamma_M − ln gamma_S|"); ax.set_title("a = 2: string route (M) against determinant route (S)", fontsize=9, color=INK); ax.legend(fontsize=7)
ax = axs[1]
for a in AS:
    c = S["cases"].get(f"xi_a{a}")
    if not c or len(c["Lams"]) < 2: continue
    key = f"ln_gamma_L{c['Lams'][-2]}_minus_top"
    tt = [r["t"] for r in c["table"] if r.get(key) is not None and not math.isnan(r[key])]
    dd = [abs(r[key]) / abs(r["ln_gamma"]) for r in c["table"] if r.get(key) is not None and not math.isnan(r[key])]
    ax.plot(tt, dd, "o-", ms=3, color=COL[a], label=f"a = {a}")
ax.set_yscale("log"); ax.set_xlabel("t"); ax.set_ylabel("relative change of ln gamma_a(t)")
ax.set_title("Self-convergence: halving the height of the zero window", fontsize=9, color=INK); ax.legend(fontsize=7, ncol=2)
fig.savefig(os.path.join(FIG, "fig6_validation.png")); plt.close(fig)

# Fig 7: trace-normed eigenvalues
fig, ax = plt.subplots(figsize=(7.2, 3.8))
for a in AS:
    if f"xi_a{a}" not in S["cases"]: continue
    r, t, lg, L = top(f"xi_a{a}")
    msk = t < 0.6
    ax.plot(t[msk], -np.log1p(np.exp(2 * lg[msk])) / math.log(10), color=COL[a], label=f"a = {a}")
ax.set_xlabel("t"); ax.set_ylabel("log10 of the smaller eigenvalue 1/(1+gamma²)")
ax.set_title("Trace-normed Hamiltonian diag(1, gamma²)/(1+gamma²): smaller eigenvalue (the larger is 1 minus it)", fontsize=9, color=INK)
ax.legend(fontsize=8, ncol=2)
fig.savefig(os.path.join(FIG, "fig7_trace_normed_eigenvalue.png")); plt.close(fig)
print("figures written to", FIG)

# Fig 8: zoom at t = (1/2) ln 2 and (1/2) ln 3: a * gamma_a(t) for small a and the limit, two truncation heights
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
for ax, n in zip(axs, (2, 3)):
    t0 = math.log(n) / 2
    for tag, lab, col, a in (("xi_a2", "a = 2", COL["2"], 2.0), ("xi_a0.5", "a = 0.5", COL["0.5"], 0.5), ("xi_a0.1", "a = 0.1", COL["0.1"], 0.1), ("xi0", "a → 0 limit", "#000000", 1.0)):
        for L, ls in ((2000, ":"), (4000, "-")):
            p = os.path.join(SRV, f"{tag}_L{L}.json")
            if not os.path.exists(p): continue
            r = json.load(open(p)); pr = r["profile"]; g = np.array(pr["gamma"]); t = np.array(pr["t"]) + CE * float(r["l0_tail"]) * g[1]
            m = np.abs(t - t0) < 0.03
            ref = np.interp(t0 - 0.03, t, np.log(g))
            ax.plot(t[m], (np.log(g[m]) - ref) / math.log(10), ls, color=col, lw=1.3 if ls == "-" else 0.9, label=lab if ls == "-" else None)
    ax.axvline(t0, color="#999999", lw=0.7, ls="--")
    ax.set_xlabel("t"); ax.set_title(f"near t = ½ ln {n} = {t0:.4f}", fontsize=9, color=INK)
axs[0].set_ylabel("log10 [gamma_a(t) / gamma_a(t0 − 0.03)]"); axs[0].legend(fontsize=8)
fig.suptitle("Profile at the first two thresholds (solid: zeros up to 4000; dotted: up to 2000)", fontsize=9, y=1.0)
fig.savefig(os.path.join(FIG, "fig8_threshold_zoom.png")); plt.close(fig)
