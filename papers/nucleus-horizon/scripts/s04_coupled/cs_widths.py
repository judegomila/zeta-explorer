#!/usr/bin/env python
"""Reduced widths of m_a = B_a/A_a = tan(phi_a), phi_a(t) = arg xi(1/2+a+it).
Poles: A_a(t_n)=0 (phi = pi/2 mod pi).  Reduced width gamma_n^2 = -Res m_a = 1/phi_a'(t_n),
phi_a'(t) = Re xi'/xi(1/2+a+it).
usage: cs_widths.py a T0 T1 step out.json
"""
import sys, json, math
from flint import acb, acb_series, arb, ctx
ctx.prec = 100
a = float(sys.argv[1]); T0 = float(sys.argv[2]); T1 = float(sys.argv[3]); h = float(sys.argv[4]); outp = sys.argv[5]
LOGPI = math.log(math.pi)

def parts(t):
    """returns (theta_G, zeta value complex, G'/G real part, zeta'/zeta real part) at s=1/2+a+it"""
    s = acb(arb(0.5) + arb(a), arb(t))
    zs = acb_series([s, 1], prec=2).zeta()
    z0, z1 = zs[0], zs[1]
    lg = (s/2).lgamma()
    thG = float((s.log() + (s-1).log()).imag) - 0.5*t*LOGPI + float(lg.imag)
    dG = 1/s + 1/(s-1) - 0.5*LOGPI + (s/2).digamma()/2
    dz = z1/z0
    return thG, complex(float(z0.real), float(z0.imag)), float(dG.real), float(dz.real)

def cosphi_and_dphi(t):
    thG, z, dG, dz = parts(t)
    ph = thG + math.atan2(z.imag, z.real)
    return math.cos(ph), ph, dG, dz

ts = []; cs = []; n = int(round((T1-T0)/h))
sum_dz = 0.0; sum_dz2 = 0.0; sum_d = 0.0; mind = 1e9; mind_t = None; cnt = 0
grid_dump = []
for i in range(n+1):
    t = T0 + i*h
    if t == 0: t = 1e-9
    c, ph, dG, dz = cosphi_and_dphi(t)
    ts.append(t); cs.append(c)
    sum_dz += dz; sum_dz2 += dz*dz; sum_d += dG+dz; cnt += 1
    if dG+dz < mind: mind = dG+dz; mind_t = t
    if i % 4 == 0 and len(grid_dump) < 4000: grid_dump.append([t, dG, dz])
poles = []
for i in range(n):
    if cs[i] == 0 or cs[i]*cs[i+1] < 0:
        # bisection on cos(phi) then Newton on phi
        lo, hi, clo = ts[i], ts[i+1], cs[i]
        for _ in range(8):
            mid = 0.5*(lo+hi); cm = cosphi_and_dphi(mid)[0]
            if clo*cm <= 0: hi = mid
            else: lo, clo = mid, cm
        t = 0.5*(lo+hi)
        for _ in range(6):
            c, ph, dG, dz = cosphi_and_dphi(t)
            # distance of ph to nearest pi/2 + k pi
            d = (ph - math.pi/2) % math.pi
            if d > math.pi/2: d -= math.pi
            step = d/(dG+dz)
            t -= step
            if abs(step) < 1e-13: break
        c, ph, dG, dz = cosphi_and_dphi(t)
        poles.append([t, dG, dz])
res = dict(a=a, T0=T0, T1=T1, step=h, n_grid=cnt, n_poles=len(poles),
           grid_mean_dzeta=sum_dz/cnt, grid_var_dzeta=sum_dz2/cnt-(sum_dz/cnt)**2, grid_mean_dphi=sum_d/cnt,
           grid_min_dphi=mind, grid_min_dphi_t=mind_t, poles=poles, grid_sample=grid_dump)
json.dump(res, open(outp, 'w'))
print(a, T0, T1, 'poles', len(poles), 'var dz', res['grid_var_dzeta'], 'min dphi', mind, mind_t)
