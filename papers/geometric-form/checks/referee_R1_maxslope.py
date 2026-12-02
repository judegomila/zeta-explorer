# Referee check R1: abstract twisted lattice with Z(1)/Z(xi)=1 and a rank-one sublattice of degree log N.
# V=C^2, Theta_1 = id, Theta_xi = diag(N, 1/N), Lambda_{xi,iota} = O_iota^2, only xi allowed at every prime.
from fractions import Fraction as Fr
from math import log
for N in (2, 6, 30, 210, 10**6):
    Z1 = Fr(1); Zxi = Fr(N)**2 * Fr(1, N)**2          # det(Theta^* Theta)
    y = (Fr(1, N), Fr(0))                             # y = e1/N ; Theta_xi y = e1 integral at every prime
    img = (N * y[0], Fr(1, N) * y[1])
    integral = all(c.denominator == 1 for c in img)
    c = log(y[0]**2 + y[1]**2)                        # log Gram_sigma(y), same at every sigma (rational)
    delta = 0.0
    print("N=%8d  Z(1)/Z(xi)=%s  y integral=%s  c=%.4f  delta=0  certified degree of C y >= %.4f = log N; b_vol=0"
          % (N, Z1 / Zxi, integral, c, -(c + 2 * delta) / 2))
# full lattice F^theta = (1/N) Z + N Z: degree 0, slopes +log N, -log N; Theorem C' with n=1, n'=1, z=N e2:
N = 30
c = log(Fr(1, N**2)); bshort = log(N**2); print("C' check: c + 2*0 + 1*(b_short + 0) + 0 =", c + bshort, ">= 0 (equality)")
