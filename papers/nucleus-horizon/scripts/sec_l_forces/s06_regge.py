# Regge fit of the rho-a2 leading trajectory and width/spacing ratios. Masses, widths in GeV
# (rho, rho3 from PDG 2024 as quoted in a secondary source; a2, a4, rho5, a6 from memory of PDG listings).
import numpy as np
J = np.array([1, 2, 3, 4, 5, 6]); name = ["rho(770)", "a2(1320)", "rho3(1690)", "a4(1970)", "rho5(2350)", "a6(2450)"]
M = np.array([0.77526, 1.3182, 1.6888, 1.967, 2.330, 2.450]); G = np.array([0.1474, 0.107, 0.161, 0.324, 0.400, 0.400])
for sel, lab in [(slice(0, 4), "J=1..4"), (slice(0, 6), "J=1..6")]:
    A = np.vstack([np.ones_like(M[sel]), M[sel]**2]).T
    (a0, ap), res, *_ = np.linalg.lstsq(A, J[sel].astype(float), rcond=None)
    rms = np.sqrt(np.mean((A@np.array([a0, ap])-J[sel])**2))
    sig = 1/(2*np.pi*ap); hc = 0.1973269804
    print("%s: alpha0=%.4f alpha'=%.4f GeV^-2  rms(J)=%.3f  sigma=1/(2 pi alpha')=%.4f GeV^2 = %.3f GeV/fm  sqrt(sigma)=%.1f MeV"
          % (lab, a0, ap, rms, sig, sig/hc, 1e3*np.sqrt(sig)))
    if lab == "J=1..4": a0s, aps = a0, ap
print("state        M      Gamma   Gamma/M   M*Gamma*alpha' (width/spacing in J)   Im alpha / same-signature spacing")
for n, m, g in zip(name, M, G):
    print("%-11s %.4f %.4f  %.3f     %.3f                                 %.3f" % (n, m, g, g/m, aps*m*g, aps*m*g/2))
print("thickness dictionary a = 1/2 + alpha(s) (Freund-Witten variable a_FW=-alpha, paper: a_i=1/2-z_i):")
for s, lab in [(0.0, "s=0"), (M[0]**2, "s=m_rho^2"), (0.938272**2*4, "s=4 m_N^2")]:
    print("   %-10s alpha(s)=%.3f  a=%.3f" % (lab, a0s+aps*s, 0.5+a0s+aps*s))
print("   a=0 at alpha(s)=-1/2: s=%.3f GeV^2 (spacelike)" % ((-0.5-a0s)/aps))
sig = 0.18
print("sigma=0.18 GeV^2: alpha'=1/(2 pi sigma)=%.4f GeV^-2; %.3f GeV/fm; sqrt(sigma)=%.1f MeV" % (1/(2*np.pi*sig), sig/0.1973269804, 1e3*np.sqrt(sig)))
