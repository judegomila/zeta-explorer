# Referee: which null (white vs empirical-autocovariance coloured) matches the data's grid-mean z^2 of the comb statistic for TE+EE and TT?
import sys, numpy as np
from scipy.special import loggamma
dd=sys.argv[1]; NS=400; rng=np.random.default_rng(99)
th=np.loadtxt(dd+'/COM_PowerSpect_CMB-base-plikHM-TTTEEE-lowl-lowE-lensing-minimum-theory_R3.01.txt')
PP=[(n,np.log(p)) for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97) for n in [p**k for k in range(1,7) if p**k<=97]]
T=lambda w: np.exp(loggamma(1-0.5j*w)-loggamma(1.5-0.5j*w))*np.sqrt(np.pi)/2
ch={}
for name,col in (('TT',1),('TE',2),('EE',3)):
    d=np.loadtxt(dd+'/COM_PowerSpect_CMB-%s-full_R3.01.txt'%name); m=d[:,0]>=30; l=d[m,0]; sig=.5*(d[m,2]+d[m,3]); t=np.interp(l,th[:,0],th[:,col])
    r=(d[m,1]-t)/sig; g=t/sig; x=np.log(l/694.); Q,_=np.linalg.qr(np.stack([g*x**k for k in range(4)],1)); r=r-Q@(Q.T@r)
    ac=np.array([np.mean(r[:len(r)-k]*r[k:]) for k in range(11)]); M=8192; c=np.zeros(M); c[:11]=ac; c[-10:]=ac[1:][::-1]
    Pk=np.clip(np.fft.rfft(c).real,0.05,None)
    w=rng.standard_normal((len(l),NS)); big=rng.standard_normal((M,NS)); col_=np.fft.irfft(np.fft.rfft(big,axis=0)*np.sqrt(Pk)[:,None],n=M,axis=0)[:len(l)]
    ch[name]=dict(g=g,x=x,Q=Q,r=r,w=w-Q@(Q.T@w),c=col_-Q@(Q.T@col_))
t0s=np.arange(0,100,1.0); out={}
for combo in (('TE','EE'),('TT',)):
    acc=np.zeros(3); accw=np.zeros(NS); accc=np.zeros(NS); n=0
    for s in np.arange(3/np.log(2),60/np.log(2),1.0):
        te=[(a,b) for a,b in PP if s*np.log(a)<=100]; ns=np.array([a for a,_ in te],float); Ls=np.array([b for _,b in te]); w=s*np.log(ns); Tw=T(w)
        G=0;b=0;bw=0;bc=0
        for k in combo:
            c=ch[k]; B=c['g'][:,None]*np.concatenate([np.cos(np.outer(c['x'],w)),np.sin(np.outer(c['x'],w))],1); B=B-c['Q']@(c['Q'].T@B)
            G=G+B.T@B; b=b+B.T@c['r']; bw=bw+B.T@c['w']; bc=bc+B.T@c['c']
        for a in (0.25,0.5,1.0):
            ph=np.outer(t0s,np.log(ns))+np.angle(Tw)[None,:]; wt=-2*Ls*ns**(-.5-a)*np.abs(Tw); U=np.concatenate([wt*np.cos(ph),-wt*np.sin(ph)],1)
            den=np.einsum('ti,ti->t',U@G,U); acc[0]+=np.sum((U@b)**2/den); accw+=np.sum((U@bw)**2/den[:,None],0); accc+=np.sum((U@bc)**2/den[:,None],0); n+=len(t0s)
    d=acc[0]/n; W=accw/n; C=accc/n
    print('+'.join(combo),'grid-mean z^2: data %.3f | white sims %.3f +- %.3f (frac >= data %.3f) | coloured sims %.3f +- %.3f (frac >= data %.3f)'%(d,W.mean(),W.std(),(W>=d).mean(),C.mean(),C.std(),(C>=d).mean()))
