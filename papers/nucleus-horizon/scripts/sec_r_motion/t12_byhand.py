"""Part 4/5: a rotation added by hand. Differential shift alpha between the archimedean and the prime rail:
G_alpha(s) = gamma(s) zeta(s + i alpha), gamma(s) = (1/2) s (s-1) pi^(-s/2) Gamma(s/2);  E(z) = G(1/2 + a - i z).
alpha = 0 is xi. For alpha != 0 the zeros of zeta are only translated, but G has no functional equation.
Reports max |E#(z)/E(z)| over a grid in the upper half-plane and the minimum of the real-axis delay."""
import os, json, numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 20
def G(s, al): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s + 1j*al)
def logderiv(s, al): return 1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s + 1j*al, derivative=1)/mp.zeta(s + 1j*al)
out = []
for a in [0.5, 0.25]:
    for al in [0.0, 0.5, 2.0, 5.0, -5.0]:
        mx = 0.0; at = None
        for c in [0.05, 0.2, 0.5, 1.0, 2.0, 4.0]:
            for t in np.arange(-40.13, 40.01, 0.5):
                z = mp.mpc(t, c)
                E = G(mp.mpf(1)/2 + a - 1j*z, al); Es = mp.conj(G(mp.mpf(1)/2 + a - 1j*mp.conj(z), al))
                r = float(abs(Es)/abs(E))
                if r > mx: mx, at = r, (c, float(t))
        tg = np.arange(-40, 40.01, 0.1)
        dl = [float(2*mp.re(logderiv(mp.mpf(1)/2 + a + 1j*mp.mpf(t), al))) for t in tg]
        i = int(np.argmin(dl))
        out.append(dict(a=a, alpha=al, max_ratio=mx, at_c_t=at, min_delay=dl[i], at_t=float(tg[i])))
        print(out[-1], flush=True)
json.dump(out, open(os.path.join(D, 'byhand.json'), 'w'), indent=1)
