"""Tracer flows in the fixed field xi (the Observatory's 'phase' and 'relax' modes, uncapped):
   ds/du = (-alpha + i beta) * conj(xi'/xi(s)),   s = sigma + i t.
Near a simple zero rho: dr/du = -alpha/r, dphi/du = beta/r^2 (sink plus vortex: the draining-bathtub field).
Checks: r^2 linear in u with slope -2 alpha; phi against ln r with slope -beta/alpha; sign of the sigma-velocity."""
import os, json, numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 18
def q(s):
    s = mp.mpc(s)
    return complex(1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s, derivative=1)/mp.zeta(s))
rho = 0.5 + 1j*float(mp.im(mp.zetazero(1)))
out = {}; tracks = {}
for (al, be, s0) in [(1.0, 0.0, 1.4 + 12.5j), (1.0, 2.0, 0.9 + 14.3j), (1.0, 5.0, 0.7 + 14.0j), (0.0, 1.0, 0.8 + 14.13j)]:
    def rhs(u, y):
        w = (-al + 1j*be)*np.conj(q(y[0] + 1j*y[1])); return [w.real, w.imag]
    ev = lambda u, y: abs(y[0] + 1j*y[1] - rho) - 1e-3
    ev.terminal = True
    sol = solve_ivp(rhs, [0, 40 if al > 0 else 3.0], [s0.real, s0.imag], events=ev, rtol=1e-9, atol=1e-11, max_step=0.02)
    s = sol.y[0] + 1j*sol.y[1]; r = np.abs(s - rho); ph = np.unwrap(np.angle(s - rho)); u = sol.t
    key = 'a%g_b%g_s%s' % (al, be, s0); tracks[key] = np.vstack([u, s.real, s.imag])
    res = dict(alpha=al, beta=be, start=str(s0), captured=bool(sol.t_events[0].size), u_end=float(u[-1]))
    m = r < 0.15
    if al > 0 and m.sum() > 10:
        res['slope_r2_vs_u'] = float(np.polyfit(u[m], r[m]**2, 1)[0]); res['expected'] = -2*al
        res['slope_phi_vs_lnr'] = float(np.polyfit(np.log(r[m]), ph[m], 1)[0]); res['expected_phi'] = -be/al
        res['sigma_monotone_decreasing'] = bool(np.all(np.diff(s.real[s.real > 0.5 + 1e-6]) < 1e-12)) if be == 0 else None
    if al == 0:
        res['r_min'] = float(r.min()); res['r_max'] = float(r.max()); res['turns'] = float((ph[-1]-ph[0])/(2*np.pi))
        res['period_small_circle_pred'] = float(2*np.pi*r[0]**2/be)
    out[key] = res; print(res, flush=True)
np.savez(os.path.join(D, 'tracers.npz'), **tracks)
json.dump(out, open(os.path.join(D, 'tracers.json'), 'w'), indent=1)
