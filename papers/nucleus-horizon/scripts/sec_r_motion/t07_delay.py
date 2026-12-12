"""Part 2: the time delay tau_a(t) = 2 Re xi'/xi(1/2 + a + i t) read as a slowness along the line.
Profiles, the integral over one resonance, the total integral up to T, and the Schwarzschild comparison."""
import os, json, numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 25
def L(s):   # xi'/xi
    return 1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s, derivative=1)/mp.zeta(s)
def tau(a, t): return float(2*mp.re(L(mp.mpf(1)/2 + a + 1j*mp.mpf(t))))
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
AS = [0.5, 0.25, 0.05, 0.01]
ts = np.arange(10.0, 40.0001, 0.01)
prof = {('a%g' % a): np.array([tau(a, t) for t in ts]) for a in AS[:3]}
np.savez(os.path.join(D, 'delay_profiles.npz'), ts=ts, **prof)
g = [float(mp.im(mp.zetazero(k))) for k in range(1, 31)]
out = {'zeros': g[:5]}
rows = []
T = 100.0     # between zero 29 (98.83) and zero 30 (101.32)
N_T = sum(1 for x in g if x < T)
for a in AS:
    # total integral of tau_a over [0, T] = 2 (phi_a(T) - phi_a(0)), phi continuous; integrate numerically
    pts = [0.0] + sorted(set([x for x in g if x < T] + [x + 5*a for x in g if x + 5*a < T] + [x - 5*a for x in g if 0 < x - 5*a < T])) + [T]
    tot = float(mp.quad(lambda t: 2*mp.re(L(mp.mpf(1)/2 + a + 1j*t)), pts))
    peak = tau(a, g[0])
    # integral across the first zero, window +-1
    one = float(mp.quad(lambda t: 2*mp.re(L(mp.mpf(1)/2 + a + 1j*t)), [g[0]-1, g[0]-5*min(a, 0.19), g[0], g[0]+5*min(a, 0.19), g[0]+1]))
    lor = 4*float(mp.atan(1/mp.mpf(a)))        # integral of 2a/((t-g)^2+a^2) over +-1
    rows.append(dict(a=a, total_0_T=tot, two_pi_N=2*np.pi*N_T, peak_at_g1=peak, two_over_a=2/a, window_pm1=one, lorentz_pm1=lor,
                     mean_formula=float(mp.quad(lambda t: mp.log(t/(2*mp.pi)), [2*mp.pi, T]))))
    print(rows[-1], flush=True)
out['T'] = T; out['N_T'] = N_T; out['rows'] = rows
# Schwarzschild: coordinate time for radial infall from r0 = 3 r_s to r_s (1 + delta), in units of r_s/c, light ray:
# t = (r0 - r) + ln((r0 - 1)/(r - 1)); model: integral of tau_a from g1 - 1 to g1 - delta (delta = distance to the zero)
cmp = []
for dl in [0.5, 0.1, 0.01, 0.001, 1e-4]:
    schw = (3 - (1 + dl)) + float(mp.log(2/dl))
    row = dict(delta=dl, schwarzschild_null=schw)
    for a in [0.25, 0.05, 0.01]:
        row['model_a%g' % a] = float(mp.quad(lambda t: 2*mp.re(L(mp.mpf(1)/2 + a + 1j*t)), [g[0]-1, g[0]-0.2, g[0]-dl]))
    cmp.append(row); print(row, flush=True)
out['approach'] = cmp
json.dump(out, open(os.path.join(D, 'delay.json'), 'w'), indent=1)
