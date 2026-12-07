# Referee recomputation, test 1: z of the comb template at fixed points, own code (joint LSQ with nuisance cubic).
import sys, numpy as np, mpmath as mp
dd=sys.argv[1]
th=np.loadtxt(dd+'/COM_PowerSpect_CMB-base-plikHM-TTTEEE-lowl-lowE-lensing-minimum-theory_R3.01.txt')
def pp(N):
    out=[]
    for n in range(2,N+1):
        f=[p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,int(p**.5)+1))]
        if len(f)==1: out.append((n,float(np.log(f[0]))))
    return out
PP=pp(97)
def T(w): return complex(mp.gamma(1-0.5j*w)*mp.gamma(0.5)/(2*mp.gamma(1.5-0.5j*w)))
def load(name,col):
    d=np.loadtxt(dd+'/COM_PowerSpect_CMB-%s-full_R3.01.txt'%name); m=d[:,0]>=30
    l=d[m,0]; D=d[m,1]; sig=0.5*(d[m,2]+d[m,3]); t=np.interp(l,th[:,0],th[:,col]); return l,D,sig,t
SP={'TT':load('TT',1),'TE':load('TE',2),'EE':load('EE',3)}
for k,(l,D,sig,t) in SP.items():
    r=(D-t)/sig; print(k,len(l),'chi2/N',r@r/len(l),'lag1,2,3',[round(float(np.corrcoef(r[:-j],r[j:])[0,1]),3) for j in (1,2,3)],'asym err max',float(np.max(np.abs(np.loadtxt(dd+'/COM_PowerSpect_CMB-%s-full_R3.01.txt'%k)[:,2]-np.loadtxt(dd+'/COM_PowerSpect_CMB-%s-full_R3.01.txt'%k)[:,3])[28:])))
def fit(members,a,s,t0):
    num=0;den=0
    for k in members:
        l,D,sig,t=SP[k]; x=np.log(l/694.0)
        tmpl=np.zeros(len(l))
        for n,L in PP:
            w=s*np.log(n)
            if w>100: continue
            Tw=T(w); tmpl+=-2*L*n**(-0.5-a)*abs(Tw)*np.cos(w*x+t0*np.log(n)+np.angle(Tw))
        y=(D-t)/sig; A=np.stack([t/sig*x**j for j in range(4)],1); m=t/sig*tmpl
        # project nuisance
        c,_,_,_=np.linalg.lstsq(A,m,rcond=None); mp_=m-A@c
        c2,_,_,_=np.linalg.lstsq(A,y,rcond=None); yp=y-A@c2
        num+=mp_@yp; den+=mp_@mp_
    return num/den, den**-0.5, num/den**0.5
for lab,mem,a,s,t0 in (('TT prior max',('TT',),0.5,46.528,55.65),('S-rep max',('TE','EE'),0.25,46.528,29.20),('S-rep a=.5',('TE','EE'),0.5,46.528,29.225),
                       ('S-blind best',('TE','EE'),0.25,4.328085+0.1*426,29.375),('S-joint best',('TT','TE','EE'),0.25,46.528,55.70),
                       ('P3 pol at TT t0 a=.25',('TE','EE'),0.25,46.528,55.65),('P3 a=.5',('TE','EE'),0.5,46.528,55.65),('P4 TT at pol point',('TT',),0.25,46.528,29.20),
                       ('P4 TE',('TE',),0.25,46.528,29.20),('P4 EE',('EE',),0.25,46.528,29.20)):
    e,sg,z=fit(mem,a,s,t0); print('%-24s a=%.2f s=%.3f t0=%.3f eps=%.4f +- %.4f z=%.2f'%(lab,a,s,t0,e,sg,z))
