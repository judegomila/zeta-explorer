"""Kernel-energy identity T5(a) on the lumped string of route (M):
   pi K_a(z,z) = sum_k ( l_k |A_k|^2 + m_k |B_k|^2 ) + pi J_end,   every term >= 0 when l_k, m_k >= 0.
(A,B) start from the true (A_a(z), B_a(z))/E_a(z); a mass m acts by A -> A + z m B, a length l by B -> B - z l A.
The remainder pi J_k = Im(conj(A_k) B_k)/Im z is tracked; with the truncated string it does not reach 0 exactly.
usage: energy_check.py <profile.json> <a> <re z> <im z> ..."""
import sys, json, mpmath as mp
mp.mp.dps = 60
def xi(s): return mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
def run(path, a, z):
    r = json.load(open(path)); a = mp.mpf(a)
    E = xi(mp.mpf(1) / 2 + a - 1j * z); Es = xi(mp.mpf(1) / 2 - a - 1j * z)
    A = (E + Es) / 2 / E; B = 1j * (E - Es) / 2 / E
    y = z.imag
    piK = (1 - abs(Es / E) ** 2) / (4 * y)
    J = lambda: (mp.conj(A) * B).imag / y
    assert abs(J() - piK) < 1e-40
    l0 = mp.mpf(r["l0_tail"])
    S = l0 * abs(A) ** 2; B = B - z * l0 * A
    best = (J(), 0, S); neg = 0; hist = []
    for k in range(r["N"]):
        m = mp.mpf(r["m"][k]); l = mp.mpf(r["l"][k])
        tm = m * abs(B) ** 2; A = A + z * m * B
        tl = l * abs(A) ** 2; B = B - z * l * A
        S += tm + tl
        j = J()
        if k % 100 == 0: hist.append((k + 1, float(S / piK), float(j / piK)))
        if abs(j) < abs(best[0]): best = (j, k + 1, S)
        if abs(j) > 1e6 * piK: break   # recessive solution lost (float64 lumps): stop
    return {"file": path.split("/")[-1], "a": float(a), "z": [float(z.real), float(z.imag)], "piK_over_absE2": float(piK),
            "sum_over_piK_at_min_remainder": float(best[2] / piK), "min_abs_remainder_over_piK": float(abs(best[0]) / piK),
            "step_of_min_remainder": best[1], "history_(step, S/piK, J/piK)": hist}
out = []
path, a = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
for i in range(0, len(args), 2):
    res = run(path, a, mp.mpc(args[i], args[i + 1])); out.append(res); print(res, flush=True)
json.dump(out, open(sys.argv[1].replace(".json", "_energy_check.json").replace("server/", ""), "w"), indent=1)
