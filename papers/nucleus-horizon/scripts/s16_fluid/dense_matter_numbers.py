# Numbers for DENSE_MATTER.md. SI unless stated.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('data/', 's16_fluid'), ('', 's16_fluid')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G=6.67430e-11; c=2.99792458e8; hbar=1.054571817e-34; kB=1.380649e-23; Msun=1.98841e30
MeV=1.602176634e-13; fm=1e-15; MeVfm3=MeV/fm**3  # Pa
mn=939.565*MeV/c**2; mu_amu=931.494*MeV/c**2
n0=0.16e45
out={}
out['MeV_fm3_in_Pa']=MeVfm3
out['rho0_kg_m3_n0_times_amu']=n0*mu_amu
out['eps0_MeV_fm3']=0.16*(938.92-16)
# --- piecewise polytropes (Read, Lackey, Owen, Friedman 2009), parameters quoted from memory
crust=[(6.80110e-9,1.58425,0.0),(1.06186e-6,1.28733,2.44034e7),(5.32697e1,0.62223,3.78358e11),(3.99874e-8,1.35692,2.62780e12)]
EOS={'SLy':(34.384,3.005,2.988,2.851),'APR4':(34.269,2.830,3.445,3.348),'MPA1':(34.495,3.446,3.572,2.887),'H4':(34.669,2.909,2.246,2.144)}
c_cgs=c*100
def build(name):
    lp1,g1,g2,g3=EOS[name]
    p1=10**lp1/c_cgs**2  # g/cm^3 units (p/c^2)
    r1=10**14.7; r2=10**15.0
    K1=p1/r1**g1; K2=p1/r1**g2; K3=K2*r2**g2/r2**g3
    Kc,gc,_=crust[-1]
    r0=(Kc/K1)**(1/(g1-gc))
    pieces=[(k,g,r) for (k,g,r) in crust]+[(K1,g1,r0),(K2,g2,r1),(K3,g3,r2)]
    # energy density continuity: eps = (1+a)rho + K rho^g/(g-1)
    a=[0.0]
    for i in range(1,len(pieces)):
        k0,g0,_=pieces[i-1]; k,g,r=pieces[i]
        eps_prev=(1+a[-1])*r+k0*r**g0/(g0-1)
        a.append((eps_prev-k*r**g/(g-1))/r-1)
    return pieces,a
def eos_of_rho(pieces,a,rho):
    i=max(j for j,(k,g,r) in enumerate(pieces) if rho>=r)
    k,g,r=pieces[i]
    p=k*rho**g; eps=(1+a[i])*rho+p/(g-1)
    cs2=g*p/(eps+p)
    return p,eps,cs2
def rho_of_p(pieces,a,p):
    # find piece
    for i in range(len(pieces)-1,-1,-1):
        k,g,r=pieces[i]
        if p>=k*r**g or i==0:
            return (p/k)**(1/g),i
def tov(pieces,a,rhoc):
    pc,ec,_=eos_of_rho(pieces,a,rhoc)
    Gc=G*1e3/ c_cgs**2  # cm/g
    def rhs(r,y):
        p,m=y
        if p<=0: return [0,0]
        rho,i=rho_of_p(pieces,a,p); k,g,_=pieces[i]
        eps=(1+a[i])*rho+p/(g-1)
        dp=-Gc*(eps+p)*(m+4*np.pi*r**3*p)/(r*(r-2*Gc*m))
        return [dp,4*np.pi*r**2*eps]
    ev=lambda r,y:y[0]-pc*1e-9
    ev.terminal=True
    s=solve_ivp(rhs,[100.0,5e6],[pc,4*np.pi/3*100.0**3*ec],events=ev,rtol=1e-8,atol=[pc*1e-13,1e20],method='LSODA')
    return s.t[-1]/1e5, s.y[1,-1]/(Msun*1e3), pc, ec
cgs_to_MeVfm3=lambda p_gcm3: p_gcm3*c_cgs**2*0.1/MeVfm3
rho_n0=n0*mu_amu*1e-3  # g/cm^3 rest-mass density at n0 (amu convention)
out['rho0_g_cm3']=rho_n0
res={}
for name in EOS:
    pieces,a=build(name)
    tab={}
    for x in (1,2,3,5,8):
        p,eps,cs2=eos_of_rho(pieces,a,x*rho_n0)
        tab[str(x)]={'P_MeVfm3':cgs_to_MeVfm3(p),'P_Pa':cgs_to_MeVfm3(p)*MeVfm3,'eps_MeVfm3':cgs_to_MeVfm3(eps),'cs2':cs2}
    f=lambda lr: -tov(pieces,a,10**lr)[1]
    grid=np.linspace(14.9,15.6,15); Ms=[-f(l) for l in grid]; j=int(np.argmax(Ms))
    from scipy.optimize import minimize_scalar
    o=minimize_scalar(f,bounds=(grid[max(j-1,0)],grid[min(j+1,14)]),method='bounded',options={'xatol':1e-3})
    R,M,pc,ec=tov(pieces,a,10**o.x)
    _,_,cs2c=eos_of_rho(pieces,a,10**o.x)
    R14=None
    try:
        lr14=brentq(lambda l: tov(pieces,a,10**l)[1]-1.4,14.6,o.x,xtol=1e-4)
        R14,M14,pc14,ec14=tov(pieces,a,10**lr14)
        r14={'R_km':R14,'rhoc_over_n0':10**lr14/rho_n0,'Pc_MeVfm3':cgs_to_MeVfm3(pc14)}
    except Exception as e: r14=str(e)
    res[name]={'P_vs_n':tab,'Mmax':M,'R_at_Mmax_km':R,'rhoc_over_n0':10**o.x/rho_n0,'Pc_MeVfm3':cgs_to_MeVfm3(pc),'Pc_Pa':cgs_to_MeVfm3(pc)*MeVfm3,'epsc_MeVfm3':cgs_to_MeVfm3(ec),'cs2_c':cs2c,'R_over_rs':R*1e3/(2*G*M*Msun/c**2),'M1.4':r14}
out['piecewise_polytropes']=res
# symmetric matter near saturation: P = n^2 d(E/A)/dn, E/A = -16 + K/18 (x-1)^2, x=n/n0
for K in (230.,250.):
    out[f'sym_P_K{int(K)}']={str(x):0.16*x*x*K/9*(x-1) for x in (0.6,1,1.5,2)}
out['PNM_P_n0_from_L']={str(L):0.16*L/3 for L in (40,50,60,70)}
# free quark gas Nf=3 and O(alpha_s) at muB=2.6 GeV
hc=0.1973269804
for muB in (2.6,):
    mu=muB/3; Pfree=3*mu**4/(4*np.pi**2)/hc**3; nq=3*mu**3/np.pi**2/hc**3
    out['free_quark_muB2.6']={'P_GeVfm3':Pfree,'nB_fm3':nq/3,'nB_over_n0':nq/3/0.16,'P_with_1-2as/pi_as0.3':Pfree*(1-2*0.3/np.pi)}
# Buchdahl / interior Schwarzschild
def pc_uniform(x):  # x = R/r_s ; returns p_c/(rho c^2)
    s=np.sqrt(1-1/x); return (1-s)/(3*s-1)
out['uniform_star_pc_over_rhoc2']={str(x):pc_uniform(x) for x in (4.0,3.0,2.0,1.5,1.3,1.2,1.15,1.13,1.126)}
# times
tM=G*Msun/c**3
out['GMsun_c3_s']=tM
for nm,M in (('10Msun',10),('SgrA_4.3e6',4.3e6),('M87_6.5e9',6.5e9)):
    out['tau_'+nm]={'max_pi_GM_c3_s':np.pi*tM*M,'infall_from_rest_at_infinity_4/3_s':4/3*tM*M,'r_s_m':2*G*M*Msun/c**2,
      'T_H_K':hbar*c**3/(8*np.pi*G*M*Msun*kB),'kappa_m_s2':c**4/(4*G*M*Msun),'mean_density_kg_m3':3*M*Msun/(4*np.pi*(2*G*M*Msun/c**2)**3),
      'tidal_gradient_at_horizon_s-2':2*G*M*Msun/(2*G*M*Msun/c**2)**3}
# tidal: 2GM/r^3 = 4/(9 tau^2) for E=1 radial infall (tau = remaining proper time)
rho0=n0*mu_amu
def tidal(L,Pstar,label):
    tau=(2/3)*L*np.sqrt(rho0/Pstar)
    d={'tau_remaining_s':tau}
    for nm,M in (('10Msun',10),('SgrA_4.3e6',4.3e6),('M87_6.5e9',6.5e9)):
        r=(2*G*M*Msun*rho0*L*L/Pstar)**(1/3); d['r_m_'+nm]=r; d['r_over_rs_'+nm]=r/(2*G*M*Msun/c**2)
    out['tidal_'+label]=d
tidal(7.4*fm,0.16*240/9*MeVfm3,'U238_R7.4fm_P=Kn0/9=4.27MeVfm3')
tidal(7.4*fm,2.5*MeVfm3,'U238_R7.4fm_P=2.5MeVfm3')
tidal(1.0*fm,150*MeVfm3,'nucleon_1fm_P=150MeVfm3')
tidal(1.2e4,100*MeVfm3,'neutron_star_12km_P=100MeVfm3')
# Mass above which a 1.4Msun,12km NS crosses horizon before Newtonian tidal radius R(M/m)^(1/3) (x2.44 Roche variant)
for fac in (1.0,2.44):
    out[f'NS_swallowed_whole_M_min_Msun_fac{fac}']=(fac*1.2e4*c**2/(2*G*Msun))**1.5/np.sqrt(1.4)
# OS dust collapse
out['OS_time_from_rho0_to_singularity_dust_s']=1/np.sqrt(6*np.pi*G*rho0)
out['OS_time_from_rho0_w1/3_s']=1/np.sqrt(6*np.pi*G*rho0)/(4/3)
out['OS_freefall_time_from_rest_rho0_s']=np.sqrt(3*np.pi/(32*G*rho0))
for M in (1,3,10,1e6):
    rh=3*c**6/(32*np.pi*G**3*(M*Msun)**2); out[f'OS_density_at_horizon_crossing_M{M}']={'kg_m3':rh,'over_rho0':rh/rho0}
out['mass_at_which_horizon_density_eq_rho0_Msun']=np.sqrt(3*c**6/(32*np.pi*G**3*rho0))/Msun
# membrane
out['eta_membrane_kg_s']=c**3/(16*np.pi*G)
out['KSS_hbar_4pi_kB_Ks']=hbar/(4*np.pi*kB)
out['R_H_ohm']=4*np.pi/c*8.9875517873681764e9*1e0 if False else 1/(8.8541878128e-12*c)
out['surface_pressure_times_lapse_Msun_N_m']=c**2*(c**4/(4*G*Msun))/(8*np.pi*G)
out['entropy_density_horizon_kB_per_m2']=c**3/(4*G*hbar)
out['Planck_length_m']=np.sqrt(hbar*G/c**3)
# static observer: a = GM/(r^2 sqrt(1-rs/r)); T_loc, T_U for Msun at several r
M=10*Msun; rs=2*G*M/c**2; TH=hbar*c**3/(8*np.pi*G*M*kB)
st={}
for x in (3.0,1.5,1.1,1.01,1+1e-6,1+1e-12):
    f=1-1/x; a=G*M/((x*rs)**2*np.sqrt(f))
    st[str(x)]={'a_m_s2':a,'T_loc_K':TH/np.sqrt(f),'T_Unruh_K':hbar*a/(2*np.pi*c*kB),'radiation_p_ratio_f^-2':f**-2,'proper_dist_m~2rs*sqrt(x-1)':2*rs*np.sqrt(x-1)}
out['static_10Msun']=st
# proper distance at which T_loc = 1 MeV, and = Planck: l = hbar c /(2 pi kB T)
for nm,T in (('1MeV',MeV/kB),('160MeV',160*MeV/kB)):
    out['proper_distance_where_Tloc_'+nm+'_m']=hbar*c/(2*np.pi*kB*T)
json.dump(out,open(_P('dense_matter_numbers.json'),'w'),indent=1,default=float)
print(json.dumps(out,indent=1,default=float))
