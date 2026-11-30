# Referee part 2: (a) rerun Route-M validation (Bessel nu=0.3, N=200) with the authors' string_cf + independent CF evaluation;
# (b) independent Route-S check at a=2 for t<ln(2)/2 (own Nystrom discretisation); (c) gamma-factor Mellin check of g_2.
import os
import sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's03_hamiltonian'))
import mpmath as mp
import numpy as np
mp.mp.dps = 40
from string_cf import stieltjes_string, to_float, profile
for nu, N, bits in [(0.3, 200, 1500), (1.0, 200, 1500)]:
    nuq = mp.mpf(nu)
    lam = [mp.besseljzero(nuq, k) for k in range(1, N + 1)]
    x = [mp.nstr(v*v, 38) for v in lam]; mu = ["2"]*N
    Ltot = 1/(2*(nuq+1)); l0 = Ltot - sum(2/(v*v) for v in lam)
    r = stieltjes_string(x, mu, prec_bits=bits)
    cv = lambda v: mp.mpf(v.mid().str(45, radius=False)); l = [cv(v) for v in r["l"]]; m = [cv(v) for v in r["m"]]
    # independent evaluation of the continued fraction against the partial fraction at complex Z
    Z = mp.mpc(3.0, 2.0)
    cf = l[-1]
    for k in range(N-1, -1, -1):
        cf = 1/(-m[k]*Z + 1/cf)
        if k > 0: cf = l[k-1] + cf
    pf = sum(2/(mp.mpf(xx) - Z) for xx in x)
    print(f"(a) nu={nu} N={N}: |CF-PF|/|PF| = {mp.nstr(abs(cf-pf)/abs(pf),5)}; all l>0: {all(v>0 for v in l)}, all m>0: {all(v>0 for v in m)}")
    # truncated m(z)/z vs exact Bessel ratio at z^2=Z
    z = mp.sqrt(Z); ex = mp.besselj(nuq+1, z)/(z*mp.besselj(nuq, z))
    print("    l0+PF vs J_{nu+1}/(z J_nu):", mp.nstr(abs(l0+pf-ex),5))
    pr = profile(float(l0), [float(v) for v in l], [float(v) for v in m])
    p = 2*nu+1; worst = 0
    for k in range(N):
        t = pr["t"][k]
        if 0.05 <= t <= 0.9:
            worst = max(worst, abs(pr["gamma"][k]/(1-t)**(-p) - 1))
    print(f"    max rel err of gamma vs (1-t)^-(2nu+1) on 0.05<=t<=0.9 (truth at the code's own t_k): {worst:.3e}")
# (c) Mellin transform of g_2 against gamma-factor ratio
g2 = lambda x: 2*mp.pi**2*(1-x)*(5*x-3)
gam = lambda s: 0.5*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)
s = mp.mpc(4.5, 0.7)   # s = 1/2 - i z, z = 0.7+4i
lhs = mp.quad(lambda x: g2(x)*x**(s-1), [0, 1]); rhs = gam(s-2)/gam(s+2)
print("(c) int_0^1 g_2(x) x^{s-1} dx vs gamma(s-2)/gamma(s+2):", mp.nstr(lhs, 15), mp.nstr(rhs, 15), mp.nstr(abs(lhs-rhs), 5))
# Suzuki's general formula for g_omega at omega=2 vs closed form
def gS(x, w=mp.mpf(2)):
    return 2*mp.pi**w/mp.gamma(w)*(x**(2-w)*(1-x*x)**(w-1) - w*x**(w-1)*mp.quad(lambda t: t**(mp.mpf(1)/2-w)*(1-t)**(w-1), [x*x, 1]))
print("    Suzuki g_omega(0.37), omega=2:", mp.nstr(gS(mp.mpf('0.37')), 15), " closed form:", mp.nstr(g2(mp.mpf('0.37')), 15))
# (b) Route S, n=1 only, t < ln2/2
def k2(u):
    return np.where(u > 0, np.exp(-u/2)*2*np.pi**2*(1-np.exp(-u))*(5*np.exp(-u)-3), 0.0)
def gamma_S(t, n):
    xs = np.linspace(-t, t, 2*n+1); h = xs[1]-xs[0]
    w = np.full(2*n+1, h); w[0] = w[-1] = h/2
    K = k2(xs[:, None] + xs[None, :])
    Ms = np.sqrt(w)[:, None]*K*np.sqrt(w)[None, :]
    ev = np.linalg.eigvalsh(Ms)
    return (np.prod(1+ev)/np.prod(1-ev))**2, np.max(np.abs(ev))
paper = {0.05: 1.365651759, 0.1: 2.707592149, 0.2: 17.33715115, 0.3: 266.0910069}
for t, pv in paper.items():
    g1, n1 = gamma_S(t, 400); g2_, n2 = gamma_S(t, 800); g3, n3 = gamma_S(t, 1600)
    rich = g3 + (g3-g2_)/3
    print(f"(b) t={t}: gamma_S n=400/800/1600 = {g1:.9f} {g2_:.9f} {g3:.9f}  Richardson {rich:.9f}  paper {pv}  rel diff {rich/pv-1:.2e}  1-||K||={1-n3:.4f}")
