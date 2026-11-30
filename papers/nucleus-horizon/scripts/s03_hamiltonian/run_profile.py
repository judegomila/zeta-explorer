"""Route (M) for E_a: zeros lam_n of A_a in (0, Lam], weights w_n = 1/phi'(lam_n), tail length
l_0 = q_a'(0) - sum 2 w_n/lam_n^2, Stieltjes string (l_k, m_k), lumped profile gamma_a(t).
usage: run_profile.py <func> <a> <Lam> <out.json> [h0] [extra...]
  func = xi | dh | disp:<g0>:<delta>   (disp: zeros 1,2 of zeta replaced by the quadruple +-g0 +- i delta)
"""
import sys, json, math, time
import mpmath as mp
from flint import arb, acb, ctx
import xi_lib
from xi_lib import XiFunc, DHFunc, DisplacedXi, zeros_and_weights
from string_cf import string_from_poles, to_float, relrad, profile

def make(func, a):
    if func == "xi": return XiFunc(a)
    if func == "dh": return DHFunc(a)
    if func.startswith("disp:"):
        _, g0, d = func.split(":")
        mp.mp.dps = 40
        return DisplacedXi(a, mp.nstr(mp.zetazero(1).imag, 38), mp.nstr(mp.zetazero(2).imag, 38), g0, d)
    raise SystemExit("unknown func")

def main():
    func, a, Lam, outp = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    h0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05
    t0 = time.time()
    if func == "xi0":
        # a -> 0 limit: q_a(z)/a -> -Xi'/Xi(z) = sum 1/(g_n - z): nodes = zeta zeros, unit weights (Nevanlinna iff RH)
        ctx.prec = xi_lib.PREC
        zs = []; n = 1
        while True:
            chunk = acb.zeta_zeros(n, 200)
            stop = False
            for z in chunk:
                if float(z.imag.mid()) > Lam: stop = True; break
                zs.append((z.imag, arb(1)))
            if stop: break
            n += 200
        info = {"n_zeros": len(zs), "phase_count": None, "min_dphi_grid": None}
        xs, phis, dps = [0.0], [0.0], [0.0]
        ctx.prec = 4 * xi_lib.PREC
        eps = arb("1e-30"); F0 = XiFunc(eps)
        _, ld0 = F0.unit_ld_arb(arb("1e-40"))
        qprime0 = ld0.real / eps             # xi''(1/2)/xi(1/2) = sum 2/g_n^2
        ctx.prec = xi_lib.PREC
    else:
        F = make(func, a)
        zs, info, (xs, phis, dps) = zeros_and_weights(F, Lam, h0=h0)
        ctx.prec = 3 * xi_lib.PREC
        _, ld0 = F.unit_ld_arb(arb("1e-25"))
        ctx.prec = xi_lib.PREC
        qprime0 = ld0.real                       # q_a'(0) = phi'(0)
    t1 = time.time()
    lam = [z[0] for z in zs]; dphi = [z[1] for z in zs]
    w = [1 / d for d in dphi]
    N = len(lam)
    neg = [i for i in range(N) if float(w[i].mid()) < 0]
    l0 = qprime0 - sum((2 * w[i] / (lam[i] * lam[i]) for i in range(N)), arb(0))
    res = {"func": func, "a": a, "Lam": Lam, "h0": h0, "N": N, "info": info, "qprime0": qprime0.str(30, radius=False),
           "l0_tail": l0.str(30, radius=False), "n_negative_weights": len(neg),
           "negative_weights": [(lam[i].str(25, radius=False), w[i].str(25, radius=False)) for i in neg],
           "lam": [v.str(32, radius=False) for v in lam], "w": [v.str(32, radius=False) for v in w],
           "max_input_rel_radius": max([relrad(v) for v in lam] + [relrad(v) for v in w]) if N else None,
           "time_zeros_s": t1 - t0}
    bits = 5 * N + 600
    pass
    r = string_from_poles(lam, w, bits)
    l = [to_float(v) for v in r["l"]]; m = [to_float(v) for v in r["m"]]
    res["cf_bits"] = bits
    res["cf_worst_rel_radius"] = max(max(relrad(v) for v in r["l"]), max(relrad(v) for v in r["m"]))
    res["l"] = l; res["m"] = m
    res["n_negative_l"] = sum(1 for v in l if v < 0); res["n_negative_m"] = sum(1 for v in m if v < 0)
    res["first_negative_step"] = next((k + 1 for k in range(N) if l[k] < 0 or m[k] < 0), None)
    res["sum_l_plus_l0_minus_qprime0"] = float((sum(r["l"], arb(0)) + arb(l0.mid()) - qprime0).mid()) if N else None
    res["profile"] = profile(float(l0.mid()), l, m)
    res["time_total_s"] = time.time() - t0
    # coarse phase samples for plots
    step = max(1, len(xs) // 4000)
    res["phase_samples"] = {"x": xs[::step], "phi": phis[::step], "dphi": dps[::step]}
    json.dump(res, open(outp, "w"))
    print(func, a, Lam, "N", N, "neg w", len(neg), "neg l/m", res["n_negative_l"], res["n_negative_m"], "l0", float(l0.mid()),
          "phase_count", info["phase_count"], "min phi'", info["min_dphi_grid"], "rad", res["cf_worst_rel_radius"],
          "t", round(res["time_total_s"], 1), flush=True)

if __name__ == "__main__":
    main()
