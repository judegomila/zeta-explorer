# Referee (mathematics-and-claims) independent recomputation, part 1. mpmath only.
from mpmath import *
mp.dps = 40
def xi(s): return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
def Xi(z): return xi(0.5+1j*z)
def dlogxi(s):
    if abs(s-1)<1e-9: return 1+euler/2-log(4*pi)/2  # xi'/xi(1), classical; cross-checked below by limit
    return 1/s+1/(s-1)-log(pi)/2+0.5*digamma(s/2)+zeta(s,derivative=1)/zeta(s)
g=euler; g1=stieltjes(1); g2=stieltjes(2)
print("1 M(1) closed:",1+g+g**2+2*g1)
def M(s): return -zeta(s,derivative=1)/(s*(s-1)*zeta(s))-1/(s-1)**2+(1+g)/(s-1)
print("  M(1+1e-12):",M(mpf(1)+mpf(10)**-12))
print("  M(3):",M(3)," L(3):",-zeta(3,derivative=1)/zeta(3))
A=glaisher
print("  M(2):",M(2)," closed:",6*log(A)+g/2-log(2*pi)/2)
print("2 L_a:",[nstr(re(dlogxi(mpf(0.5)+a)),12) for a in (2,1,0.5,mpf('0.1'))])
print("  1+g/2-log(4pi)/2:",1+g/2-log(4*pi)/2, " limit s->1:",dlogxi(mpf(1)+mpf(10)**-15))
print("  xi''/xi(1/2):",diff(xi,0.5,2)/xi(0.5))
# 3 phase velocity
s=mpf(2)+30j
print("3 2phi' a=1.5,t=30:",2*re(dlogxi(s)))
# 4 first zeros of A_{1/2} = Re xi(1+it)
f=lambda t: re(xi(1+1j*t))
for t0 in (13.99,20.83,24.87,30.19):
    t=findroot(f,t0); print("4 t_n",nstr(t,12)," w_n",nstr(1/re(dlogxi(1+1j*t)),8))
# 5 tau at a=.25, t=g1
g1z=im(zetazero(1)); print("5 tau:",2*re(dlogxi(mpf(0.75)+1j*g1z)))
# 12 gram overlap
g2z=im(zetazero(2)); print("12 overlap:",0.5/abs(0.5+1j*(g2z-g1z)))
# 6 Remark(i)
b=mpf('0.3');L=10;a=mpf('0.1')
X=lambda z:(z*z+b*b)*sin(pi*L*z)/(pi*L*z)
def tau(t):
    z=t+1j*a
    return -2*im(diff(X,z)/X(z))
import numpy as np
ts=[mpf(k)/2000 for k in range(1,6001)]
vals=[tau(t) for t in ts]
mn=min(vals); print("6 min tau on (0,3]:",mn," at t=",ts[vals.index(mn)], " tau(0+):",vals[0])
print("  S pole: X(0.2i+0.1i)=",X(0.3j)," X(0.2i-0.1i)=",X(0.1j))
# 7 S_even, modular
GR=lambda s: pi**(-s/2)*gamma(s/2)
chi=lambda s: pi**(s-0.5)*gamma((1-s)/2)/gamma(s/2)
E=mpf('3.7'); th=arg(gamma(0.25+0.5j*E))-E/2*log(pi)
print("7 S_even diffs:",abs(GR(0.5+1j*E)/GR(0.5-1j*E)-exp(2j*th)),abs(GR(0.5+1j*E)/GR(0.5-1j*E)-1/chi(0.5+1j*E)))
print("  chi vs zeta ratio:",abs(chi(0.5+1j*E)-zeta(0.5+1j*E)/zeta(0.5-1j*E)))
Lam=lambda s: pi**(-s/2)*gamma(s/2)*zeta(s)
for k in (mpf('1.3'),mpf('2.1')+0.4j,mpf('0.7')-0.3j):
    S=Xi(2*k-0.5j)/Xi(2*k+0.5j)
    phi=Lam(2*(0.5+1j*k)-1)/Lam(2*(0.5+1j*k))
    print("  modular:",k,nstr(S*phi*(1-2j*k)/(1+2j*k),20))
# 8 constants
z3=zeta(3)
print("8 xi(3):",xi(3),3*z3/(2*pi)," xi(5)-15z5/2pi^2:",xi(5)-15*zeta(5)/(2*pi**2))
print("  c3:",16-14*z3+16*g**3+48*g*g1+24*g2, " 8*(log xi)'''(1):",8*diff(lambda s:log(xi(s)),1,3))
print("  psi''(1/2)/8:",polygamma(2,0.5)/8,-7*z3/4)
print("  L(3) via FE:",mpf(3)/2-g-log(2*pi)+zeta(-2,derivative=2)/(2*zeta(-2,derivative=1)))
print("  zeta'(-2):",zeta(-2,derivative=1),-z3/(4*pi**2))
print("  E+-E-:",mpf(2)/5*xi(3)*diff(xi,3), " K1:",pi**3/2250-pi/360)
print("  thermal:",quad(lambda E:E**2/(exp(2*pi*E)+1),[0,inf]),3*z3/(16*pi**3))
Lc=lambda s: (hurwitz(s,0.25)-hurwitz(s,0.75))/4**s
print("  L'(-1,chi4):",diff(Lc,-1),2*catalan/pi," L(-1,chi4):",Lc(-1))
print("  photon:",2*pi**4/(45*z3),pi*xi(4)/xi(3),30*z3/pi**4*mpf('1.0489e77'))
# 9 V(a)
def V(a):
    # 1/2 sum Lambda(n)^2 n^{-1-2a} = 1/2 sum_p log^2 p sum_k p^{-k(1+2a)}
    return 0.5*nsum(lambda k: primezeta_like(k,a),[1,inf]) if False else None
from sympy import primerange
import math
def Vnum(a,N=2000000):
    s=0.0
    for p in primerange(2,N):
        x=p**(-(1+2*a)); s+=math.log(p)**2*x/(1-x)
    return 0.5*s
print("9 V(1/2) partial(2e6):",Vnum(0.5)," tail ~",0.5*(math.log(2e6)+1)/2e6*1, " V(1):",Vnum(1.0))
# 10 lambda_-
for a in (0.05,0.1,0.25,0.5,1,2):
    s=mpf(0.5)+a
    arch=-log(pi)/2+0.5*digamma(s/2); fin=(dlogxi(s)-arch)
    print("10 a",a," lambda_- =",nstr(-arch/fin,7))
