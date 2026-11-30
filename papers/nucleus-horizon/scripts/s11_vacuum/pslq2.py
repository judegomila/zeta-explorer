import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
from mpmath import mp, mpf, pslq
mp.dps = 45
d = json.load(open(_P('out/rails_xi.json'))); p = json.load(open(_P('out/post.json')))
I0 = mpf(d['0']['R_AA']); print('I0', I0)
X0 = mp.mpf(1)/2*mpf('0.5')*(-mpf('0.5'))*mp.pi**(-mpf(1)/4)*mp.gamma(mpf(1)/4)*mp.zeta(mpf(1)/2)
names = ['1','pi','pi^2','log2','log_pi','gamma_E','zeta3','sqrt_pi','Gamma(1/4)^2','Xi(0)^2']
c = [mpf(1), mp.pi, mp.pi**2, mp.log(2), mp.log(mp.pi), mp.euler, mp.zeta(3), mp.sqrt(mp.pi), mp.gamma(0.25)**2, X0**2]
old = [-207, 23, -62, 80, 101, 85, -13, 10, 113, -46, 124]
print('residual of the 34-digit candidate at 45 digits:', sum(a*b for a, b in zip(old, [I0]+c)))
mp.dps = 38
r = pslq([I0]+c, tol=mpf(10)**-36, maxcoeff=10**6, maxsteps=10**6); print('pslq tol 1e-36:', r)
if r: print(' norm', mp.sqrt(sum(x*x for x in r)), 'expected chance norm for 11 terms at 36 digits ~ 10^(36/11) =', 10**(36/11))
print(json.dumps({k: v for k, v in p['residue_prediction'].items() if k != 'dh_offline_zeros'}, indent=1))
print([z['z'][0][:22] + ' + i ' + z['z'][1][:22] for z in p['residue_prediction']['dh_offline_zeros']])
