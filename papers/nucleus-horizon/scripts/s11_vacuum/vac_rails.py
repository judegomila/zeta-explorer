# single-rail quantities: L2 norms of the rails, values at the vacuum point t = 0, owner's E_+-, PSLQ
import os
import json
from mpmath import (mp, mpf, mpc, zeta, gamma, pi, log, euler, glaisher, apery, stieltjes, catalan, quad, diff, nstr, pslq, sqrt,
                    sin, cos, cosh, sinh, psi)
mp.dps = 40
R = {}
def put(k, v): R[k] = nstr(v, 34); print(f"{k:50s} {nstr(v, 34)}")
def xi(s):
    s = mpc(s)
    if s.real > 0.5: s = 1 - s
    v = (s-1)*pi**(-s/2)*gamma(s/2+1)*zeta(s)
    return v
import sys
SKIP = len(sys.argv) > 1
def Xi(z): return xi(mpf(1)/2 + 1j*z)
half = mpf(1)/2
# --- L2 norms of the rails
pts = [mpf(v) for v in range(0, 91, 2)]
def Nrm(a): return 2*quad(lambda t: abs(Xi(mpc(t, a)))**2, pts)
N0 = Nrm(0); put("N_0 = int Xi(t)^2 dt", N0)
for a in ([] if SKIP else [mpf(1)/10, half, 1, 2, 4]):
    Na = Nrm(a)
    A2 = 2*quad(lambda t: (Xi(mpc(t, a)).real)**2, pts); B2 = 2*quad(lambda t: (Xi(mpc(t, a)).imag)**2, pts)
    put(f"a={a}: int |E_a|^2", Na); put(f"a={a}: int A_a^2", A2); put(f"a={a}: int B_a^2", B2)
    put(f"a={a}: int A^2 - int B^2 - N_0", A2 - B2 - N0); put(f"a={a}: int B^2 / int A^2", B2/A2)
# --- vacuum-point (t = 0) values
def L(a): return (diff(xi, half + a)/xi(half + a)).real
for a in [half, mpf(1), mpf(2)]:
    put(f"L_a = xi'/xi(1/2+a), a={a}", L(a)); put(f"W_a(0) = xi xi'(1/2+a), a={a}", (xi(half+a)*diff(xi, half+a)).real)
put("L_1/2 - (1 + gE/2 - (1/2)log 4pi)", L(half) - (1 + euler/2 - log(4*pi)/2))
put("K_1/2(0,0) = W/pi", (xi(1)*diff(xi, mpf(1))/pi).real)
put("lim L_a/a (a->0) = xi''/xi(1/2) = 2 Z(2)", (diff(xi, half, 2)/xi(half)).real)
# hurwitz vacuum energy of zeros at bridge thickness a:  sum_rho (1/2 + a - rho) = a^2/4 + 7a/4 - 1/48
for a in [0, half, 1, 2]:
    a = mpf(a); put(f"E_Hur(a)= a^2/4+7a/4-1/48, a={a}", a*a/4 + 7*a/4 - mpf(1)/48)
# dL/da = prime-ladder energy + archimedean + pole   (x = 1/2 + a)
for a in [mpf(1), mpf(2)]:
    x = half + a
    lhs = diff(lambda y: diff(xi, y)/xi(y), x).real
    prime = diff(lambda y: zeta(y, derivative=1)/zeta(y), x)       # = sum Lambda(n) log n n^-x
    arch = psi(1, x/2)/4; pole = -1/x**2 - 1/(x-1)**2
    put(f"a={a}: dL/da", lhs); put(f"a={a}: 2E_P = sum Lambda(n) log n n^-x", prime); put(f"a={a}: arch psi'(x/2)/4", arch); put(f"a={a}: pole", pole)
    put(f"a={a}: dL/da - (prime+arch+pole)", lhs - prime - arch - pole)
# --- owner's boundary energies at t = 0, a = 1/2
a = half
def P(u, v):
    if u == v:
        z = mpc(u, a); return -(diff(Xi, z)*Xi(z).conjugate()).imag/a
    return ((Xi(mpc(u, a))*Xi(mpc(v, -a)) - Xi(mpc(u, -a))*Xi(mpc(v, a)))/(2j*a*(v-u))).real
def Epm(t, h):
    om = lambda r: pi*r*sin(pi*h/a)*sinh(pi*r/a)/(a*h*(cosh(pi*r/a) + cos(pi*h/a))**2)
    def e(r, sg):
        return (P(t-r, t-r) + P(t+r, t+r) + sg*2*P(t-r, t+r))/4
    rp = [0, mpf(1)/4, half, 1, 2, 4, 8, 16]
    return quad(lambda r: om(r)*e(r, 1), rp), quad(lambda r: om(r)*e(r, -1), rp)
mp.dps = 30
for h in [mpf(1)/10, mpf(1)/4, mpf(2)/5]:
    Ep, Em = Epm(mpf(0), h)
    Wh = -(diff(Xi, mpc(0, h))*Xi(mpc(0, h)).conjugate()).imag
    put(f"E_+(0,h={h})", Ep); put(f"E_-(0,h={h})", Em); put(f"E_+ - E_- - W_h(0)/h (h={h})", Ep - Em - Wh/h); put(f"E_-/E_+ (h={h})", Em/Ep)
mp.dps = 40
# --- PSLQ
g1 = stieltjes(1)
basis = {"1": mpf(1), "log2": log(2), "logpi": log(pi), "gE": +euler, "logA": log(glaisher), "zeta3/pi^2": apery/pi**2,
         "pi": +pi, "pi^2": pi**2, "g1": g1}
def run(name, val, digits=32):
    old = mp.dps; mp.dps = digits
    rel = pslq([val] + list(basis.values()), maxcoeff=10**4, maxsteps=10**6); mp.dps = old
    if rel is None: s = "none (max coeff 1e4)"
    else: s = " ".join(f"{r:+d}*{k}" for r, k in zip(rel, ["X"]+list(basis)) if r) + f" | norm {nstr(sqrt(sum(r*r for r in rel)),6)}"
    R["pslq "+name] = s; print("PSLQ", name, ":", s)
run("N_0", N0); run("L_1/2", L(half)); run("W_1/2(0)", (xi(1)*diff(xi, mpf(1))).real); run("2Z(2)", (diff(xi, half, 2)/xi(half)).real)
json.dump(R, open(os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "s11_vacuum"), "vac_rails_pt2.json" if SKIP else "vac_rails.json"), "w"), indent=1)
