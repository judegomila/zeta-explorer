"""Zeros of A_a(t)=Re xi(1/2+a+it) and B_a(t)=Im xi(1/2+a+it) on a window [T0,T1].
Usage: bridge_zeros.py a T0 T1 step out.npz
Method: w(t) = zeta(s) * exp(i*theta_a(t)), s = 1/2+a+it, theta_a(t) = Im log[pi^(-s/2) Gamma(s/2) s (s-1)/2]
(xi(s) = |g(s)| w(t), so Re w, Im w have the zeros of A_a, B_a). python-flint acb, 64 bits. Grid scan, unwrapped phase,
sign changes refined by Brent (xtol 1e-11). Smooth unfolding x = theta_a(t)/pi."""
import sys, math, numpy as np, flint
from flint import acb, arb
from scipy.optimize import brentq
flint.ctx.prec = 64
a = float(sys.argv[1]); T0 = float(sys.argv[2]); T1 = float(sys.argv[3]); step = float(sys.argv[4]); out = sys.argv[5]
LOGPI = math.log(math.pi)
def theta(t):
    s = acb(0.5 + a, t)
    return float((s/2).lgamma().imag) - 0.5*t*LOGPI + math.atan2(t, 0.5 + a) + math.atan2(t, a - 0.5)
def w(t):
    z = acb(0.5 + a, t).zeta(); th = theta(t)
    return complex(float(z.real), float(z.imag))*complex(math.cos(th), math.sin(th))
ts = np.arange(T0, T1 + step/2, step)
ws = np.array([w(float(t)) for t in ts])
ph = np.unwrap(np.angle(ws)); dph = np.diff(ph)
info = dict(a=a, T0=T0, T1=T1, step=step, n_grid=len(ts), min_dphase=float(dph.min()), max_dphase=float(dph.max()),
            n_negative_dphase=int((dph <= 0).sum()), total_phase_over_pi=float((ph[-1]-ph[0])/math.pi))
def refine(part):
    f = (lambda t: w(t).real) if part == 'A' else (lambda t: w(t).imag)
    v = ws.real if part == 'A' else ws.imag
    idx = np.nonzero(np.sign(v[:-1])*np.sign(v[1:]) < 0)[0]
    return np.array([brentq(f, float(ts[i]), float(ts[i+1]), xtol=1e-11, rtol=1e-15) for i in idx])
zA = refine('A'); zB = refine('B')
xA = np.array([theta(t) for t in zA])/math.pi; xB = np.array([theta(t) for t in zB])/math.pi
info.update(nA=len(zA), nB=len(zB))
import json
np.savez(out, zA=zA, zB=zB, xA=xA, xB=xB, info=json.dumps(info))
print(json.dumps(info))
