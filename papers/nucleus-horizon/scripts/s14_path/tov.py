#!/usr/bin/env python
"""Tolman-Oppenheimer-Volkoff sequences and fundamental radial modes for several cold equations of state.

Formulation (Lindblom 1992): independent variable h = int_0^p dp/(eps+p) (log of the enthalpy per baryon over its
surface value), which is zero at the surface, so the radius needs no pressure cut-off:
    dr/dh = -r (r - 2m) / (m + 4 pi r^3 p),      dm/dh = 4 pi r^2 eps dr/dh,
    dA/dh = 4 pi r^2 n (1 - 2m/r)^(-1/2) dr/dh   (baryon number).
Units inside: G = c = 1, length in km. p, eps in km^-2; n in km^-3.

Equations of state
  fng     : free degenerate neutron gas (Oppenheimer-Volkoff 1939)
  SLy, APR4, MPA1, H4 : piecewise polytropes of Read, Lackey, Owen, Friedman (2009), Tables II and III
  causal  : p = eps - eps_s (sound speed c at all densities, self-bound, surface energy density eps_s)
  SLy+c@x : SLy piecewise polytrope below baryon density x*n0, sound speed c above (n0 = 0.16 fm^-3)

Radial modes: Chandrasekhar's equation in the first-order form of Gondek, Haensel, Zdunik (1997) for
xi = Delta r / r and Delta P, integrated in h; the adiabatic index is that of the cold equation of state.

usage: tov.py out.json [modes]
"""
import sys, json, math, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

# ---- constants (cgs)
G = 6.67430e-8; c = 2.99792458e10; hbar = 1.054571817e-27; Msun = 1.98841e33
m_n = 1.67492750e-24; m_u = 1.66053907e-24; MeV = 1.602176634e-6; fm3 = 1e-39
KAP = G / c**2 * 1e10          # (g/cm^3) -> km^-2
MSUN_KM = G * Msun / c**2 / 1e5  # 1.4766 km
N0 = 0.16e39                   # cm^-3
RHO0 = N0 * m_u                # rest-mass density at n0, g/cm^3


class FNG:
    """Free neutron gas. x = k_F/(m c); e^h = sqrt(1+x^2)."""
    name = 'fng'
    def __init__(self):
        lam = hbar / (m_n * c)
        self.e0 = m_n / lam**3              # g/cm^3
        self.n0 = 1.0 / lam**3              # cm^-3
        self.breaks = []
    def state(self, h):
        x = math.sqrt(max(math.expm1(2 * h), 0.0))
        if x < 0.03:
            p = x**5 / (15 * math.pi**2) * (1 - 5 * x * x / 14 + 5 * x**4 / 24)
            eps = x**3 / (3 * math.pi**2) * (1 + 0.3 * x * x - 3 * x**4 / 56)
        else:
            s = math.sqrt(1 + x * x); ash = math.asinh(x)
            p = (x * (2 * x * x - 3) * s + 3 * ash) / (24 * math.pi**2)
            eps = (x * (2 * x * x + 1) * s - ash) / (8 * math.pi**2)
        n = x**3 / (3 * math.pi**2)
        dpde = x * x / (3 * (1 + x * x))
        gam = (eps + p) / p * dpde if p > 0 else 5.0 / 3.0
        return p * self.e0 * KAP, eps * self.e0 * KAP, n * self.n0 * 1e15, gam
    def h_of_rho(self, rho):   # rho = eps/c^2 in g/cm^3
        f = lambda h: self.state(h)[1] / KAP - rho
        return brentq(f, 1e-12, 5.0, xtol=1e-15)


CRUST = [(6.80110e-9, 1.58425, 0.0), (1.06186e-6, 1.28733, 2.44034e7),
         (5.32697e1, 0.62223, 3.78358e11), (3.99874e-8, 1.35692, 2.62780e12)]
PP = {'SLy': (34.384, 3.005, 2.988, 2.851), 'APR4': (34.269, 2.830, 3.445, 3.348),
      'MPA1': (34.495, 3.446, 3.572, 2.887), 'H4': (34.669, 2.909, 2.246, 2.144)}


class PPoly:
    """Piecewise polytrope p = K_i rho^Gamma_i (p in g/cm^3 c^2), eps = (1+a_i) rho + p/(Gamma_i-1)."""
    def __init__(self, name, n_causal=None):
        self.name = name if n_causal is None else '%s+c@%g' % (name, n_causal)
        lp1, g1, g2, g3 = PP[name]
        p1 = 10**lp1 / c**2
        r1, r2 = 10**14.7, 10**15.0
        K1 = p1 / r1**g1; K2 = p1 / r1**g2; K3 = K2 * r2**g2 / r2**g3
        Kc, gc, _ = CRUST[-1]
        r0 = (Kc / K1)**(1 / (g1 - gc))
        self.pieces = list(CRUST) + [(K1, g1, r0), (K2, g2, r1), (K3, g3, r2)]
        self.a = [0.0]
        for i in range(1, len(self.pieces)):
            k0, g0, _ = self.pieces[i - 1]; k, g, r = self.pieces[i]
            eps_prev = (1 + self.a[-1]) * r + k0 * r**g0 / (g0 - 1)
            self.a.append((eps_prev - k * r**g / (g - 1)) / r - 1)
        self.hb = [self._h_rho(i, self.pieces[i][2]) for i in range(1, len(self.pieces))]
        self.core_start = r0
        self.hm = None
        if n_causal is not None:
            rm = n_causal * RHO0
            self.hm = self.h_of_rho_rest(rm)
            pm, em, nm, _ = self._state_pp(self.hm)
            self.pm, self.em, self.nm = pm, em, nm
        self.breaks = [h for h in self.hb if (self.hm is None or h < self.hm)] + ([self.hm] if self.hm else [])
    def _h_rho(self, i, rho):
        k, g, _ = self.pieces[i]
        return math.log(1 + self.a[i] + g / (g - 1) * k * rho**(g - 1))
    def h_of_rho_rest(self, rho):
        i = max(j for j, (k, g, r) in enumerate(self.pieces) if rho >= r)
        return self._h_rho(i, rho)
    def _state_pp(self, h):
        i = 0
        for j, hb in enumerate(self.hb):
            if h >= hb: i = j + 1
        k, g, _ = self.pieces[i]
        y = (math.exp(h) - 1 - self.a[i]) * (g - 1) / (g * k)
        if y <= 0:
            return 0.0, 0.0, 0.0, g
        rho = y**(1 / (g - 1))
        p = k * rho**g; eps = (1 + self.a[i]) * rho + p / (g - 1)
        gam = g                      # (eps+p)/p dp/deps = Gamma_i for a polytrope in rho with eps as above
        return p * KAP, eps * KAP, rho / m_u * 1e15, gam
    def state(self, h):
        if self.hm is not None and h > self.hm:
            e2 = math.exp(2 * (h - self.hm))
            p = ((self.em + self.pm) * e2 - (self.em - self.pm)) / 2
            eps = p - self.pm + self.em
            return p, eps, self.nm * math.exp(h - self.hm), (eps + p) / p
        return self._state_pp(h)
    def h_of_rho(self, rho):       # rho = eps/c^2 in g/cm^3
        f = lambda h: self.state(h)[1] / KAP - rho
        return brentq(f, 1e-14, 3.0, xtol=1e-15)


class Causal:
    """p = eps - eps_s; e^{2h} = 1 + 2p/eps_s; n = n_s e^h with eps_s/n_s = m_u c^2."""
    name = 'causal'
    def __init__(self, rho_s=2.7e14):
        self.es = rho_s * KAP; self.ns = rho_s / m_u * 1e15; self.rho_s = rho_s; self.breaks = []
    def state(self, h):
        p = self.es * math.expm1(2 * h) / 2
        eps = p + self.es
        return p, eps, self.ns * math.exp(h), ((eps + p) / p if p > 0 else 1e30)
    def h_of_rho(self, rho):
        return 0.5 * math.log(2 * rho / self.rho_s - 1)


def tov(eos, hc, dense=False):
    pc, ec, nc, _ = eos.state(hc)
    d = hc * 1e-9
    r0 = math.sqrt(3 * d / (2 * math.pi * (ec + 3 * pc)))
    y0 = [r0, 4 * math.pi / 3 * ec * r0**3, 4 * math.pi / 3 * nc * r0**3]
    def rhs(h, y):
        r, m, A = y
        p, e, n, _ = eos.state(h)
        drdh = -r * (r - 2 * m) / (m + 4 * math.pi * r**3 * p)
        return [drdh, 4 * math.pi * r * r * e * drdh, 4 * math.pi * r * r * n / math.sqrt(1 - 2 * m / r) * drdh]
    pts = [hc - d] + sorted([b for b in eos.breaks if b < hc - d], reverse=True) + [0.0]
    y = y0; sols = []
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]
        s = solve_ivp(rhs, [a - 1e-15 * abs(a), b + (1e-15 * abs(b) if b > 0 else 0.0)], y, method='DOP853',
                      rtol=1e-11, atol=[1e-14, 1e-16, 1e40], dense_output=dense)
        y = s.y[:, -1]
        if dense: sols.append((a, b, s.sol))
    R, M, A = y
    out = dict(hc=hc, R_km=R, M_sun=M / MSUN_KM, A=A, rho_c=ec / KAP, n_c_fm3=nc * 1e-15 * 1e-39, p_c_cgs=pc / KAP * c**2,
               beta=M / R, z=1 / math.sqrt(1 - 2 * M / R) - 1, MB_sun=A * m_u / Msun)
    return (out, sols) if dense else out


def mode_residual(eos, hc, om2, st, hend_frac=1e-9, full=False):
    """Integrate the radial pulsation equations from the centre to p = hend (small); return Delta P there (scaled)."""
    R, M = st['R_km'], st['M_sun'] * MSUN_KM
    pc, ec, nc, gc = eos.state(hc)
    d = hc * 1e-9
    r0 = math.sqrt(3 * d / (2 * math.pi * (ec + 3 * pc)))
    enu_s = 1 - 2 * M / R
    def rhs(h, y):
        r, m, xi, dP = y
        p, e, n, gam = eos.state(h)
        drdh = -r * (r - 2 * m) / (m + 4 * math.pi * r**3 * p)
        Pp = (e + p) / drdh
        elam = 1 / (1 - 2 * m / r)
        emnu = math.exp(2 * h) / enu_s
        dxi = -(3 * xi + dP / (gam * p)) / r - Pp * xi / (p + e)
        ddP = xi * (om2 * elam * emnu * (p + e) * r - 4 * Pp) + xi * (Pp * Pp * r / (p + e) - 8 * math.pi * elam * (p + e) * p * r) \
            + dP * (Pp / (p + e) - 4 * math.pi * (p + e) * r * elam)
        return [drdh, 4 * math.pi * r * r * e * drdh, dxi * drdh, ddP * drdh]
    # stop where p = hend_frac * pc
    hend = brentq(lambda h: eos.state(h)[0] - hend_frac * pc, 1e-14, hc, xtol=1e-16)
    pts = [hc - d] + sorted([b for b in eos.breaks if hend < b < hc - d], reverse=True) + [hend]
    y = [r0, 4 * math.pi / 3 * ec * r0**3, 1.0, -3 * gc * pc]
    nodes = 0
    for k in range(len(pts) - 1):
        s = solve_ivp(rhs, [pts[k], pts[k + 1]], y, method='LSODA', rtol=1e-9, atol=[1e-12, 1e-14, 1e-10, 1e-12 * pc])
        nodes += int(np.sum(s.y[2, :-1] * s.y[2, 1:] < 0))
        y = s.y[:, -1]
    if full: return y[3] / pc, y[2], nodes
    return y[3] / pc


def fundamental(eos, hc, st, lo=-0.02, hi=0.06, nscan=33):
    """Lowest eigenvalue omega^2 (km^-2): first sign change of the surface residual scanning upward."""
    grid = np.linspace(lo, hi, nscan)
    f = [mode_residual(eos, hc, w, st) for w in grid]
    for i in range(len(grid) - 1):
        if f[i] * f[i + 1] < 0:
            w = brentq(lambda w: mode_residual(eos, hc, w, st), grid[i], grid[i + 1], xtol=1e-10)
            _, _, nodes = mode_residual(eos, hc, w, st, full=True)
            w2 = brentq(lambda w: mode_residual(eos, hc, w, st, hend_frac=1e-7), w - 2e-4, w + 2e-4, xtol=1e-10)
            return w, nodes, w2
    return None, None, None


def sequence(eos, rho_lo, rho_hi, npts):
    rows = []
    grid = np.linspace(math.log10(rho_lo), math.log10(rho_hi), npts)
    if isinstance(eos, Causal):      # spaced in log(rho_c/rho_s - 1) so that the low-mass end is resolved
        grid = np.log10(eos.rho_s * (1 + 10**np.linspace(-3.3, math.log10(rho_hi / eos.rho_s - 1), npts)))
    elif getattr(eos, 'hm', None) is not None:   # dense just above the matching density
        rm = eos.state(eos.hm)[1] / KAP
        grid = np.sort(np.concatenate([grid, np.log10(rm * (1 + 10**np.linspace(-3.5, -0.3, 60)))]))
    for lr in grid:
        try:
            hc = eos.h_of_rho(10**lr)
        except Exception as e:
            continue
        rows.append(tov(eos, hc))
    return rows


def maximum(eos, rows):
    M = [r['M_sun'] for r in rows]
    # last local maximum at high density (neutron-star branch)
    j = max(range(len(M)), key=lambda i: M[i] if rows[i]['rho_c'] > 3e14 else -1)
    lo, hi = rows[max(j - 1, 0)]['hc'], rows[min(j + 1, len(rows) - 1)]['hc']
    o = minimize_scalar(lambda h: -tov(eos, h)['M_sun'], bounds=(lo, hi), method='bounded', options={'xatol': 1e-7})
    return tov(eos, o.x)


def at_mass(eos, rows, Mt, mx):
    seg = [r for r in rows if 3e14 < r['rho_c'] < mx['rho_c']]
    for i in range(len(seg) - 1):
        if (seg[i]['M_sun'] - Mt) * (seg[i + 1]['M_sun'] - Mt) < 0:
            h = brentq(lambda h: tov(eos, h)['M_sun'] - Mt, seg[i]['hc'], seg[i + 1]['hc'], xtol=1e-10)
            return tov(eos, h)
    if seg and seg[-1]['M_sun'] < Mt < mx['M_sun']:
        h = brentq(lambda h: tov(eos, h)['M_sun'] - Mt, seg[-1]['hc'], mx['hc'], xtol=1e-10)
        return tov(eos, h)
    return None


def main():
    outp = sys.argv[1]; do_modes = len(sys.argv) > 2
    T0 = time.time(); out = {'constants': dict(G=G, c=c, hbar=hbar, Msun=Msun, m_n=m_n, m_u=m_u, MSUN_KM=MSUN_KM, RHO0=RHO0)}
    eoss = [(FNG(), 1e13, 1e17, 81), (PPoly('SLy'), 1e5, 6e15, 220), (PPoly('APR4'), 2e14, 6e15, 60),
            (PPoly('MPA1'), 2e14, 6e15, 60), (PPoly('H4'), 2e14, 6e15, 60),
            (Causal(2.7e14), 2.7e14 * 1.0005, 2.7e14 * 60, 80),
            (PPoly('SLy', 1.0), 2e14, 8e15, 70), (PPoly('SLy', 2.0), 2e14, 8e15, 70)]
    for eos, lo, hi, npts in eoss:
        rows = sequence(eos, lo, hi, npts)
        mx = maximum(eos, rows)
        e = dict(sequence=rows, max=mx)
        for Mt in (1.0, 1.4, 2.0):
            e['M%.1f' % Mt] = at_mass(eos, rows, Mt, mx)
        # compactness maximum on the stable branch is at the maximum mass (checked below by listing)
        if eos.name == 'SLy':
            # minimum mass of the neutron-star branch: local minimum of M between 1e13 and 3e14 g/cm^3
            seg = [r for r in rows if 2e13 < r['rho_c'] < 3.5e14]
            j = min(range(len(seg)), key=lambda i: seg[i]['M_sun'])
            o = minimize_scalar(lambda h: tov(eos, h)['M_sun'], bounds=(seg[max(j - 1, 0)]['hc'], seg[min(j + 1, len(seg) - 1)]['hc']),
                                method='bounded', options={'xatol': 1e-9})
            e['min'] = tov(eos, o.x)
            # white-dwarf-like maximum of the low-density branch (crust pieces of the fit; indicative only)
            seg = [r for r in rows if r['rho_c'] < 2e12]
            j = max(range(len(seg)), key=lambda i: seg[i]['M_sun'])
            e['low_density_max'] = seg[j]
        out[eos.name] = e
        print(eos.name, 'Mmax %.4f Msun  R %.3f km  rho_c %.3e  beta %.4f  z %.4f  A %.3e  MB %.3f' % (
            mx['M_sun'], mx['R_km'], mx['rho_c'], mx['beta'], mx['z'], mx['A'], mx['MB_sun']),
            '| R1.4', e['M1.4'] and round(e['M1.4']['R_km'], 3), '| t', round(time.time() - T0, 1), flush=True)
        if 'min' in e: print('   min', e['min'], '\n   lowmax', e['low_density_max'], flush=True)
    if do_modes:
        for eos in (PPoly('SLy'), FNG()):
            mx = out[eos.name]['max']
            fr = [0.25, 0.4, 0.55, 0.7, 0.8, 0.88, 0.94, 0.97, 0.985, 0.995, 1.0, 1.005, 1.015, 1.03, 1.06, 1.1, 1.2, 1.35]
            if eos.name == 'SLy':
                base = [out['SLy']['M%.1f' % m]['hc'] for m in (1.0, 1.4, 2.0)]
            else:
                base = []
            hcs = sorted(set([eos.h_of_rho(f * mx['rho_c']) for f in fr] + base))
            modes = []
            for hc in hcs:
                st = tov(eos, hc)
                w, nodes, w2 = fundamental(eos, hc, st)
                if w is None:
                    print('  no root', eos.name, st['rho_c']); continue
                om2_s = w * (c / 1e5)**2            # s^-2
                f_khz = math.sqrt(abs(om2_s)) / (2 * math.pi) / 1e3
                row = dict(st); row.update(om2_km2=w, om2_km2_cut1e7=w2, nodes=nodes, om2_s2=om2_s, f_kHz=(f_khz if w > 0 else -f_khz),
                           efold_ms=(1e3 / math.sqrt(-om2_s) if w < 0 else None))
                modes.append(row)
                print('  %s rho_c/rho_max %.3f M %.4f  om2 %.5e km^-2 (cut 1e-7: %.5e) nodes %d  f %.3f kHz' % (
                    eos.name, st['rho_c'] / mx['rho_c'], st['M_sun'], w, w2, nodes, row['f_kHz']), flush=True)
            # zero crossing of omega^2 in rho_c against the maximum-mass density
            for i in range(len(modes) - 1):
                if modes[i]['om2_km2'] > 0 > modes[i + 1]['om2_km2']:
                    a, b = modes[i], modes[i + 1]
                    t = a['om2_km2'] / (a['om2_km2'] - b['om2_km2'])
                    out[eos.name]['om2_zero_rho_c'] = a['rho_c'] + t * (b['rho_c'] - a['rho_c'])
            out[eos.name]['modes'] = modes
            print('  zero of om2 at rho_c =', out[eos.name].get('om2_zero_rho_c'), ' rho_c(Mmax) =', mx['rho_c'], flush=True)
    out['seconds'] = time.time() - T0
    json.dump(out, open(outp, 'w'), indent=1)
    print('wrote', outp, round(out['seconds'], 1), 's')


if __name__ == '__main__':
    main()
