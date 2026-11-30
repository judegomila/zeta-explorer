"""Point values, rail split at real z, first zeros of A_a and B_a, residue prediction for the HB-dependent identity,
PSLQ.  Writes out/post.json."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math
from rlib import *
from mpmath import mp, mpf, pslq
mp.dps = 60
out = {}
H = arb(2)**(-110)
def val(X, z):   # X at z, robust at removable poles of the formula
    v = X(z)
    if v.is_finite(): return mid(v)
    return mid((X(z + H) + X(z - H))/2)
def EAB(X, t, a):
    z = acb(t, a); E = val(X, z); Ep = dX(X, z)
    return E.real, -E.imag, Ep.real, -Ep.imag     # A, B, A', B'
def root(f, lo, hi):
    lo = arb(lo); hi = arb(hi); flo = f(lo)
    for _ in range(140):
        m = ((lo+hi)/2).mid(); fm = f(m)
        if (fm > 0) == (flo > 0): lo, flo = m, fm
        else: hi = m
    return ((lo+hi)/2).mid()
def first_zero(f, step=0.05, tmax=40):
    t = step; prev = f(arb(t))
    while t < tmax:
        t2 = t + step; cur = f(arb(t2))
        if (cur > 0) != (prev > 0): return root(f, t, t2)
        t, prev = t2, cur
    return None
for name, X in FUNCS.items():
    out[name] = {}
    X0 = val(X, acb(0, 0)).real
    for a_str in ['2', '1', '0.5', '0.25', '0.1', '4', '8', '16', '32', '0.01']:
        a = arb(a_str); r = {}
        A0, B0, Ap0, Bp0 = EAB(X, arb(0), a)
        L = Bp0/A0; r['A0'] = s40(A0); r['L_a'] = s40(L); r['W0'] = s40(A0*Bp0); r['K00'] = s40(A0*Bp0/arb.pi())
        X2 = val(X, acb(0, 2*a)).real
        r['K_ia_ia'] = s40((X2*X2 - X0*X0)/(4*arb.pi()*a))
        r['K_ia_ia_over_K00'] = s40((X2*X2 - X0*X0)/(4*arb.pi()*a)/(A0*Bp0/arb.pi()))
        if a_str in ['2', '1', '0.5', '0.25', '0.1']:
            # rail split at real z:  R_A = int A(t,z)^2/gamma dt = (W + A B / z)/2 ;  R_B = (W - A B / z)/2
            sp = {}
            for z_str in ['5', '10', '14.134725141734693790457251983562', '30']:
                A, B, Ap, Bp = EAB(X, arb(z_str), a); W = A*Bp - B*Ap; ab = A*B/arb(z_str)
                sp[z_str[:9]] = dict(W=s40(W), R_A=s40((W+ab)/2), R_B=s40((W-ab)/2), ratio_RB_over_RA=float((W-ab)/(W+ab)))
            r['split'] = sp
            zb = first_zero(lambda t: EAB(X, t, a)[1]); za = first_zero(lambda t: EAB(X, t, a)[0])
            for lab, zz in (('first_zero_B', zb), ('first_zero_A', za)):
                if zz is None: continue
                A, B, Ap, Bp = EAB(X, zz, a); W = A*Bp - B*Ap; ab = A*B/zz
                r[lab] = dict(z=s40(zz), W=s40(W), R_A_minus_R_B=s40(ab), rel=float(abs(ab)/abs(W)))
        out[name][a_str] = r
    json.dump(out, open(_P('out/post.json'), 'w'), indent=1)
# residue prediction: int_R sin^2 phi_a / t^2 dt = pi L_a - Re[ pi i sum_{poles z0 of S_a in C_+} Res S_a / z0^2 ]
def res_term(X, z0, a):
    # pole of S_a(z) = X(z - ia)/X(z + ia) at z0 (X(z0 + ia) = 0)
    return mid(X(z0 - I*a)/dX(X, z0 + I*a))
pred = {}
a = arb('0.1'); z0 = acb(GS, BD - a); z1 = acb(-GS, BD - a)
tot = sum((acb(0, 1)*arb.pi()*res_term(Xdisp, z, a)/(z*z) for z in (z0, z1)), acb(0))
pred['disp_a0.1'] = dict(poles=[s40(z0), s40(z1)], discrepancy=s40(-tot.real), Res=s40(res_term(Xdisp, z0, a)))
# DH: off-line zeros within reach
def newton(X, z):
    for _ in range(60):
        st = mid(X(z)/dX(X, z)); z = mid(z - st)
        if abs(st) < arb(2)**(-300): break
    return z
dhz = [newton(Xdh, acb(arb(g), arb(b))) for g, b in (('85.699348485377592', '0.308517182456637'), ('114.163343', '0.150830'), ('166.479306', '0.074290'), ('176.702461', '0.224312'))]
pred['dh_offline_zeros'] = [dict(z=s40(z), absX=float(abs(Xdh(z)))) for z in dhz]
for a_str in ['0.1', '0.25']:
    a = arb(a_str); tot = acb(0); used = []
    for zr in dhz:
        if float(zr.imag) > float(a):
            for sg in (1, -1):
                z = acb(sg*zr.real, zr.imag - a); tot += acb(0, 1)*arb.pi()*res_term(Xdh, z, a)/(z*z)
            used.append(float(zr.real))
    pred['dh_a' + a_str] = dict(discrepancy_first_four_zeros=s40(-tot.real), zeros_used=used)
out['residue_prediction'] = pred
# PSLQ
d = json.load(open(_P('out/rails_xi.json'))); I0 = mpf(d['0']['R_AA'][:40])
consts = {'1': mpf(1), 'pi': mp.pi, 'pi^2': mp.pi**2, 'log2': mp.log(2), 'log_pi': mp.log(mp.pi), 'gamma_E': mp.euler, 'zeta3': mp.zeta(3),
          'sqrt_pi': mp.sqrt(mp.pi), 'Gamma(1/4)^2': mp.gamma(0.25)**2, 'Xi(0)^2': (mpf(out['xi']['2']['A0'])*0+ mpf(s40(val(Xi, acb(0,0)).real)[:42]))**2}
mp.dps = 34
names = list(consts); vec = [I0] + [consts[k] for k in names]
rel = pslq(vec, maxcoeff=10**4, maxsteps=200000)
out['pslq_I0'] = dict(basis=['I0'] + names, relation=rel, note='None = no integer relation with |coeff| <= 1e4 at 34 digits')
L12 = mpf(out['xi']['0.5']['L_a'][:40])
rel2 = pslq([L12, mpf(1), mp.euler, mp.log(2), mp.log(mp.pi)], maxcoeff=1000, maxsteps=100000)
out['pslq_L_half'] = dict(basis=['L_0.5', '1', 'gamma_E', 'log2', 'log_pi'], relation=rel2, norm=(math.sqrt(sum(c*c for c in rel2)) if rel2 else None))
K12 = mpf(out['xi']['0.5']['K00'][:40])
rel3 = pslq([K12*mp.pi, mpf(1), mp.euler, mp.log(2), mp.log(mp.pi)], maxcoeff=1000, maxsteps=100000)
out['pslq_piK00_half'] = dict(basis=['pi*K_0.5(0,0)', '1', 'gamma_E', 'log2', 'log_pi'], relation=rel3)
json.dump(out, open(_P('out/post.json'), 'w'), indent=1)
print(json.dumps(out['residue_prediction'], indent=1)); print(out['pslq_I0'], out['pslq_L_half'], out['pslq_piK00_half'])
for name in FUNCS:
    for a_str, r in out[name].items():
        print(name, a_str, 'L', r['L_a'][:30], 'K00', r['K00'][:30], 'Kia', r['K_ia_ia'][:30], 'ratio', r['K_ia_ia_over_K00'][:14])
        if 'split' in r:
            print('   split', {k: (v['R_A'][:14], v['R_B'][:14], round(v['ratio_RB_over_RA'], 5)) for k, v in r['split'].items()})
            print('   zeros', r.get('first_zero_B', {}).get('z', '')[:30], r.get('first_zero_B', {}).get('rel'), r.get('first_zero_A', {}).get('z', '')[:30], r.get('first_zero_A', {}).get('rel'))
