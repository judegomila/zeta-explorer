"""Prints the markdown tables of NUMERICS.md from data/*.json (plus two small extra checks: DH displacement variance; PSLQ re-test at 34 digits)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, glob, math, numpy as np, mpmath
from mpmath import mp, mpf
D = '../data/'
C = json.load(open(_P(D + 'constants.json'))); S = json.load(open(_P(D + 'summary.json')))
print('## jitter')
print('| set | window | rail | zeros | var f | block s.e. | 1/12+v_a | residual | Sigma2 avg/2 | Delta3(100) | Delta3(1000) | C(1/2) meas / pred | C(1) meas / pred |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for lab in ['xi_a2_lo', 'xi_a2_hi', 'xi_a1_lo', 'xi_a1_hi', 'xi_a0.5_lo', 'xi_a0.5_hi', 'xi_a0.25_lo', 'xi_a0.25_hi', 'gam_a2_lo', 'gam_a1_lo', 'dh_a0.5_lo2500']:
    try: j = json.load(open(_P(f'{D}jitter_{lab}.json')))
    except Exception as e: print('missing', lab); continue
    for r in 'AB':
        q = j['rails'][r]; pred = j['pred'] if lab.startswith('xi') else (1/12 if lab.startswith('gam') else float('nan'))
        d3 = q['delta3']; g = lambda k: f"{d3[k][0]:.6f}" if k in d3 else '-'
        ac = q['autocorr']; ap = q['autocorr_pred'] if lab.startswith('xi') else {k: float('nan') for k in ac}
        print(f"| {lab} | [{j['tlo']:.0f},{j['thi']:.0f}] | {r} | {q['n']} | {q['var_exact']:.7f} | {q['var_block_sem']:.1e} | {pred:.7f} | {q['var_exact']-pred:+.2e} | {q['half_sigma2_avg']:.6f} | {g('100')} | {g('1000')} | {ac['0.5'][1]:.6f} / {ap['0.5']:.6f} | {ac['1'][1]:.6f} / {ap['1']:.6f} |")
    print(f"| {lab} | | A x B | | cross lag 0: {j['cross_AB_lag0']:.7f} | | pred -1/24+v_a = {j['cross_AB_pred']:.7f} | {j['cross_AB_lag0']-j['cross_AB_pred']:+.2e} | | | | | |")
print('\n## sigma2(L)')
for lab in ['xi_a2_hi', 'xi_a1_hi', 'xi_a0.5_hi', 'xi_a0.25_hi', 'gam_a1_lo']:
    j = json.load(open(_P(f'{D}jitter_{lab}.json')))
    for r in 'AB': print('|', lab, '|', r, '|', ' | '.join(f"{v:.4f}" for v in j['rails'][r]['sigma2'].values()), '|', f"{j['rails'][r]['sigma2_Lavg_0_100']:.5f} |")
print('\n## constants')
for a in ('2', '1', '0.5', '0.25'):
    c = C[a]; print(a, {k: v[:24] for k, v in c.items() if 'check' not in k})
# DH: displacements at zeros
print('\n## DH displacement statistics, t in [500,2500]')
for r, al, first in (('A', 0.5, 0), ('B', 0.0, 1)):
    M = np.array([[float(x) for x in l.split()] for l in open(_P(D + f'dh_a0.5_lo2500_{r}.txt'))]); n = np.arange(len(M)) + first
    Sn = n + al - M[:, 1]; m = M[:, 0] >= 500
    print(r, 'mean S_n', Sn[m].mean(), 'mean S_n^2', (Sn[m]**2).mean(), '1/12 + var', 1/12 + Sn[m].var())
for a in ('2', '1', '0.5', '0.25'):
    for r, al, first in (('A', 0.5, 0), ('B', 0.0, 1)):
        M = np.array([[float(x) for x in l.split()] for l in open(_P(D + f'xi_a{a}_lo_{r}.txt'))]); n = np.arange(len(M)) + first
        Sn = n + al - M[:, 1]; m = M[:, 0] >= 2000
        print('xi', a, r, 'mean S_n', Sn[m].mean(), 'var S_n', Sn[m].var(), 'v_a', C[a]['v_a'][:12])
# PSLQ re-test: do the 28-digit "relations" survive at 34 digits?
mp.dps = 34
c = {k: mpf(v) for k, v in C['2'].items() if 'check' not in k}
basis = [mpf(1), c['v_a'], c['log_zeta_sigma'], c['primesum_log2'], c['primesum_log2']/mp.pi, c['log_zeta_sigma']/mp.pi, mp.log(2*mp.pi)]
print('\n## PSLQ re-test')
for nm, d in S['pslq_a2']['results'].items():
    rel = d['relation']
    if not isinstance(rel, list): print(nm, rel); continue
    x = mpf(d['value'])
    full = {'vac_u_A': S['2']['D_u0']['A'], 'vac_u_B': S['2']['D_u0']['B']}
    res = rel[0]*x + sum(rc*b for rc, b in zip(rel[1:], basis))
    print(f"| {nm} | {d['value'][:22]} | max coeff {max(abs(v) for v in rel)}, norm {math.sqrt(sum(v*v for v in rel)):.0f} | residual at 28 digits {mp.nstr(res, 3)} |")
