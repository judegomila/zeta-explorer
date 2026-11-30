"""Exact identities for E_a (general Hermite-Biehler facts), a = 1/2 and a = 2.  mpmath 60 digits (linear solve at 120)."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from vlib import *
from mpmath import matrix, lu_solve, quad, taylor, linspace, nstr, sqrt, cos, sin
mp.dps = 60
res = {}
def load(a, off): return [mpf(x) for x in json.load(open(_P('out/zeros_a%s_off%s.json' % (a, off))))]
for astr in sys.argv[1:]:
    a = mpf(astr); R = {}
    tA = load(astr, '0.5'); tB = load(astr, '0')
    # I1: K(t,t) = (B'A - A'B)/pi = |E|^2 phi'/pi ; limit of the two-point kernel
    r1 = []
    for t in [mpf('3.7'), mpf('14.134725'), mpf('101.25')]:
        E, Es, A, B = EAB(t, a); dE, dEs, dA, dB = dEAB(t, a)
        k1 = re(dB*A - dA*B)/pi; k2 = abs(E)**2*dphi(t, a)/pi
        k3 = re(Kker(t + mpf(10)**(-25)*1j, t + mpf(10)**(-25)*1j, a))   # off-axis by 1e-25: agrees to O(1e-25) relative
        r1.append((nstr(t, 10), nstr(k1, 30), nstr(abs(k1-k2)/abs(k1), 3), nstr(abs(k1-k3)/abs(k1), 3)))
    R['I1_kernel_diag'] = r1
    print('I1 done'); sys.stdout.flush()
    # I2: Foster split.  W_tot = (B'A - A'B)/4, W_m - W_e = AB/(4t); W_m, W_e >= 0; equal at zeros of A and of B
    r2 = []
    for t in [mpf('3.7'), mpf('14.134725'), mpf('20'), mpf('101.25'), tA[0], tB[0]]:
        E, Es, A, B = EAB(t, a); dE, dEs, dA, dB = dEAB(t, a)
        A, B, dA, dB = re(A), re(B), re(dA), re(dB)
        Wt = (dB*A - dA*B)/4; Wd = A*B/(4*t); Wm = (Wt + Wd)/2; We = (Wt - Wd)/2
        r2.append(dict(t=nstr(t, 12), W_m=nstr(Wm, 25), W_e=nstr(We, 25), ratio_Wm_over_We=nstr(Wm/We, 25), rel_diff=nstr((Wm-We)/Wt, 5)))
    R['I2_foster'] = r2
    # DC point: W_e(0) = 0, W_m(0) = W_tot(0) = (pi/4) K(0,0) = xi(h) xi'(h)/4
    h = mpf(1)/2 + a
    R['DC'] = dict(piK00=nstr(xi(h)*dxi(h), 30), L_a=nstr(lam(h), 30))
    # partial fractions: positivity scan of W_e, W_m on a grid
    mn_e = mpf('inf'); mn_m = mpf('inf')
    mp.dps = 20
    for i in range(1, 1201):
        t = mpf(i)/10
        E, Es, A, B = EAB(t, a); dE, dEs, dA, dB = dEAB(t, a)
        A, B, dA, dB = re(A), re(B), re(dA), re(dB); n2 = abs(E)**2
        Wt = (dB*A - dA*B)/4; Wd = A*B/(4*t)
        mn_m = min(mn_m, (Wt+Wd)/2/n2); mn_e = min(mn_e, (Wt-Wd)/2/n2)
    mp.dps = 60
    print('scan done'); sys.stdout.flush()
    R['min_Wm_over_absE2_grid_0.1..120'] = nstr(mn_m, 8); R['min_We_over_absE2'] = nstr(mn_e, 8)
    # I3: sum rules sum_{t_n>0} w_n t_n^(-2k) = (1/2) [z^(2k-1)] m_a(z), from the Taylor series of xi at h
    N = 27
    mp.dps = 90
    NN = 256; rho = mpf(2); hh = mpf(1)/2 + mpf(astr)
    from mpmath import expjpi
    fv = [xi(hh + rho*expjpi(mpf(2*k)/NN)) for k in range(NN)]      # Cauchy integral on |s - h| = 2, trapezoid rule (aliasing < 1e-300)
    c = [re(sum(fv[k]*expjpi(-mpf(2*k*j)/NN) for k in range(NN))/NN/rho**j) for j in range(N+1)]
    mp.dps = 60
    print('taylor done'); sys.stdout.flush()
    Ac = [mpf(0)]*(N+1); Bc = [mpf(0)]*(N+1)
    for j in range(N+1):
        if j % 2 == 0: Ac[j] = c[j]*(-1)**(j//2)
        else: Bc[j] = c[j]*(-1)**((j-1)//2)
    mc = [mpf(0)]*(N+1)
    for j in range(N+1):
        mc[j] = (Bc[j] - sum(mc[i]*Ac[j-i] for i in range(j)))/Ac[0]
    wA = [1/dphi(t, a) for t in tA]
    r3 = []
    for k in [1, 2, 6, 10, 12, 13]:
        sm = sum(w*t**(-2*k) for w, t in zip(wA, tA)); ex = mc[2*k-1]/2
        r3.append(dict(k=k, taylor=nstr(ex, 32), zero_sum_T700=nstr(sm, 32), rel=nstr(abs(sm-ex)/ex, 3)))
    R['I3_sum_rules'] = r3
    R['L_a_vs_mprime0'] = nstr(abs(mc[1] - lam(h))/mc[1], 3)
    # I4: Parseval on the zeros of A, on the zeros of B, and by quadrature.  F = sum_j c_j K(w_j, .), decay |F/E| ~ t^(-k0-1)
    k0 = 10; npts = 2*k0 + 1
    ws = [mpc(mpf(-3) + mpf(6)*j/(npts-1) + mpf(1)/7*((j*j) % 5), mpf('0.4') + mpf('0.13')*((3*j) % 7)) for j in range(npts)]
    mp.dps = 150
    EW = [EAB(w, a)[:2] for w in ws]
    M = matrix(2*k0, 2*k0); rhs = matrix(2*k0, 1)
    for k in range(k0):
        for j in range(npts):
            v1 = conj(EW[j][0])*conj(ws[j])**k; v2 = conj(EW[j][1])*conj(ws[j])**k
            if j < npts-1: M[k, j] = v1; M[k0+k, j] = v2
            else: rhs[k] = -v1; rhs[k0+k] = -v2
    sol = lu_solve(M, rhs); cs = [sol[j] for j in range(npts-1)] + [mpc(1)]
    def F_over_E(t):
        """F(t)/E(t) for real t"""
        E = Xi(t + 1j*a); Es = conj(E)
        return sum(cj*(conj(e[0])*E - conj(e[1])*Es)/(2j*pi*(conj(w) - t)) for cj, e, w in zip(cs, EW, ws))/E
    gram = sum(cs[i]*conj(cs[j])*Kker(ws[i], ws[j], a) for i in range(npts) for j in range(npts))
    gram = re(gram)
    mp.dps = 60
    def samp(zs, incl0=False):
        tot = mpf(0)
        pts = [s*t for t in zs for s in (1, -1)] + ([mpf(0)] if incl0 else [])
        for t in pts:
            tot += pi*abs(F_over_E(t))**2/dphi(t, a)      # |F(t)|^2 / K(t,t), K(t,t) = |E|^2 phi'/pi
        return tot
    print('gram done'); sys.stdout.flush()
    sA = samp(tA); sB = samp(tB, True)
    print('samples done', nstr(gram, 30), nstr(sA, 30), nstr(sB, 30)); sys.stdout.flush()
    qd = quad(lambda t: abs(F_over_E(t))**2, linspace(-60, 60, 121), method='gauss-legendre') \
       + quad(lambda t: abs(F_over_E(t))**2 + abs(F_over_E(-t))**2, [60, 80, 120, 200, 300], method='gauss-legendre')   # |t|>300: < 1e-27 relative
    R['I4_parseval'] = dict(gram_norm2=nstr(gram, 32), sum_on_A_zeros=nstr(sA, 32), sum_on_B_zeros=nstr(sB, 32), quadrature=nstr(qd, 32),
        rel_A=nstr(abs(sA-gram)/gram, 3), rel_B=nstr(abs(sB-gram)/gram, 3), rel_quad=nstr(abs(qd-gram)/gram, 3),
        decay_check=nstr(abs(F_over_E(mpf(700)))**2/abs(F_over_E(mpf(14)))**2, 3))
    res['a=' + astr] = R
    print(json.dumps(R, indent=1)); sys.stdout.flush()
json.dump(res, open(_P('out/identities_a%s.json' % sys.argv[1]), 'w'), indent=1)
