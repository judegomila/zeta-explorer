"""Zeros of the rails A (phi = pi(n+1/2)) and B (phi = pi n) on (T0, T1].
Usage: rail_zeros.py kind a T0 T1 step digits out_prefix
Grid scan at 64 bits (unwrapped phase), Brent to 1e-12, then Newton at high precision (digits+12) on Re w / Im w.
Writes out_prefix_{A,B}.txt : columns  t  u=theta_a(t)/pi   (digits significant decimals), and out_prefix.json (info)."""
import sys, math, json, time, numpy as np, flint
from flint import arb, acb
from scipy.optimize import brentq
import blib
kind = sys.argv[1]; a = float(sys.argv[2]); T0 = float(sys.argv[3]); T1 = float(sys.argv[4]); step = float(sys.argv[5])
digits = int(sys.argv[6]); out = sys.argv[7]
t0 = time.time()
blib.setprec(64)
n = int(round((T1 - T0)/step)); ts = T0 + step*np.arange(n + 1)
if T0 == 0: ts[0] = 1e-9
ws = np.array([blib.wc(kind, a, float(t)) for t in ts])
ph = np.unwrap(np.angle(ws)); dph = np.diff(ph)
info = dict(kind=kind, a=a, T0=T0, T1=T1, step=step, min_dphase=float(dph.min()), max_dphase=float(dph.max()),
            n_negative_dphase=int((dph <= 0).sum()), phase_start=float(ph[0]), total_phase_over_pi=float((ph[-1]-ph[0])/math.pi))
prec = int((digits + 12)*3.33)
hstep = arb(10)**(-(digits//2 + 4))
def refine(part, v):
    idx = np.nonzero(np.sign(v[:-1])*np.sign(v[1:]) < 0)[0]
    res = []
    for i in idx:
        blib.setprec(64)
        f = (lambda t: blib.wc(kind, a, t).real) if part == 'A' else (lambda t: blib.wc(kind, a, t).imag)
        r = brentq(f, float(ts[i]), float(ts[i+1]), xtol=1e-12, rtol=1e-15)
        if digits > 14:
            blib.setprec(prec)
            x = arb(r)
            g = (lambda t: blib.w(kind, a, t).real) if part == 'A' else (lambda t: blib.w(kind, a, t).imag)
            for it in range(4):
                f0 = g(x); d = (g(x + hstep) - g(x - hstep))/(2*hstep)
                dx = (f0/d).mid(); x = (x - dx).mid()
                if abs(float(dx)) < 10.0**(-(digits + 4)): break
            u = (blib.theta(kind, a, x)/arb.pi()).mid()
            res.append((x.str(digits + 4, radius=False), u.str(digits + 6, radius=False)))
        else:
            u = float(blib.theta(kind, a, r))/math.pi
            res.append((repr(r), repr(u)))
    return res
for part, v in (('A', ws.real), ('B', ws.imag)):
    res = refine(part, v)
    with open(f'{out}_{part}.txt', 'w') as fh:
        for x, u in res: fh.write(f'{x} {u}\n')
    info['n' + part] = len(res)
info['seconds'] = time.time() - t0
json.dump(info, open(out + '.json', 'w'), indent=1); print(json.dumps(info))
