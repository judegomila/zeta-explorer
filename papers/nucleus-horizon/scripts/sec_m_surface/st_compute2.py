
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_m_surface'); _os.makedirs(_DATA, exist_ok=True)
# zeros file: float64 ordinates of the zeta zeros below 10^6 (python scripts/s14_path/s4_zeros_rs.py 1000000 zeros_1e6.npy)
# usage: st_compute2.py zeros_1e6.npy
import json, numpy as np, mpmath as mp
out={}
# ---------- B nuclear numbers
hbarc=197.327; e2=1.43996; mN=931.494
A,Zp=238,92; aV,aS,aC=15.75,17.8,0.711
B={}
for r0 in [1.2, (3/(4*np.pi*0.16))**(1/3)]:
    R=r0*A**(1/3); sig=aS/(4*np.pi*r0**2)
    C2=4*R*R*sig-(3/(10*np.pi))*Zp**2*e2/R
    C3=10*R*R*sig-(3/(2*np.pi))*(2/7)*Zp**2*e2/R
    C4=18*R*R*sig-(3/(2*np.pi))*(3/9)*Zp**2*e2/R
    modes={}
    for lam,C in [(2,C2),(3,C3),(4,C4)]:
        Bm=3*A*mN*R*R/(4*np.pi*lam)/hbarc**2   # MeV^-1 (hbar^2 units)
        modes[lam]=dict(C_MeV=C,B_hbar2_per_MeV=Bm,hbar_omega_MeV=float(np.sqrt(C/Bm)))
    B['r0=%.4f'%r0]=dict(R_fm=R,sigma_MeV_fm2=sig,laplace_2sigma_over_R_MeV_fm3=2*sig/R,
        E_S=aS*A**(2/3),E_C_formula=aC*Zp**2/A**(1/3),E_C_sharp_sphere=0.6*Zp**2*e2/R, modes=modes)
ES=aS*A**(2/3); EC=aC*Zp**2/A**(1/3)
B['E_V']=aV*A; B['E_S_over_E_V']=ES/(aV*A); B['fissility_x']=EC/(2*ES); B['Z2A']=Zp**2/A; B['Z2A_crit']=2*aS/aC
B['curvature_12.1MeV_A13']=12.1*A**(1/3)
Tc=17.9
B['sigma_T_over_sigma0']={T:((Tc**2-T**2)/(Tc**2+T**2))**1.25 for T in [1,2,5,8,12,16,17.9]}
B['thickness_t_fm_from_a']={a:4*np.log(3)*a for a in [0.52,0.546]}
B['nuclear_matter_pressure_scale_MeV_fm3']=dict(K=230,n0=0.16,K_n0_over_9=230*0.16/9)
out['B']=B
# ---------- C5: N(T) expansion
Z=np.load(_sys.argv[1])
T=np.linspace(100,1.0e6,2_000_001)
N=np.searchsorted(Z,T).astype(float)
main=T/(2*np.pi)*np.log(T/(2*np.pi*np.e))
theta=main-1/8+1/(48*np.pi*T)+7/(5760*np.pi*T**3)
S=N-(theta/np.pi*0+ (main-1/8+1/(48*np.pi*T))+1)   # N = theta/pi + 1 + S ; theta/pi = main - 1/8 + ...
C5={'mean_N_minus_main':float((N-main).mean()),'seven_eighths':0.875,'mean_S':float(S.mean()),'rms_S':float(S.std()),
    'max_abs_S':float(np.abs(S).max()),'selberg_rms_pred_at_1e6':float(np.sqrt(np.log(np.log(1e6))/(2*np.pi**2))),'N_at_1e6':float(N[-1])}
fits={}
y=N-main
for name,f in [('T^(1/3)',T**(1/3)),('T^(1/2)',T**0.5),('T^(2/3)',T**(2/3)),('(TlogT/2pi)^(2/3)',(T*np.log(T)/(2*np.pi))**(2/3)),('log T',np.log(T))]:
    X=np.vstack([np.ones_like(T),f]).T
    c,res,_,_=np.linalg.lstsq(X,y,rcond=None)
    # naive standard error
    r=y-X@c; s2=r.var(); cov=s2*np.linalg.inv(X.T@X)
    fits[name]=dict(const=float(c[0]),coef=float(c[1]),coef_times_basis_at_1e6=float(c[1]*f[-1]),naive_se_coef=float(np.sqrt(cov[1,1])))
C5['fits_const_plus_b_basis']=fits
# dyadic-block means of S (correlated data honest check)
blocks=np.array_split(S,20); bm=np.array([b.mean() for b in blocks])
C5['block_means_S_20blocks']=dict(mean=float(bm.mean()),sd=float(bm.std()),max_abs=float(np.abs(bm).max()))
C5['terms_at_T=1e6']=dict(TlogT=float(1e6/(2*np.pi)*np.log(1e6/(2*np.pi))),linear=float(-1e6/(2*np.pi)),const=0.875,invT=float(1/(48*np.pi*1e6)))
out['C5']=C5
# ---------- C1: Dirichlet energy of log|xi| around zero 1
mp.mp.dps=20
def xi_ld(s):  # xi'/xi
    return 1/s+1/(s-1)-mp.log(mp.pi)/2+mp.digamma(s/2)/2+mp.zeta(s,derivative=1)/mp.zeta(s)
rho=mp.mpc(0.5,mp.im(mp.zetazero(1)))
def dirichlet(r0,R,nr=60,nth=48):
    # integral of |xi'/xi|^2 dA over annulus, Gauss-Legendre in log r, trapezoid in theta
    xs,ws=np.polynomial.legendre.leggauss(nr)
    L0,L1=np.log(r0),np.log(R); tot=0
    for x,w in zip(xs,ws):
        lr=(L1-L0)/2*x+(L1+L0)/2; r=np.exp(lr)
        ang=sum(abs(xi_ld(rho+r*mp.exp(2j*mp.pi*k/nth)))**2 for k in range(nth))*2*np.pi/nth
        tot+=w*(L1-L0)/2*float(ang)*r*r
    return tot
C1=[]
for r0 in [0.1,0.01,0.001]:
    D=dirichlet(r0,1.0); C1.append(dict(r0=r0,R=1.0,dirichlet=D,two_pi_log=2*np.pi*np.log(1/r0),excess=D-2*np.pi*np.log(1/r0)))
out['C1_dirichlet']=C1
# ---------- C2: stored energy vs thickness
mp.mp.dps=30
xi=lambda s: s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
Xi=lambda t: mp.re(xi(mp.mpc(0.5,t)))
C2=[]
for t in [17.0,23.0]:
    X0=Xi(t); X1=mp.diff(Xi,t); X2=mp.diff(Xi,t,2); lag=X1**2-X0*X2
    row=dict(t=t,laguerre=float(lag),W_over_h={})
    for h in [0.2,0.1,0.01,0.001,-0.01]:
        s=mp.mpc(0.5+h,t); W=abs(xi(s))**2*mp.re(xi_ld(s)); row['W_over_h'][h]=float(W/h)
    row['rel_dev_h_0.001']=float((row['W_over_h'][0.001]-float(lag))/float(lag))
    C2.append(row)
out['C2_small_thickness']=C2
mp.mp.dps=15
ts=np.arange(1000,1060,0.05)
C2b={}
for a in [0.05,0.1,0.25,0.4,0.45,0.5,0.55,0.6,1.0,2.0]:
    tau=np.array([float(2*mp.re(xi_ld(mp.mpc(0.5+a,t)))) for t in ts])
    C2b[a]=dict(mean=float(tau.mean()),min=float(tau.min()),max=float(tau.max()),var=float(tau.var()))
C2b['log(t/2pi)_mid']=float(np.log(1030/(2*np.pi)))
out['C2_tau_vs_a_window_1000_1060']=C2b
# ---------- C3: Maass-Selberg finite part vs time delay
mp.mp.dps=30
Lam=lambda s: mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
phi=lambda s: Lam(2*s-1)/Lam(2*s)
C3=[]
for r in [3.0,7.0685,10.0]:
    s=mp.mpc(0.5,r)
    lhs=-mp.diff(phi,s)/phi(s)
    tau=2*mp.re(xi_ld(mp.mpc(1.0,2*r)))
    rhs=2*tau-4/(1+4*r*r)
    C3.append(dict(r=r,minus_phi_prime_over_phi=[float(mp.re(lhs)),float(mp.im(lhs))],two_tau_minus_blaschke=float(rhs),diff=float(abs(lhs-rhs)),abs_phi=float(abs(phi(s)))))
out['C3_maass_selberg']=C3
# Weyl law bookkeeping for the modular surface
Tm=1000.0
M=Tm/np.pi*np.log(Tm/np.pi)-Tm/np.pi
out['C3_weyl_modular']=dict(T=Tm,area_term=Tm**2/12,cusp_TlogT=-(2*Tm/np.pi)*np.log(Tm),linear=(Tm/np.pi)*(2+np.log(np.pi/2)),
   M_winding_leading=M, N_zeta_2T_leading=float(2*Tm/(2*np.pi)*np.log(2*Tm/(2*np.pi*np.e))), actual_zeros_below_2T=int(np.searchsorted(Z,2*Tm)))
json.dump(out,open(_os.path.join(_DATA, 'st_BC.json'), 'w'),indent=1,default=float); print(json.dumps(out,indent=1,default=float))
