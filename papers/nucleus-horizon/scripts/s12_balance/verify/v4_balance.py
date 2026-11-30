"""Own analysis of point sets: jitter energy, Steiner identity, one-point and two-point regularised energies.
All sums are heat-kernel regularised in the unfolded variable: g(r) = r exp(-eps r)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance'), ('out/', 's12_balance/verify/out'), ('', 's12_balance/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, sys, numpy as np
V = {1: 0.00908190385831664, 2: 0.001824129739382002, 3: 0.00042044224087297940}
out = {}

def jitter(x, lo, hi):
    """exact mean, variance of F = N - (u - lo) on [lo, hi] (N counts points in (lo, u]); also F at mid-jump for each point"""
    p = x[(x > lo) & (x < hi)]
    e = np.concatenate(([lo], p, [hi])); k = np.arange(len(e) - 1)          # N = k on (e_k, e_{k+1})
    A = k - (e[:-1] - lo); B = k - (e[1:] - lo)                              # F at left/right end of each piece (slope -1)
    L = hi - lo
    m = np.sum((A + B) / 2 * (e[1:] - e[:-1])) / L
    m2 = np.sum((A**3 - B**3) / 3) / L
    Fmid = (np.arange(1, len(p) + 1) - 0.5) - (p - lo) - m
    return m, m2 - m * m, Fmid, p

def Gint(r, eps):  # int_0^r s e^{-eps s} ds
    return (1 - np.exp(-eps * r) * (1 + eps * r)) / eps**2

def E_at(y, x, eps):
    """E_eps(y) = sum_{x_n > y} (x_n - y) e^{-eps (x_n - y)} - 1/eps^2 for an array of origins y"""
    res = np.empty(len(y)); idx = np.searchsorted(x, y, side="right")
    for i, (yy, j) in enumerate(zip(y, idx)):
        r = x[j:] - yy
        res[i] = np.sum(r * np.exp(-eps * r)) - 1 / eps**2
    return res

def twopoint(x, lo, hi, epss, src=None, label=""):
    """rung average of E over points of src (default x) in (lo,hi); exact origin average; boundary term; residual of
       sum_m E(x_m) - int E dy - [E F] + int F^2 = -int F(y) int g''(r) F(y+r) dr dy -> 0 (mean-zero F)"""
    if src is None: src = x
    L = hi - lo
    mS, JS, FmidS, pS = jitter(src, lo, hi)
    mX, JX, _, _ = jitter(x, lo, hi)
    rows = []
    for eps in epss:
        assert x[-1] - hi > 30 / eps, (label, eps, x[-1] - hi)
        Er = E_at(pS, x, eps)
        xa = x[x > lo]
        orig = (np.sum(Gint(xa - lo, eps) - Gint(np.maximum(xa - hi, 0), eps)) - L / eps**2) / L
        Eb = E_at(np.array([lo, hi]), x, eps)
        # F of the source set at the window ends (mean removed): F(lo+) = -m, F(hi-) = len(p) - L - m
        bnd = (Eb[1] * (len(pS) - L - mS) - Eb[0] * (-mS)) / L
        rows.append(dict(eps=eps, rung_avg=float(np.sum(Er) / L), origin_avg=float(orig), boundary=float(bnd)))
    return dict(label=label, L=L, n=len(pS), J_src=JS, J_x=JX, rows=rows)

def report(d, target, name):
    r = d["rows"]
    print(f"  {d['label']}: n={d['n']} J={d['J_src']:.9f}  target {name} = {target:.9f}")
    cs = []
    for q in r:
        c = q["rung_avg"] - q["origin_avg"] - q["boundary"]
        cs.append(c)
        print(f"    eps={q['eps']:<6} rung avg {q['rung_avg']:+.9f}  origin avg {q['origin_avg']:+.2e}  boundary {q['boundary']:+.2e}  corrected {c:+.9f}  corrected - target {c - target:+.2e}")
    if len(r) >= 2:
        e1, e2 = r[-2]["eps"], r[-1]["eps"]
        ex = (cs[-1] * e1**2 - cs[-2] * e2**2) / (e1**2 - e2**2)
        print(f"    eps^2-extrapolated corrected {ex:+.9f}   minus target {ex - target:+.2e}")
        d["extrap"] = ex; d["extrap_minus_target"] = ex - target
    d["target"] = target
    return d

# ---------- rails: own zeros ----------
for a, win in ((2, "hi"), (1, "hi"), (2, "lo"), (1, "lo"), (3, "lo")):
    z = np.load(_P(f"out/z_a{a}_{win}.npz"))
    uA, uB, SA, SB = z["A_u"], z["B_u"], z["A_S"], z["B_S"]
    if win == "lo":
        lo = uA[np.searchsorted(z["A_t"], 2000.0)] - 0.25; epss = (0.04, 0.02)
    else:
        lo = uA[0] - 0.25; epss = (0.04, 0.02, 0.01)
    hiJ = min(uA[-1], uB[-1]) - 0.25
    hi = lo + (6000.0 if win == "lo" else 8000.0)
    print(f"\n=== xi rail a={a} window {win}: u in [{lo:.2f}, {hi:.2f}] for two-point, [{lo:.2f}, {hiJ:.2f}] for jitter; v_a={V[a]:.10f}, 1/12+v_a={1/12+V[a]:.10f}")
    rec = {}
    for nm, x, S in (("A", uA, SA), ("B", uB, SB)):
        m, J, Fmid, p = jitter(x, lo, hiJ)
        sel = (x > lo) & (x < hiJ)
        steiner = J - (1/12 + np.mean(Fmid**2) * len(p) / (hiJ - lo))
        print(f"  rail {nm}: J = {J:.9f}  J-(1/12+v_a) = {J-1/12-V[a]:+.2e}  var S at rungs = {np.var(S[sel]):.9f} (v_a {V[a]:.9f})  mean S at rungs {np.mean(S[sel]):+.2e}  Steiner residual {steiner:+.1e}")
        rec[nm] = dict(J=J, varS=float(np.var(S[sel])), steiner=float(steiner))
    for nm, x in (("A", uA), ("B", uB)):
        d = twopoint(x, lo, hi, epss, label=f"two-point, rail {nm}")
        rec["two_" + nm] = report(d, -d["J_src"], "-J(window)")
        print(f"    same, against -(1/12+v_a): {d.get('extrap', float('nan')) + 1/12 + V[a]:+.2e}")
    d = twopoint(uA, lo, hi, epss, src=uB, label="rail A seen from rungs of B")
    mA, JA, _, _ = jitter(uA, lo, hi); mB, JB, _, _ = jitter(uB, lo, hi)
    cross = (JA + JB) / 2 - 1/8
    rec["cross"] = report(d, -cross, "-<F_A F_B> = 1/8-(J_A+J_B)/2")
    print(f"    1/24 - v_a = {1/24 - V[a]:+.9f}")
    out[f"xi_a{a}_{win}"] = rec

# ---------- one-point (origin u = 0), own zeros t <= 10^4 ----------
print("\n=== one-point unfolded sums D_u(eps) = sum u_n exp(-eps u_n) - 1/eps^2 from own zeros (t <= 1e4)")
for a in (2, 3, 1):
    z = np.load(_P(f"out/z_a{a}_lo.npz")); rec = {}
    for nm in ("A", "B"):
        u = z[nm + "_u"]; vals = {}
        for eps in (0.04, 0.02, 0.01, 0.005):
            vals[eps] = float(np.sum(u * np.exp(-eps * u)) - 1 / eps**2)
        rec[nm] = vals
        print(f"  a={a} rail {nm}: " + "  ".join(f"eps={e}: {v:+.10f}" for e, v in vals.items()) + f"   (tail weight exp(-eps u_max) at eps=0.005: {math.exp(-0.005*u[-1]):.1e})")
    out[f"onepoint_a{a}"] = rec

# ---------- controls ----------
print("\n=== controls")
rng = np.random.default_rng(20261124)
n = np.arange(0, 40000, dtype=float)
ctrl = {}
# perfect ladder
ctrl["ladder"] = twopoint(n + 1.0, 100.25, 8100.25, (0.04, 0.02, 0.01), label="perfect ladder")
# periodic random set: 9 points per period 9
base = np.sort(rng.uniform(0, 9, 9)); per = (base[None, :] + 9 * np.arange(4000)[:, None]).ravel()
ctrl["periodic_random"] = twopoint(per, 90.0, 90.0 + 9 * 900, (0.04, 0.02, 0.01), label="random periodic set (9 points, period 9)")
# quasi-periodic displacement
dq = 0.2 * np.sin(0.7 * n + 0.4) + 0.1 * np.cos(math.sqrt(3) * n)
ctrl["quasi"] = twopoint(n + 1.0 + dq, 100.25, 8100.25, (0.04, 0.02, 0.01), label="ladder + quasi-periodic displacement")
# independent Gaussian displacement, sd 0.1
ctrl["iid"] = twopoint(np.sort(n + 1.0 + 0.1 * rng.standard_normal(len(n))), 100.25, 30100.25, (0.04, 0.02, 0.01), label="ladder + independent Gaussian displacement sd 0.1")
for k, d in ctrl.items(): report(d, -d["J_src"], "-J(window)")
# one-point for the quasi-periodic set: prediction -1/12 + A - v/2, A = Abel sum of dq_n (weights exp(-eps (n+1)))
x = n + 1.0 + dq
one = {eps: float(np.sum(x * np.exp(-eps * x)) - 1 / eps**2) for eps in (0.02, 0.01, 0.005, 0.0025)}
ex = one[0.0025] * 2 - one[0.005]
Aabel = 0.2 * (np.exp(0.4j) / (1 - np.exp(0.7j))).imag + 0.1 * (1 / (1 - np.exp(1j * math.sqrt(3)))).real
v = 0.2**2 / 2 + 0.1**2 / 2
print(f"  one-point, quasi-periodic set: D(eps) {one}  linear extrapolation {ex:+.8f};  -1/12 + A - v/2 = {-1/12 + Aabel - v/2:+.8f};  -J = {-(1/12+v):+.8f}")
ctrl["quasi_onepoint"] = dict(D=one, extrap=ex, pred=-1/12 + Aabel - v/2, minusJ=-(1/12 + v))
# Davenport-Heilbronn rails (zeros stored by the numerics investigation; analysis here)
for nm in ("A", "B"):
    dat = np.loadtxt(_P(f"../data/dh_a0.5_lo2500_{nm}.txt")); t, u = dat[:, 0], dat[:, 1]
    lo = u[np.searchsorted(t, 500.0)] - 0.25; hi = u[np.searchsorted(t, 1500.0)]
    d = twopoint(u, lo, hi, (0.08, 0.04), label=f"Davenport-Heilbronn a=1/2 rail {nm}, t in [500,1500]")
    ctrl["dh_" + nm] = report(d, -d["J_src"], "-J(window)")
out["controls"] = ctrl
json.dump(out, open(_P("out/v4_balance.json"), "w"), indent=1, default=float)
