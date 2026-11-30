"""V2. Rail energies of a canonical system with diagonal Hamiltonian diag(1/gamma, gamma) (virial identity), 40-digit check on a
string that is NOT the Paley-Wiener one and not the gamma = e^(3t) toy of VACUUM.md: gamma(t) = (1+t)^2 e^t on [0, L], L = 1.2,
right end condition (A, B)(L, z) = (1, 0).  Claims:  R_A - R_B = A(0,z) B(0,z)/z,  R_A + R_B = A dB/dz - B dA/dz at t = 0,
hence R_A = R_B at every zero of A(0, .) or B(0, .), and R_B(0) = 0."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json
import mpmath as mp
mp.mp.dps = 42
L = mp.mpf('1.2')
gam = lambda t: (1+t)**2*mp.exp(t)
def solve(z):
    # tau = L - t; y = (A, B, A_z, B_z, RA, RB)
    def F(tau, y):
        g = gam(L - tau); A, B, Az, Bz, RA, RB = y
        return [-z*g*B, z*A/g, -g*B - z*g*Bz, A/g + z*Az/g, A*A/g, g*B*B]
    sol = mp.odefun(F, 0, [1, 0, 0, 0, 0, 0])
    return sol(L)
out = {'generic': [], 'zerosA': [], 'zerosB': []}
for z in ['0.000001', '0.7', '2.3', '5.1', '9.4']:
    z_ = mp.mpf(z); A, B, Az, Bz, RA, RB = solve(z_)
    out['generic'].append(dict(z=z, RA=mp.nstr(RA, 35), RB=mp.nstr(RB, 35), ratio=mp.nstr(RB/RA, 12),
        diff_defect=mp.nstr((RA-RB) - A*B/z_, 5), sum_defect=mp.nstr((RA+RB) - (A*Bz - B*Az), 5)))
    print(out['generic'][-1], flush=True)
grid = [mp.mpf(k)/4 for k in range(1, 29)]
vals = [solve(z) for z in grid]
for key, idx in (('zerosA', 0), ('zerosB', 1)):
    for k in range(len(grid)-1):
        if vals[k][idx]*vals[k+1][idx] < 0 and len(out[key]) < 3:
            zr = mp.findroot(lambda z: solve(z)[idx], (grid[k], grid[k+1]), solver='anderson', tol=mp.mpf(10)**(-38), maxsteps=80)
            A, B, Az, Bz, RA, RB = solve(zr)
            out[key].append(dict(z=mp.nstr(zr, 30), A=mp.nstr(A, 5), B=mp.nstr(B, 5), RA=mp.nstr(RA, 35), RB=mp.nstr(RB, 35), rel_diff=mp.nstr((RA-RB)/(RA+RB), 5)))
            print(key, out[key][-1], flush=True)
json.dump(out, open(_P('out/v2_string.json'), 'w'), indent=1)
