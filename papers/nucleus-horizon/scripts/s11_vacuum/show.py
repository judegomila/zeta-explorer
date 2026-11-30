import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, sys, math
from mpmath import mp, mpf
mp.dps = 40
for name in sys.argv[1:]:
    d = json.load(open(_P(f'out/rails_{name}.json'))); I0 = 2*mpf(d['0']['R_AA']) / 2
    print('==', name, 'I(0)=', d['0']['R_AA'])
    for a, r in d.items():
        if a == '0': continue
        AA = mpf(r['R_AA']); BB = mpf(r['R_BB'])
        print(' a=', a, 'AA', mp.nstr(AA, 35), 'BB', mp.nstr(BB, 35), 'ratio BB/AA', mp.nstr(BB/AA, 12))
        print('    AA-BB-I0 =', mp.nstr(AA-BB-mpf(d['0']['R_AA']), 5), ' ABt', mp.nstr(mpf(r['R_ABt']), 30))
        if 'L_a' in r and r['snap']:
            print('    ABp', mp.nstr(mpf(r['R_ABp']), 35), ' ABp-mApB', mp.nstr(mpf(r['R_ABp'])-mpf(r['R_mApB']), 5))
            print('    L_a', r['L_a'][:36], 'K00', r['K00'][:36], 'K_ia_ia', r['K_ia_ia'][:36])
            af = float(a)
            for T, s in r['snap'].items():
                T = float(T); pred = (2*math.pi)**af * T**(1-af) * (math.sin(math.pi*(1-af)/2)/(1-af) if af != 1 else math.pi/2)
                J = mpf(s['J']); 
                print('    T', T, 'C', mp.nstr(mpf(s['C']), 30), 'pred', round(pred, 5), ' 2J+1/T', mp.nstr(2*J + 1/mpf(T), 12), 'pi L', mp.nstr(mp.pi*mpf(r['L_a']), 12), 'diff', mp.nstr(2*J+1/mpf(T)-mp.pi*mpf(r['L_a']), 4))
