"""Controls with zeros off the line: loss of positivity of the canonical-system (string) construction.
usage: control_run.py disp:<g0>:<delta> <Lam> <out.json> a1 a2 ...     or   control_run.py dh <Lam> <out.json> a1 a2 ...
For every a: real zeros of A_a in (0,Lam] with residues w = 1/phi' (Arb), non-real zeros of A_a in a box around the
window (mpmath: winding number + Newton), Stieltjes string of the truncated q_a, signs of l_k, m_k;
min of phi' on the grid; min of K_a(z,z) on a small grid in C_+ near the off-line zero."""
import sys, json, math
import mpmath as mp
from flint import arb, acb, ctx
import xi_lib
from xi_lib import DHFunc, DisplacedXi, XiFunc, zeros_and_weights
from string_cf import string_from_poles_complex, to_float, relrad
mp.mp.dps = 30
func, Lam, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3]
alist = sys.argv[4:]
def xi_mp(s): return mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
if func.startswith("disp:"):
    _, g0s, ds = func.split(":")
    g1, g2 = mp.zetazero(1).imag, mp.zetazero(2).imag
    g0, dl = mp.mpf(g0s), mp.mpf(ds)
    def Xi_c(z):
        z2 = z * z
        R = (z2 - (g0 + 1j * dl) ** 2) * (z2 - (g0 - 1j * dl) ** 2) / ((z2 - g1 ** 2) * (z2 - g2 ** 2))
        return xi_mp(mp.mpf(1) / 2 + 1j * z) * R
    def mk(a): return DisplacedXi(a, mp.nstr(g1, 38), mp.nstr(g2, 38), g0s, ds)
    centre, delta = g0, dl
    box = (float(g0) - 9.0, float(g0) + 9.0)
elif func == "dh":
    s5 = mp.sqrt(5); kap = (mp.sqrt(10 - 2 * s5) - 2) / (s5 - 1)
    chi = [0, 1, 1j, -1j, -1]; chib = [0, 1, -1j, 1j, -1]
    def xi_dh(s):
        f = (1 - 1j * kap) / 2 * mp.dirichlet(s, chi) + (1 + 1j * kap) / 2 * mp.dirichlet(s, chib)
        return (5 / mp.pi) ** (s / 2) * mp.gamma((s + 1) / 2) * f
    def Xi_c(z): return xi_dh(mp.mpf(1) / 2 + 1j * z)
    def mk(a): return DHFunc(a)
    rho = mp.findroot(lambda s: xi_dh(s), mp.mpc(0.808517, 85.699348))
    centre, delta = rho.imag, rho.real - mp.mpf(1) / 2
    box = (float(centre) - 6.0, min(float(centre) + 6.0, Lam))
else:
    raise SystemExit("func")
out = {"func": func, "Lam": Lam, "offline_zero_height": mp.nstr(centre, 20), "offline_displacement": mp.nstr(delta, 20), "rows": []}
print("off-line zero: height", centre, "displacement", delta, flush=True)
for a_s in alist:
    a = mp.mpf(a_s)
    A = lambda z: (Xi_c(z + 1j * a) + Xi_c(z - 1j * a)) / 2
    B = lambda z: 1j * (Xi_c(z + 1j * a) - Xi_c(z - 1j * a)) / 2
    F = mk(a_s)
    zs, info, _ = zeros_and_weights(F, Lam, h0=0.02)
    lam = [z[0] for z in zs]; w = [1 / z[1] for z in zs]
    nreal_box = sum(1 for v in lam if box[0] < float(v.mid()) < box[1])
    # winding number of A on the rectangle box x [-H, H]
    H = float(delta) + 2.0
    def wind():
        pts = []
        n1, n2 = (300, 120) if func == "dh" else (1500, 500)
        for k in range(n1): pts.append(mp.mpc(box[0] + (box[1] - box[0]) * k / n1, -H))
        for k in range(n2): pts.append(mp.mpc(box[1], -H + 2 * H * k / n2))
        for k in range(n1): pts.append(mp.mpc(box[1] - (box[1] - box[0]) * k / n1, H))
        for k in range(n2): pts.append(mp.mpc(box[0], H - 2 * H * k / n2))
        vals = [A(p) for p in pts]; vals.append(vals[0])
        tot = 0.0; mx = 0.0
        for k in range(len(pts)):
            d = float(mp.arg(vals[k + 1] / vals[k])); tot += d; mx = max(mx, abs(d))
        return tot / (2 * math.pi), mx
    if float(centre) < Lam:
        wn, mxinc = wind()
        ncomplex = int(round(wn)) - nreal_box
    else:
        wn, mxinc, ncomplex = None, None, 0   # off-line zero outside the window: only the real poles below Lam are used
    cz = []
    if ncomplex > 0:
        seeds = [mp.mpc(float(centre) + dx, dy) for dx in (-1.5, -0.75, -0.3, 0, 0.3, 0.75, 1.5) for dy in (0.05, 0.15, 0.3, 0.6, 1.0)]
        for sd in seeds:
            try:
                r = mp.findroot(A, sd, tol=1e-25, maxsteps=60)
            except Exception:
                continue
            if abs(r.imag) < 1e-12 or not (box[0] < r.real < box[1]) or abs(r.imag) > H: continue
            if r.imag < 0: r = mp.conj(r)
            if all(abs(r - c) > 1e-10 for c in cz): cz.append(r)
    cw = [-B(c) / mp.diff(A, c) for c in cz]
    N = len(lam) + 2 * len(cz)
    r = string_from_poles_complex(lam, w, [(mp.nstr(c.real, 30), mp.nstr(c.imag, 30)) for c in cz],
                                  [(mp.nstr(c.real, 30), mp.nstr(c.imag, 30)) for c in cw], bits=6 * N + 800)
    l = [to_float(v) for v in r["l"]]; m = [to_float(v) for v in r["m"]]
    negw = [(float(lam[i].mid()), float(w[i].mid())) for i in range(len(lam)) if float(w[i].mid()) < 0]
    # kernel diagonal K_a(z,z) = (|E(z)|^2 - |E#(z)|^2)/(4 pi Im z), normalised by |E(z)|^2: (1-|Theta|^2)/(4 pi y)
    kmin = None
    for dx in (-0.2, -0.1, -0.03, 0.0, 0.03, 0.1, 0.2):
        for y in (0.02, 0.05, 0.1, 0.2, 0.4):
            z = mp.mpc(centre + dx, y)
            E = Xi_c(z + 1j * a); Es = Xi_c(z - 1j * a)
            val = float((1 - abs(Es / E) ** 2) / (4 * mp.pi * y))
            if kmin is None or val < kmin[0]: kmin = (val, float(z.real), float(z.imag))
    row = {"a": a_s, "n_real_zeros": len(lam), "n_negative_weights": len(negw), "negative_weights": negw,
           "winding_number_box": wn, "max_phase_step": mxinc, "n_real_in_box": nreal_box, "n_nonreal_pairs_found": len(cz),
           "nonreal_zeros": [(mp.nstr(c.real, 15), mp.nstr(c.imag, 15)) for c in cz], "nonreal_residues": [mp.nstr(c, 12) for c in cw],
           "min_phi_prime_grid": info["min_dphi_grid"], "argmin": info["argmin_dphi_grid"], "phase_count": info["phase_count"],
           "N_string": N, "n_negative_l": sum(1 for v in l if v < 0), "n_negative_m": sum(1 for v in m if v < 0),
           "first_negative_step": next((k + 1 for k in range(N) if l[k] < 0 or m[k] < 0), None),
           "cf_worst_rel_radius": max(max(relrad(v) for v in r["l"]), max(relrad(v) for v in r["m"])),
           "min_K_over_absE2": kmin, "l": l, "m": m}
    out["rows"].append(row)
    print({k: v for k, v in row.items() if k not in ("l", "m")}, flush=True)
    json.dump(out, open(outp, "w"))
