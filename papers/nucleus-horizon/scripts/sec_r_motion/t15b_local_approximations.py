"""Local approximations to the heat-flow collision time of the zeros 9 and 10 of zeta (float64).

The zeros z_j = 2 gamma_j of H_0 are moved backward in t by dz_k/dt = 2 sum_{j != k} 1/(z_k - z_j) with a
truncated set of bodies; the collision time of the pair is where its gap^2 extrapolates to zero.
Two bodies alone give exactly -dx^2/8. The exact value (t15_check_zeros_9_10.py) is -1.877909073.
Usage: python t15b_local_approximations.py [out.json]     (mpmath for the zeros, numpy; under 1 minute)
"""
import json, sys
import mpmath as mp
import numpy as np

NZ = 200
g = [mp.zetazero(n).imag for n in range(1, NZ + 1)]
out = {}
# E: local approximations (float64). x_j = 2 gamma_j; neighbours move unless stated.
G = np.array([float(v) for v in g]) * 2.0

def rhs(z, frozen=None):
    d = z[:, None] - z[None, :]
    np.fill_diagonal(d, np.inf)
    v = 2.0 * np.sum(1.0 / d, axis=1)
    if frozen is not None:
        v[frozen] = 0.0
    return v

def collide(z0, ia, ib, frozen=None, extra=None):
    """Backward RK4 with step control on the gap; returns the time at which gap^2 extrapolates to zero."""
    z = z0.copy(); t = 0.0
    f = (lambda y: rhs(y, frozen) + (extra(y) if extra is not None else 0.0))
    while True:
        gap = z[ib] - z[ia]
        if gap < 2e-4:
            return t - gap * gap / 8.0
        mg = np.min(np.diff(np.sort(z)))
        h = -min(2e-3, mg * mg / 400.0)
        k1 = f(z); k2 = f(z + h / 2 * k1); k3 = f(z + h / 2 * k2); k4 = f(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += h
        if t < -6 or mg < 1e-5:
            return float('nan')     # another pair collided first, or no collision

E = {}
E['2 bodies (zeros 9,10)'] = collide(G[8:10], 0, 1)
E['3 bodies (9,10,11)'] = collide(G[8:11], 0, 1)
E['3 bodies (8,9,10)'] = collide(G[7:10], 1, 2)
E['4 bodies (8..11)'] = collide(G[7:11], 1, 2)
E['3 bodies (9,10,11), 11 frozen'] = collide(G[8:11], 0, 1, frozen=[2])
E['4 bodies (8..11), 8 and 11 frozen'] = collide(G[7:11], 1, 2, frozen=[0, 3])
E['6 bodies (7..12)'] = collide(G[6:12], 2, 3)
E['8 bodies (6..13)'] = collide(G[5:13], 3, 4)
# the pair, with the other zeros 1..NZ and their mirror images frozen at their t = 0 positions
full = np.concatenate([-G[::-1], G]); n0 = len(G)
for nz in (60, NZ):
    sub = np.concatenate([-G[:nz][::-1], G[:nz]])
    fr = [i for i in range(len(sub)) if i not in (nz + 8, nz + 9)]
    E['pair moving, zeros 1..%d and mirrors frozen' % nz] = collide(sub, nz + 8, nz + 9, frozen=fr)
# zeros 7..12 moving (no other pair of this block collides before the pair 9, 10), the rest frozen
for nz in (60, NZ):
    sub = np.concatenate([-G[:nz][::-1], G[:nz]])
    fr = [i for i in range(len(sub)) if not (nz + 6 <= i <= nz + 11)]
    E['zeros 7..12 moving, the other zeros 1..%d and mirrors frozen' % nz] = collide(sub, nz + 8, nz + 9, frozen=fr)
out['E_local_approximations'] = {k: round(v, 6) for k, v in E.items()}
print(out['E_local_approximations'], flush=True)

json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'check_zeros_9_10_local.json', 'w'), indent=1)
