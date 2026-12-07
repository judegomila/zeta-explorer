# Referee: Rice constants and a simulation of (i) equal-weight Lorentzian sum, (ii) port-weighted loss-dominated determinant delay
import numpy as np
from scipy.integrate import quad
from math import gamma, pi, sqrt
for k,name in ((0,'exp'),(1,'T exp'),(2,'T^2 exp')):
    print(name, sqrt(gamma(k+5)/gamma(k+3))/(2*pi))
def rice(kappa,q,p,beta=2):   # D=1, Gamma=kappa, weight T^p e^{-kappa T}[(1-q)+qK], K GUE = min(T/2pi,1)
    def K(T):
        tau=T/(2*pi)
        if beta==2: return min(tau,1.0)
        return (2*tau-tau*np.log(1+2*tau)) if tau<=1 else (2-tau*np.log((2*tau+1)/(2*tau-1)))
    M=lambda k: quad(lambda T: T**(k+p)*np.exp(-kappa*T)*((1-q)+q*K(T)),0,2*pi,limit=400)[0]+quad(lambda T: T**(k+p)*np.exp(-kappa*T)*((1-q)+q*K(T)),2*pi,np.inf,limit=400)[0]
    return sqrt(M(4)/M(2))/(2*pi)*kappa
for kap in (1,2,3,5,8):
    print('kappa',kap,'trace(q=1,p=0) U %.3f O %.3f'%(rice(kap,1,0),rice(kap,1,0,1)),' det-delay p=2: U q=1/2 %.3f  U q=2/3 (2 ports) %.3f  O 1port q=1/3 %.3f  O 2 ports q=1/2 %.3f'%(rice(kap,.5,2),rice(kap,2/3,2),rice(kap,1/3,2,1),rice(kap,.5,2,1)))
rng=np.random.default_rng(7)
def levels(n=400,beta=2):
    if beta==2:
        A=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)); H=(A+A.conj().T)/2; e=np.linalg.eigvalsh(H); R=np.sqrt(2*n)*np.sqrt(2)/np.sqrt(2)
        # semicircle radius: var of offdiag |H_ij|^2 = 1/2*2=1 -> radius 2 sqrt(n)
        Rr=2*np.sqrt(n)
    else:
        A=rng.standard_normal((n,n)); H=(A+A.T)/np.sqrt(2); e=np.linalg.eigvalsh(H); Rr=2*np.sqrt(n)
    x=np.clip(e/Rr,-1,1); Ncum=n*(0.5+(x*np.sqrt(1-x*x)+np.arcsin(x))/pi); return Ncum
def count(y):
    mx=np.sum((y[1:-1]>y[:-2])&(y[1:-1]>=y[2:])); mn=np.sum((y[1:-1]<y[:-2])&(y[1:-1]<=y[2:])); return (mx+mn)/2
for kap in (2,3,5):
    eta=kap/2; res={'trace':[], 'det1':[], 'det2':[]}
    for it in range(30):
        u=levels(); E=np.arange(140,260,eta/12)
        X=E[:,None]-u[None,:]
        tr=(eta/(X**2+eta**2)).sum(1)
        ker=(X**2-eta**2)/(X**2+eta**2)**2
        w1=rng.exponential(size=len(u)); w2=w1+rng.exponential(size=len(u))
        res['trace'].append(count(tr)/120*kap); res['det1'].append(count(ker@w1)/120*kap); res['det2'].append(count(ker@w2)/120*kap)
    print('sim kappa',kap,{k:(round(float(np.mean(v)),3),round(float(np.std(v)/np.sqrt(len(v))),3)) for k,v in res.items()})
