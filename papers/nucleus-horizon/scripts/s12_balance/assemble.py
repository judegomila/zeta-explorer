"""Collects constants, checks the small-eps expansions, the exact jitter/vacuum/displacement identity (E1), the mean drift of the count,
and runs PSLQ.  Output data/summary.json and a printed report."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, flint, mpmath
from flint import arb
from mpmath import mp, mpf
mp.dps = 34; flint.ctx.prec = 200
D = '../data/'
C = json.load(open(_P(D + 'constants.json'))); S = {}
def load(kind, a, r):
    L = [l.split() for l in open(_P(f'{D}{kind}_a{a}_lo_{r}.txt'))]
    return [arb(x[0]) for x in L], [arb(x[1]) for x in L]
def F(x): return float(x)
for a in ('2', '1', '0.5', '0.25'):
    c = {k: mpf(v) for k, v in C[a].items()}; af = float(a); s = {}
    lim = {r['eps']: r for r in json.load(open(_P(f'{D}limits_xi_a{a}.json')))['rows']}
    # (1) small-eps expansion of D_t: D_t(eps) = P + Q_HK - (c/pi) log eps + sum_{k: ak<1} (C_k/pi) b Gamma(1-b) sin(pi b/2) eps^(b-1) + o(1)
    chk = []
    for eps in (1e-8, 1e-12, 1e-16, 1e-20):
        for nm, sg in (('A', 1), ('B', -1)):
            val = mpf(lim[eps]['t_' + nm]); e = mpf(eps); sing = -c['c_' + nm]/mp.pi*mp.log(e); k = 1
            while af*k < 1 - 1e-12:
                b = mpf(a)*k; Ck = ((-1)**(k + 1) if sg == 1 else -1)*(2*mp.pi)**b/k
                sing += Ck/mp.pi*b*mp.gamma(1 - b)*mp.sin(mp.pi*b/2)*e**(b - 1); k += 1
            chk.append(dict(eps=eps, rail=nm, D_t=mp.nstr(val, 25), minus_singular=mp.nstr(val - sing, 25), const=mp.nstr(c['D_t_HK_' + nm], 25), diff=float(val - sing - c['D_t_HK_' + nm])))
    s['expansion_check_t'] = chk
    s['t_lz_limit_minus_P'] = float(mpf(lim[1e-20]['t_lz']) - c['P_a'])
    s['u_lz_limit'] = lim[1e-20]['u_lz']
    if 0 in lim:
        z = lim[0]; s['D_u0'] = dict(A=z['uz_A'], B=z['uz_B'], lz=z['uz_lz'], A_cas=mp.nstr(mpf(z['uz_A']) - mpf(z['uz_lz']), 30), B_cas=mp.nstr(mpf(z['uz_B']) - mpf(z['uz_lz']), 30))
        s['D_t0_ray_minus_realaxis'] = dict(A=float(mpf(z['tz_A']) - c['D_t_HK_A']), B=float(mpf(z['tz_B']) - c['D_t_HK_B']))
    # (2) E1: J(eps) - exp(-eps u0) f0^2 = -2 A(eps) + 2 D_S(eps);  A(eps) = (C(eps) + exp(-eps u0) f0)/eps
    u0 = arb(0) if af > 0.5 else (arb(0.5) if af == 0.5 else arb(1)); e1 = []
    for r, alpha, cc, first in (('A', arb(0.5), arb(0), 0), ('B', arb(0), arb(-0.5), 1)):
        ts, us = load('xi', a, r); f0 = -u0 - cc
        for eps in (0.01, 0.02, 0.04):
            e = arb(eps); DS = arb(0); J = arb(0); A = arb(0); prev = u0
            def anti2(x, u): return (-e*u).exp()*(-x*x/e + 2*x/e**2 - 2/e**3)
            def anti1(x, u): return (-e*u).exp()*(-x/e + 1/e**2)
            for i, u in enumerate(us):
                n = i + first; DS += (n + alpha - u)*(-e*u).exp()
                k = arb(i) - cc                      # N = i on the segment (prev, u):  f = i - c - u
                J += anti2(k - u, u) - anti2(k - prev, prev); A += anti1(k - u, u) - anti1(k - prev, prev); prev = u
            J = e*J
            lhs = J - (-e*u0).exp()*f0*f0; rhs = -2*A + 2*DS
            Aex = (arb(lim[eps]['cnt_' + r]) + (-e*u0).exp()*f0)/e
            e1.append(dict(rail=r, eps=eps, J_abel=J.str(20, radius=False), A=A.str(25, radius=False), D_S=DS.str(25, radius=False), E1_residual=F(lhs - rhs), A_minus_exact=F(A - Aex),
                           D_u_direct_minus_formula=None))
    s['E1'] = e1
    # (3) mean drift of f over t in [2000, 10000]: prediction -+ sin(pi a/2) (t/2pi)^(-a)/pi
    dr = {}
    for r, cc, sg in (('A', 0.0, 1), ('B', -0.5, -1)):
        ts, us = load('xi', a, r); tf = [F(x) for x in ts]; uf = [F(x) for x in us]
        i0 = next(i for i, t in enumerate(tf) if t >= 2000); num = 0.0; pred = 0.0
        for i in range(i0, len(uf) - 1):
            # count on (u_i, u_{i+1}) is i+1 for A (zeros indexed from 0) and i+1 for B (first zero has index 0 in file)
            k = i + 1 - cc; lo = k - uf[i]; hi = k - uf[i+1]; num += (lo*lo - hi*hi)/2
            tm = 0.5*(tf[i] + tf[i+1]); pred += -sg*math.sin(math.pi*af/2)*(tm/(2*math.pi))**(-af)/math.pi*(uf[i+1] - uf[i])
        Ltot = uf[-1] - uf[i0]; dr[r] = dict(mean_f=num/Ltot, predicted=pred/Ltot)
    s['drift'] = dr
    S[a] = s
# control constants
ctrl = {}; root = json.load(open(_P(D + 'ctrl_root.json')))
for a in ('2', '1', '0.5'):
    z = [r for r in json.load(open(_P(f'{D}limits_gam_a{a}.json')))['rows'] if r['eps'] == 0][0]
    cB = mpf(z['tz_B']) - (mpf(root[a]['two_Re_tc']) if a in root else 0)
    ctrl[a] = dict(D_t_A=z['tz_A'], D_t_B=mp.nstr(cB, 30), D_u_A=z['uz_A'], D_u_B=z['uz_B'], tz_B_formula=z['tz_B'])
S['control'] = ctrl
# PSLQ
ps = {}
for a in ('2',):
    c = {k: mpf(v) for k, v in C[a].items()}; z = S[a]['D_u0']; J = mpf(1)/12 + c['v_a']
    basis = [mpf(1), c['v_a'], c['log_zeta_sigma'], c['primesum_log2'], c['primesum_log2']/mp.pi, c['log_zeta_sigma']/mp.pi, mp.log(2*mp.pi)]
    names = ['1', 'v_a', 'S1=sum L/(n^s log n)', 'S2=sum L/(n^s log^2 n)', 'S2/pi', 'S1/pi', 'log 2pi']
    tg = {'vac_u_A': mpf(z['A']), 'vac_u_B': mpf(z['B']), 'vac_u_A + J': mpf(z['A']) + J, 'vac_u_B + J': mpf(z['B']) + J, 'vac_u_A + vac_u_B': mpf(z['A']) + mpf(z['B']),
          'vac_u_A - vac_u_B': mpf(z['A']) - mpf(z['B']), 'D_u_lz (first-order prime part)': mpf(z['lz']), 'Cas_u_A': mpf(z['A_cas']), 'Cas_u_B': mpf(z['B_cas']),
          'D_t_A': c['D_t_HK_A'], 'D_t_B': c['D_t_HK_B'], 'Q_A': c['Q_HK_A'], 'Q_B': c['Q_HK_B'], 'Vac_t_HK_A + J': c['Vac_t_HK_A'] + J, 'Vac_t_HK_B + J': c['Vac_t_HK_B'] + J,
          'D_t_A + J': c['D_t_HK_A'] + J, 'D_t_B + J': c['D_t_HK_B'] + J}
    for nm, x in tg.items():
        mp.dps = 28
        try: rel = mpmath.pslq([x] + basis, maxcoeff=1000, maxsteps=200000)
        except Exception as ex: rel = str(ex)
        mp.dps = 34
        ps[nm] = dict(value=mp.nstr(x, 28), relation=rel)
S['pslq_a2'] = dict(basis=['x'] + names, results=ps)
json.dump(S, open(_P(D + 'summary.json'), 'w'), indent=1)
for a in ('2', '1', '0.5', '0.25'):
    s = S[a]; print('=== a =', a); print(' t_lz - P', s['t_lz_limit_minus_P'], ' u_lz', s['u_lz_limit'], s.get('D_u0'), s.get('D_t0_ray_minus_realaxis'))
    for r in s['expansion_check_t']: print('  ', r)
    for r in s['E1']: print('  ', r)
    print('  drift', s['drift'])
print(json.dumps(S['control'], indent=1)); print(json.dumps(S['pslq_a2'], indent=1))
