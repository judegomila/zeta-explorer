# Regularised vacuum energies: closed forms and direct cross-check from zeros (40+ digits)
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, sys
from mpmath import (mp, mpf, mpc, zeta, log, pi, euler, glaisher, catalan, stieltjes, gamma, psi, erfc,
                    quad, sin, cos, bernoulli, diff, exp, sqrt, pslq, nstr, linspace, apery, loggamma, factorial)
mp.dps = 45
R = {}
def put(k, v, note=""):
    R[k] = nstr(v, 38); print(f"{k:44s} {nstr(v, 38)}  {note}")

# ---------- (1) integer ladder
put("zeta(-1)", zeta(-1)); put("half zeta(-1)", zeta(-1)/2)
zp1 = zeta(-1, derivative=1)
put("zeta'(-1)", zp1); put("zeta'(-1) - (1/12 - log A)", zp1 - (mpf(1)/12 - log(glaisher)))
put("zeta'(0) + (1/2)log 2pi", zeta(0, derivative=1) + log(2*pi)/2)

# ---------- (2) prime-power ladder  -zeta'/zeta continued
def LD(s):  # zeta'/zeta
    return zeta(s, derivative=1)/zeta(s)
put("-zeta'/zeta(0)", -LD(0)); put("-zeta'/zeta(0) + log 2pi", -LD(0) + log(2*pi))
put("-zeta'/zeta(-1)", -LD(-1)); put("-zeta'/zeta(-1) - (1 - 12 log A)", -LD(-1) - (1 - 12*log(glaisher)))
d0 = diff(LD, 0)   # (zeta'/zeta)'(0) = "sum Lambda(n) log n" continued
g1 = stieltjes(1)
put("(zeta'/zeta)'(0)", d0); put("(zeta'/zeta)'(0) - (pi^2/12 - gE^2 - 2 g1)", d0 - (pi**2/12 - euler**2 - 2*g1))
dm1 = diff(LD, -1); put("(zeta'/zeta)'(-1)", dm1)
put("-zeta'/zeta(1/2)", -LD(mpf(1)/2)); dh = diff(LD, mpf(1)/2); put("(zeta'/zeta)'(1/2)", dh)
put("log 4pi^2 (sum log p, MG-PM)", log(4*pi**2))

# ---------- (4) archimedean ladders (Hurwitz)
def B2(x): return x*x - x + mpf(1)/6
put("sum_{k>=1} 2k = 2 zeta(-1)", 2*zeta(-1))
put("sum_{k>=1}(1/2+2k) = -B2(5/4)", -B2(mpf(5)/4))
put("sum_{k>=0}(1/2+2k) = -B2(1/4)", -B2(mpf(1)/4))
put("sum_{k>=0}(3/2+2k) = -B2(3/4)", -B2(mpf(3)/4))
put("sum_{n>=0}(n+1/2) = zeta_H(-1,1/2)", zeta(-1, mpf(1)/2))
# regularised products
put("log prod_{k>=1} 2k = -d/ds 2^-s zeta(s) at 0", log(2)*zeta(0) - zeta(0, derivative=1))

# ---------- (3) zeros: closed forms
x = mpf(1)/2; a = x/2 + 1
Z0 = mpf(7)/8
Zp0 = log(2**(mpf(11)/4)*sqrt(pi)/(gamma(mpf(1)/4)*abs(zeta(mpf(1)/2))))/2
resm1 = -1/(48*pi)
I1 = quad(lambda y: log(abs(zeta(y))), [mpf(1)/2, mpf(3)/4, 1]); I2 = quad(lambda y: log(zeta(y)), [1, mpf(5)/4, 2, 4, 8, 16, 32, 64, 128, 200])
I = I1 + I2
zH = zeta(-1, a); zHp = zeta(-1, a, derivative=1)
Cp = -(x-1)*log(abs(x-1)) + I + 2*log(2)*zH - 2*zHp
FP = Cp/pi
put("Z(0) closed", Z0); put("Z'(0) closed", Zp0); put("exp(-Z'(0)) = reg prod gamma_n", exp(-Zp0))
put("Res Z at -1", resm1); put("I = int_{1/2}^inf log|zeta|", I); put("I part [1/2,1]", I1); put("I part [1,inf)", I2)
put("zeta_H'(-1,5/4)", zHp)
put("zeta_H'(-1,5/4) - [G/(4pi) - zeta'(-1)/8 + (1/4)log(1/4)]", zHp - (catalan/(4*pi) - zp1/8 + log(mpf(1)/4)/4))
put("C'(-1) = pi FP Z(-1)", Cp); put("FP Z(-1) closed", FP); put("half FP Z(-1)", FP/2)
put("C(-1) = sum_rho (1/2-rho) = -1/48", pi*resm1)
# pieces of FP: pole, arch, prime
put("FP piece pole  -(x-1)log|x-1|/pi", -(x-1)*log(abs(x-1))/pi)
put("FP piece arch  (2log2 zH - 2zH')/pi", (2*log(2)*zH - 2*zHp)/pi)
put("FP piece prime I/pi", I/pi)

# ---------- direct cross-check from zeros with smooth cutoff
gam = []
for k in range(4):
    for line in open(_P(f"zeros_hp_{k}.txt")):
        n, g = line.split(); gam.append((int(n), mpf(g)))
gam.sort(); gam = [g for _, g in gam]
def thp(t):  # theta'(t)
    return psi(0, mpc(0.25, t/2)).real/2 - log(pi)/2
def ck(k): return (2**(2*k-1) - 1)*abs(bernoulli(2*k))/(2**(2*k+1)*k*(2*k-1))
def Zbar(s, dlog=0):
    # continuation of int_0^inf t^-s theta'(t)/pi dt ; dlog=1 gives d/ds
    wgt = (lambda t: 1) if dlog == 0 else (lambda t: -log(t))
    T1 = mpf(100)
    p1 = quad(lambda t: t**(-s)*wgt(t)*thp(t)/pi, [0, mpf(1)/4, mpf(1)/2, 1])
    p2 = quad(lambda t: t**(-s)*wgt(t)*(thp(t)/pi - log(t/(2*pi))/(2*pi) + 1/(48*pi*t*t)),
              [1, 2, 4, 8, 16, 32, 64, T1])
    def tail(ss): return sum((1-2*k)*ck(k)*T1**(1-ss-2*k)/((ss+2*k-1)*pi) for k in range(2, 40))
    def cl(ss): return (1/(ss-1)**2 - log(2*pi)/(ss-1))/(2*pi)     # pole term at -1 dropped (finite part)
    if dlog == 0: return p1 + p2 + tail(s) + cl(s)
    return p1 + p2 + diff(tail, s) + diff(cl, s)
def ZS(s, T0, D, dlog=0):
    w = lambda t: erfc((t - T0)/D)/2
    wgt = (lambda t: 1) if dlog == 0 else (lambda t: -log(t))
    S = sum(g**(-s)*wgt(g)*w(g) for g in gam)
    Tm = T0 + 9.5*D
    assert Tm < gam[-1] + 1, (Tm, gam[-1])
    pts = [0, mpf(1)/4, 1] + [mpf(v) for v in range(5, int(Tm)+6, 5)]
    Iw = quad(lambda t: t**(-s)*wgt(t)*w(t)*thp(t)/pi, pts)
    return S - Iw
out = {}
for (T0, D) in [(360, 38), (300, 30), (420, 30)]:
    zs0 = ZS(0, T0, D); zsm1 = ZS(-1, T0, D); zsd = ZS(0, T0, D, dlog=1)
    out[(T0, D)] = (zs0, zsm1, zsd)
    print("cutoff", T0, D, nstr(zs0, 36), nstr(zsm1, 36), nstr(zsd, 36))
zb0 = Zbar(mpf(0)); zbm1 = Zbar(mpf(-1)); zbd = Zbar(mpf(0), dlog=1)
put("Zbar(0)   (smooth/archimedean part)", zb0); put("FP Zbar(-1)", zbm1); put("Zbar'(0)", zbd)
zs0, zsm1, zsd = out[(360, 38)]
put("Z_S(0)  (fluctuation part)", zs0); put("Z_S(-1)", zsm1); put("Z_S'(0)", zsd)
put("direct Z(0)", zs0 + zb0); put("direct Z(0) - 7/8", zs0 + zb0 - Z0)
put("direct Z'(0)", zsd + zbd); put("direct Z'(0) - closed", zsd + zbd - Zp0)
put("direct FP Z(-1)", zsm1 + zbm1); put("direct FP Z(-1) - closed", zsm1 + zbm1 - FP)
for key in [(300, 30), (420, 30)]:
    b = out[key]
    put(f"cutoff {key} vs (360,38): dZ_S(0)", b[0]-zs0); put(f"cutoff {key} vs (360,38): dZ_S(-1)", b[1]-zsm1); put(f"cutoff {key} vs (360,38): dZ_S'(0)", b[2]-zsd)

# ---------- PSLQ
G = catalan
basis = {"1": mpf(1), "log2": log(2), "logpi": log(pi), "gE": +euler, "logA": log(glaisher), "zeta3/pi^2": apery/pi**2,
         "pi": +pi, "pi^2": pi**2, "g1": g1}
def run_pslq(name, val, extra=None, digits=38):
    b = dict(basis);
    if extra: b.update(extra)
    old = mp.dps; mp.dps = digits
    rel = pslq([val] + [b[k] for k in b], maxcoeff=10**4, maxsteps=10**6)
    mp.dps = old
    if rel is None: s = "none (max coeff 1e4)"
    else:
        nrm = sqrt(sum(r*r for r in rel)); s = " ".join(f"{r:+d}*{k}" for r, k in zip(rel, ["X"]+list(b)) if r) + f"  | norm {nstr(nrm,6)}"
    R["pslq "+name] = s; print("PSLQ", name, ":", s)
run_pslq("FP Z(-1)", FP); run_pslq("pi*FP Z(-1)", Cp, {"G/pi": G/pi})
run_pslq("pi*FP Z(-1) - I", Cp - I, {"G/pi": G/pi})
run_pslq("I", I); run_pslq("Z'(0)", Zp0); run_pslq("Z'(0) with logGamma(1/4), log|zeta(1/2)|", Zp0, {"logGamma(1/4)": loggamma(mpf(1)/4), "log|zeta(1/2)|": log(abs(zeta(mpf(1)/2)))})
run_pslq("(zeta'/zeta)'(0)", d0, {"gE^2": euler**2}); run_pslq("(zeta'/zeta)'(0) no gE^2", d0)
run_pslq("-zeta'/zeta(-1)", -LD(-1)); run_pslq("(zeta'/zeta)'(-1)", dm1, {"gE^2": euler**2})
run_pslq("Z_S(-1)", zsm1, None, 30); run_pslq("FP Zbar(-1)", zbm1, {"G/pi": G/pi, "1/pi": 1/pi, "log2/pi":log(2)/pi,"logA/pi":log(glaisher)/pi}, 34)
run_pslq("Z_S(0)", zs0, None, 30); run_pslq("Zbar(0)", zb0, None, 34)
json.dump(R, open(_P("vac_main.json"), "w"), indent=1)
