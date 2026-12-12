"""Validation of hf.py: (1) H_0 against xi/8 (mpmath), (2) H_t against direct mpmath quadrature on the real axis,
(3) heat equation residual, (4) zeros at t=0 against zeta zeros, (5) velocity identity: t01b_velocity.py."""
import os, json, numpy as np, mpmath as mp, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 60
out = {}
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
# (1)
rows = []
for x in [5.0, 28.0, 100.3, 317.7, 1000.1, 1999.3]:
    g = hf.Grid(0.0, 2000.0)
    val = g.eval([x])[0, 0]
    ex = xi(mp.mpf(1)/2 + 1j*mp.mpf(x)/2)/8*mp.exp(mp.mpf(g.theta)*x)
    rows.append([x, float(val.real), float(mp.re(ex)), float(abs(val - complex(ex))/abs(ex))])
out['H0_vs_xi'] = rows; print(rows)
# complex points
rows = []
for z in [30+0.7j, 200.2-1.3j, 1500.5+2.1j]:
    g = hf.Grid(0.0, 2000.0, ymax=3)
    val = g.eval([z])[0, 0]
    ex = xi(mp.mpf(1)/2 + 1j*mp.mpc(z)/2)/8*mp.exp(mp.mpf(g.theta)*z.real)
    rows.append([str(z), float(abs(val - complex(ex))/abs(ex))])
out['H0_vs_xi_complex'] = rows; print(rows)
# (2) direct mp quadrature of the defining integral
def Phi_mp(u):
    s = mp.mpf(0)
    for n in range(1, 40):
        term = (2*mp.pi**2*n**4*mp.exp(9*u) - 3*mp.pi*n**2*mp.exp(5*u))*mp.exp(-mp.pi*n*n*mp.exp(4*u))
        s += term
        if abs(term) < mp.mpf(10)**(-mp.mp.dps-5) and n > 3: break
    return s
def H_mp(t, z):
    f = lambda u: mp.exp(t*u*u)*Phi_mp(u)*mp.cos(z*u)
    pts = list(mp.linspace(0, 2.2, 45))
    return mp.quad(f, pts)
rows = []
for (t, x) in [(-2.0, 40.0), (-0.5, 100.0), (0.5, 60.0), (2.0, 150.0), (0.2, 300.0), (-1.0, 50+1.5j)]:
    mp.mp.dps = 90
    ex = H_mp(mp.mpf(t), mp.mpmathify(x))
    g = hf.Grid(t, max(abs(x), 10)*1.0 + 1, ymax=2)
    val = g.eval([x])[0, 0]*np.exp(-g.theta*complex(x).real)
    rows.append([t, str(x), complex(val).real, float(mp.re(ex)), float(abs(mp.mpmathify(val) - ex)/abs(ex))])
out['Ht_vs_mp_quadrature'] = rows; print(rows)
mp.mp.dps = 30
# (3) heat equation d_t H = - d_zz H by central difference in t
rows = []
for (t, x) in [(0.0, 100.0), (0.5, 400.0), (-0.3, 900.0), (1.0, 1500.0)]:
    dt = 1e-4
    gp = hf.Grid(t+dt, 2000.0); gm = hf.Grid(t-dt, 2000.0); g0 = hf.Grid(t, 2000.0)
    dH = (gp.eval([x])[0, 0] - gm.eval([x])[0, 0])/(2*dt); Hxx = g0.eval([x], 2)[2, 0]
    rows.append([t, x, float(abs(dH + Hxx)/abs(Hxx))])
out['heat_eq_residual'] = rows; print(rows)
# (4) zeros at t = 0
z = hf.real_zeros(0.0, 1.0, 2000.0)
gam = np.array([float(mp.im(mp.zetazero(k))) for k in range(1, len(z)+1)])
out['n_zeros_x_le_2000'] = len(z); out['max_abs_err_gamma'] = float(np.abs(z/2 - gam).max())
print(len(z), out['max_abs_err_gamma'])
np.save(os.path.join(D, 'zeros_t0.npy'), z)
json.dump(out, open(os.path.join(D, 'validate.json'), 'w'), indent=1)
