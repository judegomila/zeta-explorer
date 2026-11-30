import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, os
from mpmath import mp, mpf
mp.dps = 45
N = lambda x, k=32: mp.nstr(mpf(x), k)
post = json.load(open(_P('out/post.json')))
cond = {'xi': 1.0, 'disp': 1.0, 'dh': 5.0}
def pred(af, T, q):   # main term of int_0^T cos 2 phi_a
    return (2*math.pi/q)**af * T**(1-af) * (math.sin(math.pi*(1-af)/2)/(1-af) if af != 1 else math.pi/2)
def tailcorr(af, T, q):  # int_T^inf sin^2 phi / t^2 ~ 1/(2T) - (1/2)(2pi/q)^a sin(pi(1-a)/2) T^(-1-a)/(1+a)
    return 1/(2*T) - 0.5*(2*math.pi/q)**af*math.sin(math.pi*(1-af)/2)*T**(-1-af)/(1+af)
for name in ['xi', 'disp', 'dh']:
    fn = f'out/rails_{name}.json'
    if not os.path.exists(fn): continue
    d = json.load(open(fn)); I0 = mpf(d['0']['R_AA']); q = cond[name]
    print(f'\n##### {name}: I(0) = {N(I0, 40)}')
    print('| a | int A^2 | int B^2 | B/A ratio | (AA-BB)-I(0) |')
    for a in ['8', '4', '2', '1', '0.5', '0.25', '0.1', '0.01']:
        if a not in d: continue
        r = d[a]; AA = mpf(r['R_AA']); BB = mpf(r['R_BB'])
        print(f"| {a} | {N(AA)} | {N(BB)} | {N(BB/AA, 12)} | {N(AA-BB-I0, 3)} | sum {N(AA+BB)} | BB/a^2 {N(BB/mpf(a)**2, 14)}")
    print('| a | int AB\' | int(-A\'B) diff | int W | int AB/t | int W_m | int W_e | We/Wm |')
    for a in ['2', '1', '0.5', '0.25', '0.1']:
        if a not in d: continue
        r = d[a]; p = mpf(r['R_ABp']); m = mpf(r['R_mApB']); abt = mpf(r['R_ABt']); W = p + m
        print(f"| {a} | {N(p)} | {N(p-m, 3)} | {N(W)} | {N(abt)} | {N((W+abt)/8)} | {N((W-abt)/8)} | {N((W-abt)/(W+abt), 10)} |")
    print('| a | L_a | pi K00 = W_a(0) | K00 | K(ia,ia) | K(ia,ia)/K00 |')
    for a in ['32', '16', '8', '4', '2', '1', '0.5', '0.25', '0.1', '0.01']:
        r = post[name][a]
        print(f"| {a} | {N(r['L_a'])} | {N(r['W0'])} | {N(r['K00'])} | {N(r['K_ia_ia'])} | {N(r['K_ia_ia_over_K00'], 12)} | L_a/a {N(mpf(r['L_a'])/mpf(a), 12)}")
    print('| a | T | C(T)=int_0^T cos2phi | main term | C - main | 2J(T) + 2 tail | pi L_a | difference |')
    for a in ['2', '1', '0.5', '0.25', '0.1']:
        if a not in d: continue
        af = float(a); piL = mp.pi*mpf(post[name][a]['L_a'])
        for T, s in d[a]['snap'].items():
            T = float(T); Cv = mpf(s['C']); full = 2*mpf(s['J']) + 2*tailcorr(af, T, q)
            print(f"| {a} | {T:g} | {N(Cv, 30)} | {pred(af, T, q):.5f} | {float(Cv)-pred(af, T, q):+.4f} | {N(full, 12)} | {N(piL, 12)} | {N(full-piL, 4)} |")
print('\n##### long windows (xi)')
for a in ['2', '1', '0.5', '0.25', '0.1']:
    fn = f'out/longwin_{a}.json'
    if not os.path.exists(fn): continue
    d = json.load(open(fn)); af = float(a); piL = mp.pi*mpf(post['xi'][a]['L_a'])
    for T, s in d.items():
        T = float(T); Cv = float(mpf(s['C'])); full = 2*mpf(s['J']) + 2*tailcorr(af, T, 1.0)
        print(f"| {a} | {T:g} | {Cv:.6f} | {pred(af, T, 1.0):.6f} | {Cv-pred(af, T, 1.0):+.5f} | rails: even {T/2+Cv/2:.4f} odd {T/2-Cv/2:.4f} ratio {(T-Cv)/(T+Cv):.6f} | {N(full, 12)} | {N(piL, 12)} | {N(full-piL, 3)} |")
print('\n##### E_+-')
for name in ['xi', 'disp', 'dh']:
    fn = f'out/epm_{name}.json'
    if not os.path.exists(fn): continue
    for r in json.load(open(fn)):
        pk = post[name].get(r['a'], {})
        print(f"| {name} | a={r['a']} h={N(r['h'],4)} {('hf='+r['hfrac']) if 'hfrac' in r else ''} | t={r['t'][:9]} | E+ {N(r['E_plus'])} | E- {N(r['E_minus'])} | E-/E+ {r['ratio_minus_over_plus']:.6e} | relerr {r['rel_err']:.1e} | W_h/h {N(r['W_h_over_h'], 20)} | P_a(t,t) {N(r['P_a_tt'], 20)} |")
