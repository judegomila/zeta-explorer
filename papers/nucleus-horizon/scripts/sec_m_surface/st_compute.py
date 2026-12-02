
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_m_surface'); _os.makedirs(_DATA, exist_ok=True)
# zeros file: float64 ordinates of the zeta zeros below 10^6 (python scripts/s14_path/s4_zeros_rs.py 1000000 zeros_1e6.npy)
# usage: st_compute.py zeros_1e6.npy
import json, numpy as np, mpmath as mp
mp.mp.dps = 30
out = {}
Z = np.load(_sys.argv[1])
out['zeros_file'] = dict(n=int(len(Z)), first=float(Z[0]), last=float(Z[-1]))
g = Z[:50]
# A1 bubble radius ratio
def ratio(g):
    r=[]
    for i in range(len(g)):
        l = g[i]-g[i-1] if i>0 else np.inf
        rr = g[i+1]-g[i] if i<len(g)-1 else np.inf
        r.append(min(l,rr)/2/(np.pi/np.log(g[i]/(2*np.pi))))
    r=np.array(r); return float(r.mean()), float(r.std())
out['A1_radius_ratio_first50'] = ratio(g)
out['A1_radius_ratio_zeros_1e5_to_2e5'] = ratio(Z[100000:200000])
# A2 flux of grad log|zeta| through circles (argument principle / Gauss)
def flux(c, R, n=4000):
    f = lambda th: (lambda s: mp.re(mp.zeta(s,derivative=1)/mp.zeta(s)*mp.exp(1j*th))*R)(c+R*mp.exp(1j*th))
    a = lambda th: (lambda s: abs(mp.zeta(s,derivative=1)/mp.zeta(s))*R)(c+R*mp.exp(1j*th))
    ths = [2*mp.pi*k/n for k in range(n)]
    return float(sum(f(t) for t in ths)*2*mp.pi/n), float(sum(a(t) for t in ths)*2*mp.pi/n)
mp.mp.dps = 20
r1 = mp.mpc(0.5, mp.im(mp.zetazero(1)))
out['A2_flux'] = {
 'zero1_R0.5': flux(r1,0.5,400), 'zero1_R2': flux(r1,2.0,800),
 'center_0.5+17.58i_R4_two_zeros': flux(mp.mpc(0.5,17.58),4.0,1600),
 'center_0.5+5i_R1_no_zero': flux(mp.mpc(0.5,5),1.0,400),
 'center_1_R0.4_pole': flux(mp.mpc(1,0),0.4,400), 'two_pi': float(2*mp.pi)}
# A3 Laplacian stencil
def lap(sig,t,h,f):
    return float((f(sig+h,t)+f(sig-h,t)+f(sig,t+h)+f(sig,t-h)-4*f(sig,t))/h**2)
fz = lambda s,t: mp.log(abs(mp.zeta(mp.mpc(s,t))))
mp.mp.dps = 30
g1 = mp.im(mp.zetazero(1))
A3=[]
for eps in [0.2,0.1,0.05,0.02]:
    h = max(eps/2,0.001)
    flog = lambda s,t: mp.log(abs(mp.mpc(s-0.5,t-g1)))
    A3.append(dict(eps=eps, h=h, exact_zeta_stencil=lap(0.5+eps,g1,h,fz), pure_log_stencil=lap(0.5+eps,g1,h,flog),
                   exact_zeta_stencil_h_eps_over_50=lap(0.5+eps,g1,eps/50,fz), owner_recorded={0.2:-7.1279,0.1:-31.4637,0.05:-151.1199,0.02:-1257.5871}[eps]))
out['A3_laplacian'] = A3
# A4 free energy: barrier
A4=[]
for s in [0.3,0.4,0.45,0.5,0.55,0.6,0.7]:
    dP=(s-0.5)**2
    A4.append(dict(sigma=s, dP=dP, Rcrit=(2/dP if dP>0 else None), F_at_Rcrit=(16*np.pi/(3*dP**2) if dP>0 else None),
                   d2F_at_Rcrit=(-8*np.pi if dP>0 else None)))
out['A4_free_energy'] = A4
# A5 Hamiltonian Hessian in sigma directions at the on-line configuration
def hess_min(g):
    d = g[:,None]-g[None,:]; np.fill_diagonal(d,np.inf)
    inv = 1/d**2
    M = inv.copy(); np.fill_diagonal(M, 2 - inv.sum(1))
    w = np.linalg.eigvalsh(M); return float(w[0]), int((w<0).sum()), float(np.diff(g).mean()), float(np.diff(g).min())
out['A5_hessian'] = {'first50': hess_min(Z[:50]), 'first12': hess_min(Z[:12]),
   'zeros_600_800(t~1000)': hess_min(Z[600:800]), 'zeros_1e5..+300': hess_min(Z[100000:100300]),
   'uniform_chain_threshold_spacing': float(np.pi/2), 'height_where_mean_spacing_is_pi/2': float(2*np.pi*np.exp(4))}
# uniform chain check
for d in [1.7,1.5]:
    out['A5_hessian']['uniform_d=%g'%d] = hess_min(np.arange(400)*d)[:2]
json.dump(out, open(_os.path.join(_DATA, 'st_A.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
