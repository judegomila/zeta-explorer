import math, mpmath as mp
from flint import arb, acb, ctx
from xi_lib import *
ctx.prec = 128
mp.mp.dps = 30
# xi check vs mpmath
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
a = 0.3; x = 17.3
F = XiFunc("0.3")
u, ld = F.unit_and_ld(arb("17.3"))
s = mp.mpc(0.5 + mp.mpf("0.3"), mp.mpf("17.3"))
v = xi(s); print("unit", u, complex(v/abs(v)))
print("ld", ld, mp.diff(xi, s)/xi(s))
# DH
D = DHFunc("0.3085")
print("kappa", D.kap)
s0 = acb("0.808517", "85.699348")
print("f(rho)=", D.f_series(s0)[0])
# functional eq: xi_DH(s) = xi_DH(1-s)
def xidh(s):
    f0, _ = D.f_series(s)
    return (arb(5)/arb.pi())**(s/2) * ((s+1)/2).gamma() * f0
s1 = acb("0.3", "2.7")
print("FE:", xidh(s1), xidh(1 - s1))
# zeros of A_a for xi, a=0.5, to 60
zs, info, _ = zeros_and_weights(XiFunc("0.5"), 60.0)
print(info); print([ (float(l.mid()), 1/float(d.mid())) for l, d in zs][:8])
zs, info, _ = zeros_and_weights(XiFunc("0.01"), 60.0)
print(info); print([ (float(l.mid()), 1/float(d.mid())) for l, d in zs][:8])
G = DisplacedXi("0.2", mp.nstr(mp.zetazero(1).imag, 35), mp.nstr(mp.zetazero(2).imag, 35), "17.5", "0.3")
zs, info, _ = zeros_and_weights(G, 60.0)
print(info); print([ (float(l.mid()), 1/float(d.mid())) for l, d in zs][:8])
# derivative check for control by finite difference of phase
v1,_ = G.unit_ld_arb(arb("17.4")); v2,_=G.unit_ld_arb(arb("17.4")+arb("1e-12")); _,ld=G.unit_ld_arb(arb("17.4"))
print("fd phi'", ((v2/v1).log().imag/arb("1e-12")), ld.real)
