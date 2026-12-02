"""Numerical checks for 'The twin ladder as a spinor pair with intertwiner'.
Python + mpmath.  d = 7 (class number 1) and d = 23 (class number 3); K = Q(sqrt(-d)).
Each check prints a label, a description and the relative (or absolute) difference.
A check PASSES if the difference is below the tolerance stated on its line."""
from mpmath import (mp, mpf, mpc, zeta, dirichlet, gamma, loggamma, pi, sqrt, exp, log, besselk, quad, diff,
                    cos, sin, fabs, re, im, arg, digamma, euler, nstr, inf, findroot, zetazero, floor, stieltjes)
import sys, itertools
mp.dps = 40
RES = []
def report(label, desc, d, tol):
    d = fabs(d); ok = d < tol
    RES.append(ok)
    print(f"[{label}] {'PASS' if ok else 'FAIL'}  diff={nstr(d,3)}  (tol {nstr(mpf(tol),1)})  {desc}"); sys.stdout.flush()
def rel(a, b): return fabs(a - b) / max(fabs(a), fabs(b))

def legendre(n, d):
    n %= d
    if n == 0: return 0
    return 1 if pow(n, (d - 1) // 2, d) == 1 else -1
def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N + 1) if s[i]]
PR = primes_upto(6000)

def LamQ(w): return pi ** (-w / 2) * gamma(w / 2) * zeta(w)
def GR(w): return pi ** (-w / 2) * gamma(w / 2)
def GC(w): return 2 * (2 * pi) ** (-w) * gamma(w)
def sigma(n, z):
    return sum(mpf(k) ** z for k in range(1, n + 1) if n % k == 0)
def Estar(z, s, nmax=40):
    """completed Eisenstein series Lambda(2s) E(z,s) of PSL(2,Z), Fourier expansion."""
    x, y = re(z), im(z)
    tot = LamQ(2 * s) * y ** s + LamQ(2 * s - 1) * y ** (1 - s)
    for n in range(1, nmax + 1):
        mag = 4 * sqrt(y) * mpf(n) ** (s - mpf(1) / 2) * sigma(n, 1 - 2 * s) * besselk(s - mpf(1) / 2, 2 * pi * n * y)
        tot += mag * cos(2 * pi * n * x)
        if fabs(mag) < mpf(10) ** (-mp.dps - 8) * fabs(tot) and n > 3: break   # test on the size without the cosine
    return tot

FORMS = {7: [(1, 1, 2)], 23: [(1, 1, 6), (2, 1, 3), (2, -1, 3)]}
PMAX = {7: 2, 23: 3}     # max |partial sum| of chi_d, recomputed below

for d in (7, 23):
    print(f"\n===== d = {d}, K = Q(sqrt(-{d})), class number {len(FORMS[d])} ====="); sys.stdout.flush()
    chi = [legendre(n, d) for n in range(d)]
    X = lambda n: chi[n % d]
    sd = sqrt(mpf(d)); wK = 2
    def L(w): return dirichlet(w, chi)
    def Lp(w): return dirichlet(w, chi, 1)
    def Lamchi(w): return (mpf(d) / pi) ** ((w + 1) / 2) * gamma((w + 1) / 2) * L(w)
    def Q(w): return LamQ(w) / Lamchi(w)
    def zetaK_forms(w, form):
        a, b, c = form
        z = mpc(-b, sd) / (2 * a)
        return z
    def PCM(s): return sum(Estar(mpc(-b, sd) / (2 * a), s) for (a, b, c) in FORMS[d])
    def LamK(w): return (2 / mpf(wK)) * PCM(w)          # independent of zeta, L: from the Epstein/Bessel side
    def LamK2(w): return LamQ(w) * Lamchi(w) / (2 * sd)

    # --- A. completed functions
    w0 = mpc("0.3", "4.7")
    report("A1", "Lambda(w)=Lambda(1-w), w=0.3+4.7i", rel(LamQ(w0), LamQ(1 - w0)), 1e-30)
    report("A2", "Lambda(w,chi)=Lambda(1-w,chi)", rel(Lamchi(w0), Lamchi(1 - w0)), 1e-30)
    report("A3", "Q(w)=Q(1-w), Q=Lambda/Lambda(chi)", rel(Q(w0), Q(1 - w0)), 1e-30)
    # lattice sum at w=12 against zeta*L
    Rr = 70; tot = mpf(0)
    for (a, b, c) in FORMS[d]:
        for m in range(-Rr, Rr + 1):
            for n in range(-Rr, Rr + 1):
                if m or n: tot += mpf(a * m * m + b * m * n + c * n * n) ** (-12)
    report("A4", "(1/w_K) sum over forms of the lattice sums = zeta(12) L(12,chi)", rel(tot / wK, zeta(12) * L(12)), 1e-25)

    # --- C. candidate (c): periods
    for s in (mpc("0.3", "7.0"), mpc("0.75", "3.1")):
        report("C1", f"CM period: sum_forms E*(z_Q,s) = (w_K/2) Lambda_K(s) = Lambda Lambda_chi /(2 sqrt d) * (w_K/2), s={nstr(s,4)}",
               rel(PCM(s), mpf(wK) / 2 * LamK2(s)), 1e-25)
        nu = s - mpf(1) / 2
        I = mpf(0)
        for n in range(1, 30):
            f = lambda y: besselk(nu, 2 * pi * n * y) / sqrt(y)
            t = 4 * mpf(n) ** nu * sigma(n, 1 - 2 * s) * quad(f, [1, 2, 4, 8, inf])
            I += t
            if fabs(t) < mpf(10) ** (-45): break
        Psplit = 2 * I - 2 * LamQ(2 * s) / s - 2 * LamQ(2 * s - 1) / (1 - s)
        report("C2", "split period: 2 int_1^oo NC(y) dy/y - 2 Lambda(2s)/s - 2 Lambda(2s-1)/(1-s) = Lambda(s)^2",
               rel(Psplit, LamQ(s) ** 2), 1e-25)
        report("C3", "Q(s) = (w_K/(4 sqrt d)) P_split(s)/P_CM(s)", rel(Q(s), mpf(wK) / (4 * sd) * Psplit / PCM(s)), 1e-25)
    if len(FORMS[d]) > 1:
        # class number > 1: one Heegner value has zeros off the line; the sum over the class group does not vanish there
        z1 = mpc(-1, sd) / 2
        fz = lambda u: Estar(z1, u) / (pi ** (-u) * gamma(u))
        r0 = findroot(fz, mpc("0.953260474794660686250509", "16.29021572039039079296317"), tol=mpf(10) ** (-36))
        print("      zero of s -> E*(z_1,s), z_1=(-1+i sqrt 23)/2:", nstr(r0, 30))
        report("H1", "E*(z_1, s0) = 0 at s0 = 0.95326047479466068625... + 16.29021572039039079296... i (residual of E*/(pi^-s Gamma(s)))", fabs(fz(r0)), 1e-33)
        report("H2", "s0 agrees with the value found by the search script epstein_d23.py to 24 digits", fabs(r0 - mpc("0.953260474794660686250509", "16.29021572039039079296317")), 1e-23)
        print("      at s0: |sum over the 3 Heegner points| / |pi^-s Gamma(s)| =", nstr(fabs(PCM(r0) / (pi ** (-r0) * gamma(r0))), 10), "(not zero: Lambda_K(s0) != 0)")
        s = mpc("0.3", "7.0")
        vals = [Estar(mpc(-b, sd) / (2 * a), s) for (a, b, c) in FORMS[d]]
        print("      single CM values / Lambda_K(s) at s=0.3+7i:", [nstr(v / LamK2(s), 8) for v in vals], "(not constant multiples of Lambda_K; only the sum is)")

    # --- L. local factors
    s = mpc("1.3", "0.7")
    for p in [q for q in (2, 3, 5, 7, 11, 13, 23, 29) ]:
        e = X(p)
        z1 = mpf(p) ** (1 - 2 * s)
        shell1 = 1 + (1 - mpf(1) / p) * sum(z1 ** m for m in range(1, 400))
        shellx = 1 + (1 - mpf(1) / p) * sum((e * z1) ** m for m in range(1, 400))
        c1 = (1 - mpf(p) ** (-2 * s)) / (1 - z1)
        cx = (1 - e * mpf(p) ** (-2 * s)) / (1 - e * z1)
        dd = max(rel(shell1, c1), rel(shellx, cx))
        # places of K over p
        if e == 1: cK = c1 ** 2
        elif e == -1: cK = (1 - mpf(p) ** (-4 * s)) / (1 - mpf(p) ** (2 - 4 * s))
        else: cK = c1
        dd = max(dd, rel(cK, c1 * cx))
        kind = {1: "split", -1: "inert", 0: "ramified"}[e]
        report("L1", f"p={p} ({kind}): shell sums = local coefficients; c_K,p = c_p * c_p(chi)", dd, 1e-30)
    s = mpc("1.3", "0.7")
    i0 = quad(lambda th: cos(th) ** (2 * s - 2), [-pi / 2, 0, pi / 2])
    i1 = quad(lambda th: cos(th) ** (2 * s - 1), [-pi / 2, 0, pi / 2])
    report("L2", "real place, weight 0: int cos^(2s-2) = Gamma_R(2s-1)/Gamma_R(2s)", rel(i0, GR(2 * s - 1) / GR(2 * s)), 1e-25)
    report("L3", "real place, weight 1 (sign character): int cos^(2s-1) = Gamma_R(2s)/Gamma_R(2s+1)", rel(i1, GR(2 * s) / GR(2 * s + 1)), 1e-25)
    ic = 2 * 2 * pi * quad(lambda r: r * (1 + r * r) ** (-2 * s), [0, 1, 10, inf])
    report("L4", "complex place: int_C (1+|x|^2)^(-2s) 2dA = Gamma_C(2s-1)/Gamma_C(2s) = 2pi/(2s-1)", max(rel(ic, GC(2 * s - 1) / GC(2 * s)), rel(ic, 2 * pi / (2 * s - 1))), 1e-25)
    report("L5", "Gamma_C(w) = Gamma_R(w) Gamma_R(w+1), w=2s", rel(GC(2 * s), GR(2 * s) * GR(2 * s + 1)), 1e-30)

    # --- G. global coefficients, candidates (a), (b)
    def cQ(s): return LamQ(2 * s - 1) / LamQ(2 * s)
    def cchi(s): return Lamchi(2 * s - 1) / Lamchi(2 * s)
    def cK_(s): return LamK(2 * s - 1) / LamK(2 * s)
    def rho(s): return Q(2 * s - 1) / Q(2 * s)
    report("G0", "Lambda_Q Lambda_chi = 2 sqrt(d) Lambda_K (Lambda_K from the CM/Bessel side), w=0.3+4.7i", rel(LamK(w0), LamK2(w0)), 1e-25)
    for s in (mpc("0.5", "2.5"), mpc("0.8", "6.2"), mpc("0.31", "10.1")):
        report("G1", f"(a) c_Q/c_chi = Q(2s-1)/Q(2s), s={nstr(s,4)}", rel(cQ(s) / cchi(s), rho(s)), 1e-30)
        report("G2", f"(b) c_K = c_Q c_chi and c_Q^2/c_K = Q(2s-1)/Q(2s) (c_K from the CM/Bessel side)",
               max(rel(cK_(s), cQ(s) * cchi(s)), rel(cQ(s) ** 2 / cK_(s), rho(s))), 1e-22)
        report("G3", "rho(s) rho(1-s) = 1", fabs(rho(s) * rho(1 - s) - 1), 1e-28)
    s = mpc("4.5", "3.5")
    prod = mpf(1)
    for p in PR:
        e = X(p); z1 = mpf(p) ** (1 - 2 * s); z0 = mpf(p) ** (-2 * s)
        prod *= ((1 - z0) / (1 - z1)) / ((1 - e * z0) / (1 - e * z1))
    fin = zeta(2 * s - 1) * L(2 * s) / (zeta(2 * s) * L(2 * s - 1))
    report("G4", "Euler product over p<=6000 of the local relative factors = finite part of rho, s=4.5+3.5i", rel(prod, fin), 1e-24)
    arch = (GR(2 * s - 1) / GR(2 * s)) / (GR(2 * s) / GR(2 * s + 1)) / sqrt(mpf(d)) ** (-1)
    report("G5", "rho = [Gamma_R(2s-1)Gamma_R(2s+1)/Gamma_R(2s)^2] * sqrt(d) * finite part", rel(rho(s), arch * fin), 1e-30)

    # --- T. two ladders and the time delay
    def lam(n, pk):   # pk = (p, k) if n = p^k
        p, k = pk
        return log(mpf(p)) * (1 - X(n))
    PP = []
    for p in PR:
        n = p; k = 1
        while n <= 6000:
            PP.append((n, (p, k))); n *= p; k += 1
    def A(w): return log(mpf(d)) / 2 + (digamma((w + 1) / 2) - digamma(w / 2)) / 2
    def Dser(w): return sum(lam(n, pk) * mpf(n) ** (-w) for n, pk in PP)
    def DL(w): return -zeta(w, derivative=1) / zeta(w) + Lp(w) / L(w)
    wbig = mpc(8, 3)
    report("T1", "sum_{n<=6000} Lambda(n)(1-chi(n)) n^-w = -zeta'/zeta(w) + L'/L(w,chi), w=8+3i", fabs(Dser(wbig) - DL(wbig)), 1e-24)
    report("T2", "-Q'/Q(w) = D(w) + A(w), A = (1/2)log d + (1/2)[psi((w+1)/2)-psi(w/2)]", fabs(-diff(lambda u: log(Q(u)), wbig) - DL(wbig) - A(wbig)), 1e-25)
    s = mpc("4.5", "3.5")
    lhs = diff(lambda u: log(rho(u)), s) / 2
    rhs = -(Dser(2 * s - 1) - Dser(2 * s)) - (A(2 * s - 1) - A(2 * s))
    report("T3", "(1/2) rho'/rho(s) = -sum lam(n)(n^-(2s-1) - n^-2s) - [A(2s-1)-A(2s)], s=4.5+3.5i", fabs(lhs - rhs), 1e-23)
    for t in (mpf(5), mpf("14.134725141734693790457251983562"), mpf(40)):
        s = mpc("0.5", t / 2)
        report("T4", f"unitary axis: |rho(1/2+it/2)| = 1, t={nstr(t,8)}", fabs(fabs(rho(s)) - 1), 1e-30)
        tau = -diff(lambda u: im(log(rho(mpc("0.5", u / 2)))), t)
        w = mpc(1, t)
        rhs = -2 * re(DL(w)) - 2 * re(A(w))
        report("T5", "time delay: -d/dt arg rho(1/2+it/2) = -2 Re D(1+it) - 2 Re A(1+it)", fabs(tau - rhs), 1e-25)
        rhs2 = 2 * re(diff(lambda u: log(Q(u)), w))
        report("T6", "          = 2 Re Q'/Q(1+it)", fabs(tau - rhs2), 1e-25)

    # --- R. the remainder of the reduction, q = 1
    # L(1,chi), L'(1,chi) from the Laurent expansion of the Hurwitz zeta function at 1 (digamma, Stieltjes gamma_1)
    L1 = -sum(chi[a] * digamma(mpf(a) / d) for a in range(1, d)) / d
    Lp1 = -log(mpf(d)) * L1 - sum(chi[a] * stieltjes(1, mpf(a) / d) for a in range(1, d)) / d
    report("R00", "L(1,chi_d) from digamma values = pi h/sqrt(d) (class number formula, w_K = 2)", fabs(L1 - pi * len(FORMS[d]) / sd) / L1, 1e-35)
    report("R01", "L'(1,chi_d) from Stieltjes constants against mpmath's derivative at 1+1e-15 (expected agreement ~1e-14)", fabs(Lp1 - Lp(1 + mpf(10) ** (-15))), 1e-12)
    c1 = Lp1 / L1 - euler - 1
    # tau_rel(0) by Richardson extrapolation in t^2 of tau_rel(t) = -d/dt arg rho(1/2+it/2) (even in t), t = h 2^k
    hh = [mpf(1) / 2048 * 2 ** k for k in range(8)]
    tv = [-diff(lambda u: im(log(rho(mpc("0.5", u / 2)))), t_) for t_ in hh]
    xs = [t_ ** 2 for t_ in hh]
    # Neville's algorithm at 0
    Pn = tv[:]
    for m_ in range(1, len(xs)):
        for i_ in range(len(xs) - m_):
            Pn[i_] = ((0 - xs[i_ + m_]) * Pn[i_] + (xs[i_] - 0) * Pn[i_ + 1]) / (xs[i_] - xs[i_ + m_])
    tau0 = Pn[0]
    print("      relative time delay at t=0: tau_rel(0) =", nstr(tau0, 25))
    report("T7", "c_{d,1} = -1 - (1/2) log(4d) - tau_rel(0)/2  (constant of the reduction from the time delay at zero energy)",
           fabs(c1 - (-1 - log(mpf(4 * d)) / 2 - tau0 / 2)), 1e-20)
    print("      c_{d,1} = L'/L(1,chi_d) - gamma - 1 =", nstr(c1, 15))
    if d == 7: report("R0", "c_{7,1} against the value -1.56157997491 printed in the reduction paper", fabs(c1 - mpf("-1.56157997491")), 1e-11)
    def G(w): return Lp(w) / L(w) - (1 / (w - 1) + zeta(w, derivative=1) / zeta(w)) - 1
    report("R1", "D(w) = G(w) + w/(w-1) (q=1), w=8+3i", fabs(DL(wbig) - G(wbig) - wbig / (wbig - 1)), 1e-30)
    report("R2", "G(1+h) -> c, h=1e-12 (holomorphic at 1)", fabs(G(1 + mpf(10) ** (-12)) - c1), 1e-10)
    # sign condition (S): L(x,chi)>0 on [1/2,1], rigorous up to rounding via |L'| <= 4P/e
    P = max(abs(sum(chi[1:k + 1])) for k in range(d))
    h = mpf(1) / 400
    mp.dps = 20
    mn = min([L(mpf(1) / 2 + k * h) for k in range(0, 200)] + [L1])     # the last grid point x = 1 from the closed form
    mp.dps = 40
    margin = mn - (h / 2) * 4 * P / exp(1)
    print(f"      (S): min of L(x,chi) on the grid = {nstr(mn,8)}, max partial sum P = {P}, margin = {nstr(margin,6)}")
    report("S1", "L(x,chi_d) > 0 for 1/2<=x<=1: grid minimum minus (h/2)(4P/e) > 0  [diff printed = 1/margin]", 1 / margin if margin > 0 else mpf(10) ** 9, 10)

    # --- E. explicit formula: R(y) as a sum over the divisor of Q  (sanity, few digits)
    mp.dps = 20
    T = 120
    def theta(t): return im(loggamma((mpc("1.5", t)) / 2)) + (t / 2) * log(mpf(d) / pi)
    def Zf(t): return re(exp(1j * theta(t)) * L(mpc("0.5", t)))
    zerosL = []; t = mpf("0.05"); step = mpf("0.1"); prev = Zf(t)
    while t < T:
        t2 = t + step; cur = Zf(t2)
        if prev * cur < 0:
            zerosL.append(findroot(Zf, (t, t2), solver="illinois", tol=mpf(10) ** (-15)))
        t, prev = t2, cur
    zerosZ = []; k = 1
    while True:
        g = im(zetazero(k))
        if g > T: break
        zerosZ.append(g); k += 1
    NL, NZ = 2 * len(zerosL), 2 * len(zerosZ)
    print(f"      zeros with |Im|<= {T}: zeta {NZ}, L(chi_{d}) {NL} (found by sign changes on the line); difference {NL-NZ}; (T/pi) log d = {nstr(T/pi*log(mpf(d)),6)}")
    report("E0", f"signed count: N_L(T) - N_zeta(T) = {NL-NZ} against (T/pi) log d = {nstr(T/pi*log(mpf(d)),6)}, T={T} (difference allowed: O(log T), tol 5)", (NL - NZ) - T / pi * log(mpf(d)), 5)
    for y in (mpf(10) ** 4,):
        N = int(y)
        S = sum(lam(n, pk) * (mpf(1) / n - 1 / y) for n, pk in PP if n <= N) if N <= 6000 else None
        if S is None:
            S = mpf(0)
            for p in primes_upto(N):
                n = p
                while n <= N:
                    S += log(mpf(p)) * (1 - X(n)) * (mpf(1) / n - 1 / y); n *= p
        Rdir = S - log(y) - c1
        ex = mpf(0)
        for g in zerosZ:
            r0 = mpc("0.5", g); ex += 2 * re(y ** (r0 - 1) / (r0 * (1 - r0)))
        for g in zerosL:
            r0 = mpc("0.5", g); ex -= 2 * re(y ** (r0 - 1) / (r0 * (1 - r0)))
        D0 = -zeta(0, derivative=1) / zeta(0) + Lp(0) / L(0)
        ex += -D0 / y
        for k in range(1, 6):
            ex += -(y ** (-2 * k - 1)) / ((-2 * k) * (-2 * k - 1))       # trivial zeros of zeta: residue of D is -1
            ex += (y ** (-2 * k)) / ((-2 * k + 1) * (-2 * k))            # trivial zeros of L(chi), chi odd: w=-1,-3,..
        print(f"      R_(d,1)({nstr(y,3)}) direct = {nstr(Rdir,10)},  sum over divisor of Q (|Im|<= {T}) = {nstr(ex,10)}")
        report("E1", f"explicit formula for R(y), y=1e4, zeros to height {T} (truncation ~ y^(-1/2) * 2 log T/(pi T) scale)", fabs(Rdir - ex), 4e-4)
    mp.dps = 40

# --- q-version of the Dirichlet series (the reduction has q = q0)
print("\n===== residue classes: sum over n = 1 mod q ====="); sys.stdout.flush()
def chars_mod(q):
    """all Dirichlet characters mod q (q prime or 4), as lists of length q."""
    if q == 4: return [[0, 1, 0, 1], [0, 1, 0, -1]]
    g = next(g for g in range(2, q) if len({pow(g, k, q) for k in range(q - 1)}) == q - 1)
    out = []
    for j in range(q - 1):
        ch = [mpc(0)] * q
        for k in range(q - 1):
            ch[pow(g, k, q)] = exp(2j * pi * j * k / (q - 1))
        out.append(ch)
    return out
PRs = primes_upto(4000)
for d in (7, 23):
    chi = [legendre(n, d) for n in range(d)]
    for q in (3, 4, 5):
        w = mpc(8, 3)
        ser = mpf(0)
        for p in PRs:
            n = p
            while n <= 4000:
                if n % q == 1: ser += log(mpf(p)) * (1 - chi[n % d]) * mpf(n) ** (-w)
                n *= p
        tot = mpc(0); phi = 0
        for ch in chars_mod(q):
            phi += 1
            tw = [ch[n % q] * chi[n % d] for n in range(q * d)]
            tot += dirichlet(w, tw, 1) / dirichlet(w, tw) - dirichlet(w, ch, 1) / dirichlet(w, ch)
        report("Q1", f"d={d}, q={q}: sum_(n=1 mod q, n<=4000) lam(n) n^-w = (1/phi(q)) sum_psi [L'/L(w,psi chi_d) - L'/L(w,psi)], w=8+3i",
               fabs(ser - tot / phi), 1e-22)

# --- parameters of the reduction
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))
print("\n      smallest primes d = 9239 mod 18480:", [n for n in range(9239, 9239 + 18480 * 12, 18480) if isprime(n)][:4], "; 7 mod 18480 =", 7 % 18480, ", 23 mod 18480 =", 23 % 18480)
print(f"\nTOTAL: {sum(RES)} passed, {len(RES)-sum(RES)} failed, of {len(RES)}")
