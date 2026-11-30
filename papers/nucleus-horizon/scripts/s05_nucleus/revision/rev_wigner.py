# phi' - sin(2 phi)/(2t) for the two-rail system (referee physics finding 5); and Remark 4.1(i)
import mpmath as mp
mp.mp.dps=30
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
def lx(s):  # xi'/xi
    return 1/s+1/(s-1)-mp.log(mp.pi)/2+mp.digamma(s/2)/2+mp.zeta(s,derivative=1)/mp.zeta(s)
for a in (mp.mpf(1)/2, mp.mpf(1)/4, mp.mpf(1)/10):
    mn=None
    t=mp.mpf('0.5')
    while t<=60:
        s=mp.mpf(1)/2+a+1j*t
        v=xi(s); dphi=mp.re(lx(s)); m=mp.im(v)/mp.re(v)
        marg=dphi-(m/(1+m*m))/t
        if mn is None or marg<mn[0]: mn=(marg,t)
        t+=mp.mpf('0.37')
    print('a',a,'min margin',mp.nstr(mn[0],6),'at t',mn[1])
# Remark: X(z)=(z^2+b^2) sin(pi L z)/(pi L z), b=.3,L=10,a=.1 ; phi = arg X(t+ia)
b,L,a=mp.mpf('0.3'),10,mp.mpf('0.1')
X=lambda z:(z*z+b*b)*mp.sin(mp.pi*L*z)/(mp.pi*L*z)
dphi=lambda t: mp.im(mp.diff(X,t+1j*a)/X(t+1j*a))
mn=min(dphi(mp.mpf(k)/2000) for k in range(1,6001))
print('min phi_prime',mn,'tau',2*mn)
