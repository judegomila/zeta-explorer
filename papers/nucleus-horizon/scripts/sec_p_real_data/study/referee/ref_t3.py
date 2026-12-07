# Referee recomputation of test 3 by a different method: pair sums (no grid).
# int tau^2 dt = sum_{m,n} 2pi * 4a/((g_m-g_n)^2+4a^2); int tau*L dt ~ sum_n 2pi L(g_n) + ...
import sys, gzip, numpy as np, mpmath as mp
g=np.array([float(x) for x in gzip.open(sys.argv[1],'rt').read().split()]); print(len(g),g[999999+1-1],g[1999999])
A=g[1000000]+60; B=g[1999999]-60; T=B-A; print('window',A,B,T)
iA=np.searchsorted(g,A); iB=np.searchsorted(g,B); gw=g[iA:iB]; N=len(gw); print('zeros in window',N)
L=lambda t: np.log(t/(2*np.pi))
# analytic window averages
F=lambda t: t*(np.log(t/(2*np.pi))-1)
meanL=(F(B)-F(A))/T
G2=lambda t: t*(L(t)**2-2*L(t)+2); meanL2=(G2(B)-G2(A))/T
def mexp(a): 
    c=1-2*a; return (2*np.pi)**(2*a)*(B**c-A**c)/c/T
# primes
NP=10**7; s=np.ones(NP+1,bool); s[:2]=False
for i in range(2,int(NP**.5)+1):
    if s[i]: s[i*i::i]=False
ps=np.nonzero(s)[0].astype(float)
def V4(a):
    # 4V = 2 sum Lambda(n)^2 n^(-1-2a); prime powers: sum_p (log p)^2 x/(1-x), x=p^(-1-2a); tail int_NP^inf log t * t^(-1-2a) dt
    x=ps**(-1-2*a); tot=np.sum(np.log(ps)**2*x/(1-x)); tail=NP**(-2*a)*(np.log(NP)/(2*a)+1/(4*a*a))
    return 2*(tot+tail)
def Aprod(e):
    return float(np.prod(1-(1-ps[:200000]**(-e))**2/(ps[:200000]-1)**2))
R=400.0
for a in (0.05,0.1,0.25,0.5,1.0):
    tot=0.0; K=int(R*2.2)  # neighbours index range (density<=1.93)
    # sum over pairs with |d|<=R, m in window
    acc=0.0
    for k in range(1,K+1):
        d=g[iA+k:iB+k]-gw; mk=d<=R; acc+=np.sum(8*np.pi*a/(d[mk]**2+4*a*a))
        d=gw-g[iA-k:iB-k]; mk=d<=R; acc+=np.sum(8*np.pi*a/(d[mk]**2+4*a*a))
    self_=N*2*np.pi/a
    # tail |d|>R with smooth density L(g)/2pi : 2*int_R^inf 8 pi a/(d^2+4a^2) dd * L/2pi
    tail=np.sum(L(gw))/(2*np.pi)*2*8*np.pi*a*(np.pi/2-np.arctan(R/(2*a)))/(2*a)
    m2=(acc+self_+tail)/T
    cross=2*np.pi*np.sum(L(gw))/T
    var=m2-2*cross+meanL2
    reg=V4(a)-mexp(a)/(2*a*a)
    cs=V4(a)+2*mexp(a)*float(mp.zeta(1-2*a)*mp.zeta(1+2*a))*Aprod(2*a) if a<0.5 else float('nan')
    print('a=%.2f  4V=%.6f <e^-2aL>=%.6g  var(pair)=%.6f  registered=%.6f  CS=%.6f  class-only=%.5f  coefCS=%.4f'%(a,V4(a),mexp(a),var,reg,cs,(1-mexp(a)*1)/(2*a*a) , -2*float(mp.zeta(1-2*a)*mp.zeta(1+2*a))*Aprod(2*a) if a<0.5 else 0))
