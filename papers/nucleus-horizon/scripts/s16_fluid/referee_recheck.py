# Referee recomputation (independent of the other scripts). Each run used an 8 GB memory cap.
import json, math, os
from mpmath import mp, mpf, mpc, zeta, gamma, pi, log, exp, sqrt, quad, diff, re, im, inf, loggamma, euler, zetazero, primepi, nsum, hurwitz, findroot, cos, fabs, conj, siegeltheta
mp.dps = 30
R = {}
def xi(s): return s*(s-1)/2*pi**(-s/2)*gamma(s/2)*zeta(s)
def GR(s): return pi**(-s/2)*gamma(s/2)
# ---- 1 theta transform (Prop 1)
def h(t):
    tot = mpf(0)
    n = 1
    while True:
        term = (pi**2*n**4*t**2 - mpf(3)/2*pi*n**2*t)*exp(-pi*n*n*t)
        tot += 2*term
        if n*n*t > 40 and fabs(term) < mpf(10)**(-40): break
        n += 1
        if n > 4000: break
    return tot
def hs(t):  # use symmetry for small t
    return h(t) if t >= 1 else h(1/t)/sqrt(t)
def mell(s):
    f = lambda r: hs(exp(2*r))*exp(s*r)*2   # t = e^{2r}, dt/t = 2 dr
    return quad(f, [-4,-2,-1,0,1,2,4])
errs = []
for s in (mpc(2.5,3), mpc(0.3,7), mpf(-1.7), mpc(0.5,14.134725141734693)):
    errs.append(float(abs(mell(s)-xi(s))/max(abs(xi(s)),mpf(10)**-20)))
R['prop1_theta_transform_relerr_or_abs'] = errs
R['h_symmetry_err'] = float(abs(h(mpf('0.37'))*1 - sqrt(1/mpf('0.37'))*h(1/mpf('0.37'))))  # h(t)=h(1/t)/sqrt t
# ---- 2 two-arm identity by genuine 2-D quadrature in (log t2, log x) (not rotated)
def two_arm(alpha, beta):
    f = lambda p, q: hs(exp(p-q))*hs(exp(p+q))*exp(alpha*p+beta*q)
    mp.dps = 15
    v = 2*quad(f, [-5,-2.5,0,2.5,5], [-5,-2.5,0,2.5,5])
    mp.dps = 30
    return v
a = mpf('0.3'); z = mpf('1.7')
lhs = two_arm(mpf(1)/2 - 1j*z, a)
E = xi(mpf(1)/2 + a - 1j*z); Es = xi(mpf(1)/2 - a - 1j*z)
A = (E+Es)/2; B = 1j*(E-Es)/2
R['two_arm_relerr'] = float(abs(lhs-E*Es)/abs(E*Es)); R['A2+B2-EEs'] = float(abs(A*A+B*B-E*Es))
# T-duality a -> -a exchanges E and E#
R['Tdual_swap'] = float(abs(xi(mpf(1)/2 - a - 1j*z) - Es))
# ---- 3 AFP rewriting algebra
zz = mpf('0.83'); Rr = mpf('1.9'); s = (1-1j*zz)/2
lhs = 2*GR(2*s)*zeta(2*s)*GR(2*s-1)*zeta(2*s-1)*(Rr**(1-2*s)+Rr**(2*s-1))
rhs = 16*cos(zz*log(Rr))*xi(1-1j*zz)*xi(-1j*zz)/(zz**2*(1+zz**2))
R['AFP_rewrite_relerr'] = float(abs(lhs-rhs)/abs(rhs))
# ---- 4 R^4 ratio
R['R4'] = [str(pi**2/(3*zeta(3))), str(3*xi(2)/xi(3))]
# ---- 5 adelic: Gamma_inf(s) * zeta(s)/zeta(1-s) = 1 ; FW three-fold; chi = 1/Gamma_inf
def Ginf(s): return GR(s)/GR(1-s)
def chi(s): return 2**s*pi**(s-1)*mp.sin(pi*s/2)*gamma(1-s)   # independent formula for chi
ss = [mpc(0.3,0.4), mpc(0.25,-1.1)]; ss.append(1-ss[0]-ss[1])
prod = 1
for s_ in ss: prod *= Ginf(s_)*zeta(s_)/zeta(1-s_)
R['adelic_product_minus_1'] = float(abs(prod-1))
R['chi_times_Ginf_minus_1'] = float(abs(chi(ss[0])*Ginf(ss[0])-1))
R['zeta_FE_err'] = float(abs(zeta(ss[0]) - chi(ss[0])*zeta(1-ss[0])))
# convergent-region check of the local product with truncated Euler product: prod_p Gamma_p(s) = zeta(s)/zeta(1-s) needs Re s>1 and Re(1-s)>1: never
# local identity Gamma_p(s) = Theta^(p)_{1/2-s}(0)
p = 7; s_ = mpc(0.3,0.4); zp = lambda u: 1/(1-mpf(p)**(-u))
R['local_theta_identity'] = float(abs((1-mpf(p)**(s_-1))/(1-mpf(p)**(-s_)) - zp(mpf(1)/2-(mpf(1)/2-s_))/zp(mpf(1)/2+(mpf(1)/2-s_))))
Ee = mpf('3.3'); R['Ginf_phase_vs_siegeltheta'] = float(abs(Ginf(mpf(1)/2+1j*Ee) - exp(2j*siegeltheta(Ee))))
# ---- 6 links on row t = 0
nu = mpf(1)/4
def g(s): return log(s*(s-1)/2) - s/2*log(pi) + loggamma(s/2)
def w(xc): return -2*nu*diff(lambda u: log(xi(mpf(1)/2 + 1j*u)), xc)
x0 = mpf(17); a0 = mpf('0.3'); s0 = mpf(1)/2 + a0 + 1j*x0
L = diff(xi, s0)/xi(s0)
U = -diff(lambda sg: log(abs(zeta(sg+1j*x0))), mpf(1)/2+a0)
VarE = diff(lambda sg: log(abs(zeta(sg+1j*x0))), mpf(1)/2+a0, 2)
wv = w(x0+1j*a0); wx = diff(w, x0+1j*a0)
R['link1_err'] = float(abs(im(wv) - 2*nu*(-U + re(diff(g, s0)))))
R['link1b_err'] = float(abs(im(wv) - nu*2*re(L)))
R['link2_err'] = float(abs(re(wx) - 2*nu*(VarE + re(diff(g, s0, 2)))))
R['Re g2 at x=14, sigma=1/2'] = float(re(diff(g, mpc(0.5,14), 2)))
# ---- 7 Laurent / primon numbers
v = mpf('1e-3')
R['U-1/v'] = str(-diff(lambda sg: log(zeta(sg)), 1+v) - 1/v)
R['Cv v^2'] = str((1+v)**2*diff(lambda sg: log(zeta(sg)), 1+v, 2)*v*v)
v = mpf('0.01'); R['(beta-1)U at 0.01'] = str(-v*diff(lambda sg: log(zeta(sg)), 1+v))
R['log|zeta(1/2)|'] = str(log(abs(zeta(mpf(1)/2)))); R['U(1/2)'] = str(-diff(zeta, mpf(1)/2)/zeta(mpf(1)/2))
R['S(1/2)'] = str(log(abs(zeta(mpf(1)/2))) - mpf(1)/2*diff(zeta, mpf(1)/2)/zeta(mpf(1)/2))
# sieve
def primes_upto(n):
    sv = bytearray([1])*(n+1); sv[0:2] = b'\0\0'
    for i in range(2, int(n**0.5)+1):
        if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
    return [i for i in range(n+1) if sv[i]]
for X in (199, 10**4, 10**6):
    ps = primes_upto(X)
    R['Phi_N=%d' % len(ps)] = {str(sg): sum(-math.log1p(-q**(-sg)) for q in ps) for sg in (2, 1.1, 1, 0.75, 0.5)}
ps = primes_upto(199); R['P46'] = {str(sg): sum(-math.log1p(-q**(-sg)) for q in ps)/46 for sg in (3, 2, 1, 0.75, 0.5)}
R['mertens N=46'] = float(euler + log(log(199)))
C = -sum(mp.primezeta(k)/k for k in range(2, 80)); R['C one-particle'] = str(C)
# ---- 8 zero well, C_v sign on critical line, Littlewood mean
g1 = im(zetazero(1))
R['VarE*(d^2) at first zero'] = [float(diff(lambda sg: log(abs(zeta(sg+1j*g1))), mpf(1)/2+d, 2)*d*d) for d in (mpf('0.1'), mpf('0.01'), mpf('0.001'))]
fV = lambda x: diff(lambda sg: log(abs(zeta(sg+1j*x))), mpf(1)/2, 2)
R['VarE sign change on sigma=1/2'] = str(findroot(fV, mpf('5.5')))
mp.dps = 15
def mean_logzeta(sg, T0, T, n):
    hstep = (T-T0)/n
    return sum(float(log(abs(zeta(mpc(sg, T0+(k+0.5)*hstep))))) for k in range(n))/n
import mpmath
NT = lambda T: int(mpmath.nzeros(T))
R['N(500)'] = NT(500); R['N(2000)'] = NT(2000)
R['2piN/(T-10)'] = [2*math.pi*NT(500)/490, 2*math.pi*NT(2000)/1990]
R['2piN/T'] = [2*math.pi*NT(500)/500, 2*math.pi*NT(2000)/2000]
R['mean logzeta sigma=.45 [10,500] n=20000'] = mean_logzeta(0.45, 10, 500, 20000)
R['pred .05*2piN(500)/490'] = 0.05*2*math.pi*NT(500)/490
# mean square
sg = 0.75; T0, T, n = 10, 510, 20000
R['mean|zeta|^2 sigma=.75 [10,510] vs zeta(1.5)'] = [sum(float(abs(zeta(mpc(sg, T0+(k+0.5)*(T-T0)/n)))**2) for k in range(n))/n, float(zeta(1.5))]
# ---- 9 string numbers
R['hagedorn beta_H/sqrt(alpha)'] = dict(bosonic=float(4*pi), typeII=float(2*sqrt(2)*pi), heterotic=float((2+sqrt(2))*pi))
R['T_H sqrt(alpha)'] = dict(bosonic=float(1/(4*pi)), typeII=float(1/(2*sqrt(2)*pi)), heterotic=float(1/((2+sqrt(2))*pi)))
R['l(T_loc=T_H)/sqrt(alpha)'] = dict(bosonic=float(4*pi/(2*pi)), typeII=float(2*sqrt(2)*pi/(2*pi)), heterotic=float((2+sqrt(2))/2))
R['T(beta=2pi sqrt alpha)/T_H'] = dict(bosonic=2.0, typeII=math.sqrt(2), heterotic=(2+math.sqrt(2))/2)
R['heterotic thermal-duality fixed point beta^2 = beta_H * beta_H_dual /alpha'] = float((2+sqrt(2))*(2-sqrt(2))*pi**2)  # = 2 pi^2
R['T_sd/T_H heterotic with beta_sd = sqrt2 pi'] = float((2+sqrt(2))/sqrt(2))
R['vacuum'] = dict(zeta_m1=str(zeta(-1)), hurwitz=str(zeta(-1, mpf(1)/2)), NS_per_dim=str(-mpf(1)/24-mpf(1)/48), pair=str(-mpf(1)/24+mpf(1)/48), twist=str(mpf(1)/16-mpf(2)/24), cardy=str(-zeta(2)/(2*pi**2)))
# partition numbers of 24 bosons: check log d(N) ~ 4 pi sqrt N
def p24(N):
    c = [0]*(N+1); c[0] = 1
    for k in range(1, N+1):
        for _ in range(24):
            for m in range(k, N+1): c[m] += c[m-k]
    return c
c = p24(300); R['log d(300)/(4 pi sqrt 300)'] = math.log(c[300])/(4*math.pi*math.sqrt(300))
# ---- 10 GR numbers
G = 6.67430e-11; cc = 2.99792458e8; hb = 1.054571817e-34; kB = 1.380649e-23; Ms = 1.98847e30; MeV = 1.602176634e-13
M = 10*Ms; rs = 2*G*M/cc**2
R['tau_h 10Msun s'] = 4*G*M/(3*cc**3); R['tau_h 4e6 s'] = 4*G*4e6*Ms/(3*cc**3); R['tau_max 10Msun'] = math.pi*G*M/cc**3
rho0 = 0.16e45*1.66053907e-27; P = 4.27*MeV*1e45; L = 7.4e-15
R['tide ratio horizon 10Msun'] = rho0*L*L*4/(9*R['tau_h 10Msun s']**2)/P
R['tide ratio horizon 4e6'] = rho0*L*L*4/(9*R['tau_h 4e6 s']**2)/P
R['tau nucleus s'] = (2/3)*L*math.sqrt(rho0/P); R['fm/c'] = 1e-15/cc; R['ratio at fm/c'] = (R['tau nucleus s']/R['fm/c'])**2
tP = math.sqrt(hb*G/cc**5); R['tP'] = tP; R['ratio at tP'] = (R['tau nucleus s']/tP)**2
R['NS disruption: stiffness 100 MeV/fm3'] = (2/3)*12e3*math.sqrt(rho0/(100*MeV*1e45)); R['NS disruption: stiffness 4.27'] = (2/3)*12e3*math.sqrt(rho0/P)
R['NS Roche-type 1/sqrt(3 pi G rho_mean), 1.4 Msun 12 km'] = 1/math.sqrt(3*math.pi*G*1.4*Ms/(4/3*math.pi*12e3**3))
R['tau rho0 dust, w=1/3'] = [1/math.sqrt(6*math.pi*G*rho0), 0.75/math.sqrt(6*math.pi*G*rho0)]
rho_h = lambda M: 3*cc**6/(32*math.pi*G**3*M**2)
R['rho_h/rho0'] = [rho_h(M)/rho0, rho_h(4e6*Ms)/rho0, rho_h(4e6*Ms)]
R['T_Hawking 10Msun K'] = hb*cc**3/(8*math.pi*G*M*kB)
hbc = 197.3269804
R['T_loc MeV at 256, 31.4, 1.75, 0.20 fm'] = [hbc/(2*math.pi*l) for l in (256, 31.4, 1.75, 0.20)]
R['T_loc K at 1mm, 1A'] = [hbc/(2*math.pi*l)*MeV/kB for l in (1e12, 1e5)]
R['l weight = stiffness fm'] = 7.4*147.7/4.27
R['membrane eta kg/s'] = cc**3/(16*math.pi*G); R['eta/s over hbar/kB'] = (cc**3/(16*math.pi*G))/(kB*cc**3/(4*G*hb))*kB/hb*4*math.pi
R['membrane pressure at 1 fm N/m'] = cc**4/(8*math.pi*G*1e-15)
# Buchdahl
q = lambda y: math.sqrt(1-1/y); Pc = lambda y: (1-q(y))/(3*q(y)-1)
y = 9/8+1e-7; R['Buchdahl residue'] = Pc(y)*1e-7; R['Pc at R=3rs, 1.5 rs'] = [Pc(3), Pc(1.5)]
R['parabola spinodal'] = 4.2667*(4/9)*(-1/3)
R['QNM Im/kappa l=2, eikonal'] = [0.08896*4, 4/(2*3*math.sqrt(3))]
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's16_fluid', 'referee_recheck.json'), 'w'), indent=1, default=str)
for k, v_ in R.items(): print(k, ':', v_)
