# Hagedorn point: hadron gas (Hagedorn spectrum, relativistic Boltzmann gas in 3 dimensions) against the primon gas.
from mpmath import mp, mpf, quad, besselk, exp, log, sqrt, pi, euler, inf, nstr, e1, zeta, diff
mp.dps = 30
hc = mpf('0.1973269804')            # GeV fm
print("== 1. Dimensionless ratios")
sig = mpf('0.18'); ap = 1/(2*pi*sig)
for d, lab in [(2, "Nambu-Goto, D=4 (d=2 transverse)"), (24, "bosonic string, D=26")]:
    TH = sqrt(3*sig/(pi*d))
    print("  %-34s T_H/sqrt(sigma)=%s  T_H sqrt(alpha')=%s  T_H(sigma=0.18 GeV^2)=%s MeV" %
          (lab, nstr(sqrt(mpf(3)/(pi*d)), 8), nstr(TH*sqrt(ap), 8), nstr(1e3*TH, 5)))
print("  log 2 = %s ; sqrt(3/(2 pi)) = %s ; relative difference %s" %
      (nstr(log(2), 8), nstr(sqrt(3/(2*pi)), 8), nstr(sqrt(3/(2*pi))/log(2)-1, 3)))
for TH, lab in [(mpf('0.174'), "hadron fit 174 MeV"), (mpf('0.1565'), "QCD crossover 156.5 MeV"), (mpf('0.141'), "low fit 141 MeV"), (mpf('0.340'), "high fit 340 MeV")]:
    print("  %-26s T_H/sqrt(sigma)=%s  T_H sqrt(alpha')=%s  m_pi/T_H=%s  m_rho/T_H=%s" %
          (lab, nstr(TH/sqrt(sig), 4), nstr(TH*sqrt(ap), 4), nstr(mpf('0.13957')/TH, 4), nstr(mpf('0.77526')/TH, 4)))
print("  primon gas: T_H=1 by the choice of unit (energy log n); lowest excitation/T_H = log 2 =", nstr(log(2), 8))

print("\n== 2. Expansion of log Z at the Hagedorn point, rho(m)=c (m^2+m0^2)^(-5/4) exp(m/T_H)")
print("   log Z = V/(2 pi^2) int rho(m) m^2 T K_2(m/T) dm  (Boltzmann).  Units: T_H=1.")
def F(v, m0, mmin):
    b = 1+v
    f = lambda m: (m*m+m0*m0)**(mpf(-5)/4)*m*m/b*besselk(2, b*m)*exp(m)
    pts = [mmin, 1, 10, 100, 1/v, 10/v, 100/v] if mmin < 1 else [mmin, 10, 100, 1/v, 10/v, 100/v]
    return quad(f, pts)
def dF(v, m0, mmin):                 # dF/dv, differentiated under the integral
    b = 1+v
    f = lambda m: (m*m+m0*m0)**(mpf(-5)/4)*m*m*(-3*besselk(2, b*m)/b**2-m*besselk(1, b*m)/b)*exp(m)
    pts = [mmin, 1, 10, 100, 1/v, 10/v, 100/v] if mmin < 1 else [mmin, 10, 100, 1/v, 10/v, 100/v]
    return quad(f, pts)
A = sqrt(pi/2)                       # F ~ A(-log v + ...)
print("   leading coefficient: k = V c (T_H/2 pi)^(3/2)  [F -> sqrt(pi/2)(-log v)]")
for m0, mmin, lab in [(mpf('0.5')/mpf('0.174'), mpf(0), "m0=0.5 GeV, T_H=174 MeV, m_min=0"),
                      (mpf('0.5')/mpf('0.174'), mpf('0.13957')/mpf('0.174'), "same, m_min=m_pi"),
                      (mpf('0.5')/mpf('0.141'), mpf(0), "m0=0.5 GeV, T_H=141 MeV, m_min=0"),
                      (mpf(1), mpf(0), "m0=T_H, m_min=0")]:
    print("  ", lab)
    prev = None
    for v in [mpf('1e-2'), mpf('1e-3'), mpf('1e-4'), mpf('1e-5'), mpf('1e-6')]:
        Fv = F(v, m0, mmin)
        U = -dF(v, m0, mmin)/A                                # beta_H U / k
        resid = U-1/v                                         # -(27/8) log v + const; 27/8 = 15/8 (Bessel correction) + 3/2 (factor beta^(-3/2))
        const = resid+mpf(27)/8*log(v)
        print("     v=%s  F/A+log v=%s   beta_H U/k - 1/v = %s   + (27/8) log v = %s" %
              (nstr(v, 2), nstr(Fv/A+log(v), 10), nstr(resid, 10), nstr(const, 10)))
print("   primon gas: U - 1/v -> -gamma_E = %s, no log v term (zeta is meromorphic at 1)" % nstr(-euler, 12))
for v in [mpf('1e-2'), mpf('1e-3'), mpf('1e-4')]:
    U = -diff(zeta, 1+v)/zeta(1+v)
    print("     v=%s  U-1/v=%s" % (nstr(v, 2), nstr(U-1/v, 12)))

print("\n== 3. Residue: volume at which the hadron gas has k=1 (the primon residue)")
for c, TH in [(mpf('0.16'), mpf('0.174')), (mpf('0.14'), mpf('0.174')), (mpf('0.18'), mpf('0.174'))]:
    kV = c*(TH/(2*pi))**1.5          # GeV^3
    kV_fm = kV/hc**3
    V1 = 1/kV_fm
    print("  c=%s GeV^1.5, T_H=%s GeV: k/V=%s fm^-3 ; k=1 at V=%s fm^3 (sphere radius %s fm)" %
          (nstr(c, 3), nstr(TH, 3), nstr(kV_fm, 4), nstr(V1, 4), nstr((3*V1/(4*pi))**(mpf(1)/3), 4)))
