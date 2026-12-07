import numpy as np
from math import pi
rng=np.random.default_rng(11)
def levels(n=600):
    A=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)); H=(A+A.conj().T)/2; e=np.linalg.eigvalsh(H)
    x=np.clip(e/(2*np.sqrt(n)),-1,1); return n*(0.5+(x*np.sqrt(1-x*x)+np.arcsin(x))/pi)
def rice(kappa):
    from scipy.integrate import quad
    M=lambda k: quad(lambda T: T**k*np.exp(-kappa*T)*T/(2*pi),0,2*pi)[0]+quad(lambda T: T**k*np.exp(-kappa*T),2*pi,np.inf)[0]
    return np.sqrt(M(4)/M(2))/(2*pi)*kappa
for kap in (1.881,3.762):
    eta=kap/2; v=[]
    for it in range(240):
        u=levels(); E=np.arange(200,400,eta/16); X=E[:,None]-u[None,:]; y=(eta/(X**2+eta**2)).sum(1)
        v.append(np.sum((y[1:-1]>y[:-2])&(y[1:-1]>=y[2:]))/200*kap)
    v=np.array(v); print('kappa',kap,'GUE maxima per level x kappa: sim %.4f +- %.4f ; Gaussian Rice (GUE form factor) %.4f ; ratio %.4f +- %.4f'%(v.mean(),v.std()/np.sqrt(len(v)),rice(kap),v.mean()/rice(kap),v.std()/np.sqrt(len(v))/rice(kap)))
