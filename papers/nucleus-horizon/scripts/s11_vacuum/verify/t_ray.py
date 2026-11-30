import mpmath as mp
mp.mp.dps = 50
half = mp.mpf(1)/2
a = mp.mpf('0.3'); T = mp.mpf(40)
def xi(s):
    if mp.re(s) < half: s = 1 - s
    return s*(s-1)/2*mp.exp(-(s/2)*mp.log(mp.pi) + mp.loggamma(s/2))*mp.zeta(s)
Xi = lambda z: xi(half + 1j*z)
Sm = lambda z: Xi(z - 1j*a)/Xi(z + 1j*a)
G = lambda z: mp.exp(1j*mp.pi*a/2)*(z/(2*mp.pi))**(-a)
f = lambda y: Sm(T+1j*y) - G(T+1j*y)
pts = [0, a/2, a, a+half, a+1, a+2, a+4, a+8, a+20, a+60]
fin = mp.quad(f, pts)
target = mp.mpf('28.68176142129266484249613343268937572032') - (2*mp.pi)**a*T**(1-a)*mp.cos(mp.pi*a/2)/(1-a)
for md in (6, 8, 10):
    tl, err = mp.quad(f, [a+60, mp.inf], maxdegree=md, error=True)
    print(md, mp.nstr(mp.im(fin+tl) - target, 8), err)
# log substitution
g = lambda v: f((a+60)*mp.exp(v))*(a+60)*mp.exp(v)
tl2, err = mp.quad(g, [0, 20, 60, 150, 400, 1000], error=True)
print('logsub', mp.nstr(mp.im(fin+tl2) - target, 8), err)
