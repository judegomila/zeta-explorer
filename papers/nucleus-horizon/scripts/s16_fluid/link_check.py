# Check (t = 0): Burgers field w = -2 nu d_x log H (nu = 1/4, H(x,0) = xi(1/2+ix)/8) continued to x + i a
# against the bridge time delay tau_a(x) = 2 Re (xi'/xi)(1/2 + a + i x) of MODEL.md 1.2.
# Claim: Im w(x + i a, 0) = nu * tau_a(x), Re w(x + i a, 0) = 2 nu Im (xi'/xi)(1/2 + a + i x).
import mpmath as mp
mp.mp.dps = 40
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
def H0(x): return xi(mp.mpf(1)/2 + 1j*x)/8
nu = mp.mpf(1)/4
worst = 0
for (x,a) in [(14.0,0.3),(21.5,0.05),(30.0,0.5),(47.3,0.75),(60.2,1.2),(95.2,0.1)]:
    z = mp.mpc(x,a)
    w = -2*nu*mp.diff(H0,z)/H0(z)
    s = mp.mpf(1)/2 + a + 1j*x
    L = mp.diff(xi,s)/xi(s)
    tau = 2*mp.re(L)
    e1 = abs(mp.im(w)-nu*tau); e2 = abs(mp.re(w)-2*nu*mp.im(L))
    worst = max(worst,e1,e2)
    print(f"x={x} a={a}  Im w={mp.nstr(mp.im(w),15)}  nu*tau_a={mp.nstr(nu*tau,15)}  |diff|={mp.nstr(e1,3)}  Re-part diff={mp.nstr(e2,3)}")
print("worst abs diff", mp.nstr(worst,3))
# pole-pair shock identity: w(x) = -2nu*2(x-c)/((x-c)^2+b^2): max-min = 4nu/b
b=mp.mpf('0.16'); f=lambda x: -2*nu*2*x/(x*x+b*b)
print("Delta*b for a pole pair:", mp.nstr((f(-b)-f(b))*b,20), " (4 nu = 1)")
