#!/usr/bin/env python
"""Test S2: Arb refinement (128 bits) of the zeros of the Davenport-Heilbronn function found by s2_dh_zeros.py, and T*(a).
f(s) = ((1 - i k) L(s,chi) + (1 + i k) L(s,chibar))/2, chi mod 5, chi(2) = i.  Newton iteration with a central-difference derivative;
reports |f| at the refined point and at a point 1e-6 away.  Reads ../data/rev1129/s2/*.json, writes ../data/rev1129/s2.json."""
import os, json, glob, math
from flint import acb, arb, ctx, dirichlet_char
ctx.prec = 128
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'data', 's14_path', 'rev1129')
K = (arb(10) - 2 * arb(5).sqrt()).sqrt() - 2; K = K / (arb(5).sqrt() - 1)
C1 = dirichlet_char(5, 2); C2 = dirichlet_char(5, 3)
def f(s): return (acb(1, -K) * C1.l(s) + acb(1, K) * C2.l(s)) / 2
def refine(re, im):
    s = acb(re, im); h = arb(10) ** -12
    for _ in range(30):
        v = f(s); d = (f(s + h) - f(s - h)) / (2 * h); st = v / d
        s = acb(arb(s.real.mid() - st.real.mid()), arb(s.imag.mid() - st.imag.mid()))
        if float(abs(st).mid()) < 1e-28: break
    return s
zs = []; scans = []
for fn in sorted(glob.glob(os.path.join(D, 's2', 'dh*.json'))):
    d = json.load(open(fn)); scans.append(dict(file=os.path.basename(fn), T1=d['T1'], T2=d['T2'], step=d['step'], sigma0=d['sigma0'], winding=d['winding'], zeros=len(d['zeros']), ambiguous_steps=d['ambiguous_steps']))
    for z in d['zeros']:
        s = refine(z['re'], z['im']); re = float(s.real.mid()); im = float(s.imag.mid())
        if any(abs(re - w['re']) + abs(im - w['im']) < 1e-6 for w in zs): continue
        zs.append(dict(re=re, im=im, displacement=re - 0.5, re_str=s.real.mid().str(20, radius=False), im_str=s.imag.mid().str(20, radius=False),
                       abs_f=float(abs(f(s)).mid()), abs_f_nearby=float(abs(f(s + arb(10) ** -6)).mid())))
zs.sort(key=lambda z: z['im'])
scan_top = {0.87: max([s['T2'] for s in scans if abs(s['sigma0'] - 0.87) < 1e-9], default=0), 0.90: max([s['T2'] for s in scans], default=0)}
tstar = {}
for a in (0.37, 0.40, 0.45, 0.49, 0.50):
    c = [z for z in zs if z['displacement'] > a]
    tstar[str(a)] = dict(first=c[0] if c else None, searched_to=(scan_top[0.87] if a < 0.40 else scan_top[0.90]))
# staircase: T*(a) = ordinate of the first zero with displacement above a.  Valid for a >= 0.37 where the line 0.87 was scanned
# (ordinates up to scan_top[0.87]) and for a >= 0.40 above that (line 0.90).
stairs = []; cur = 0.37
for z in zs:
    lo = cur if z['im'] <= scan_top[0.87] else max(cur, 0.40)
    if z['displacement'] > lo:
        stairs.append(dict(a_from=lo, a_to=z['displacement'], T=z['im'], re_str=z['re_str'], im_str=z['im_str'])); cur = z['displacement']
dev = max(abs(s['winding'] - s['zeros']) for s in scans)
out = dict(scans=scans, zeros=zs, tstar=tstar, stairs=stairs, max_winding_minus_count=dev, scan_top_087=scan_top[0.87], scan_top=scan_top[0.90], max_displacement=max(zs, key=lambda z: z['displacement']) if zs else None)
json.dump(out, open(os.path.join(D, 's2.json'), 'w'), indent=1)
for z in zs: print('%s + %s i   b = %.9f   |f| = %.1e  (%.1e at distance 1e-6)' % (z['re_str'], z['im_str'], z['displacement'], z['abs_f'], z['abs_f_nearby']))
print(json.dumps(stairs, indent=1)); print('max |winding - count|', dev, scan_top)
