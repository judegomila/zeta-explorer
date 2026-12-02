"""Class number 3 (d = 23): the value of the completed Eisenstein series at ONE Heegner point,
s -> E*(z_1, s), z_1 = (-1 + i sqrt(23))/2 (principal form m^2+mn+6n^2), has the functional equation
s <-> 1-s and zeros off the line Re s = 1/2; the sum over the three Heegner points is Lambda_K(s).
Search by a grid of |f| followed by Newton iteration at 30 digits."""
from mpmath import mp, mpf, mpc, zeta, gamma, pi, sqrt, besselk, cos, fabs, re, im, findroot, nstr
import sys
def LamQ(w): return pi ** (-w / 2) * gamma(w / 2) * zeta(w)
def sigma(n, z): return sum(mpf(k) ** z for k in range(1, n + 1) if n % k == 0)
def Estar(z, s):
    x, y = re(z), im(z)
    tot = LamQ(2 * s) * y ** s + LamQ(2 * s - 1) * y ** (1 - s)
    for n in range(1, 60):
        term = 4 * sqrt(y) * mpf(n) ** (s - mpf(1) / 2) * sigma(n, 1 - 2 * s) * besselk(s - mpf(1) / 2, 2 * pi * n * y) * cos(2 * pi * n * x)
        tot += term
        if n > 2 and fabs(term) < mpf(10) ** (-mp.dps - 3) * fabs(tot): break
    return tot
def f(s): return Estar(Z1, s) / (pi ** (-s) * gamma(s))     # zeros of E*(z_1, .) (gamma factor removed)
mp.dps = 30
Z1 = mpc(-1, sqrt(mpf(23))) / 2
s0 = mpc("0.3", "4.7")
print("functional equation E*(z1,s)=E*(z1,1-s) at 0.3+4.7i: rel diff", nstr(fabs(Estar(Z1, s0) - Estar(Z1, 1 - s0)) / fabs(Estar(Z1, s0)), 3))
# lattice-sum check: sum' (m^2+mn+6n^2)^-s = 2 (2/sqrt23)^s zeta(2s) E(z1,s) = 2 (2/sqrt 23)^s E*(z1,s)/(pi^-s Gamma(s))
tot = mpf(0); R = 60
for m in range(-R, R + 1):
    for n in range(-R, R + 1):
        if m or n: tot += mpf(m * m + m * n + 6 * n * n) ** (-10)
print("lattice sum at s=10 against 2 (2/sqrt23)^s f(s): rel diff", nstr(fabs(tot - 2 * (2 / sqrt(mpf(23))) ** 10 * f(mpf(10))) / tot, 3)); sys.stdout.flush()
mp.dps = 15
cands = []
t = mpf("0.5"); grid = [mpf(k) / 20 for k in range(11, 27)]
TMAX = float(sys.argv[1]) if len(sys.argv) > 1 else 60
while t < TMAX:
    row = [(abs(f(mpc(sg, t))), sg) for sg in grid]
    v, sg = min(row)
    cands.append((v, sg, t))
    t += mpf("0.1")
# local minima in t of the row minimum
loc = [cands[i] for i in range(1, len(cands) - 1) if cands[i][0] < cands[i - 1][0] and cands[i][0] <= cands[i + 1][0]]
loc.sort()
print("local minima:", len(loc)); sys.stdout.flush()
mp.dps = 30
found = []
for v, sg, t in loc[:60]:
    try:
        rt = findroot(f, mpc(sg, t), tol=mpf(10) ** (-25), maxsteps=60)
    except Exception:
        continue
    if abs(re(rt) - mpf(1) / 2) > mpf("1e-6") and 0 < re(rt) < 2 and 0 < im(rt) < TMAX + 1 and all(abs(rt - g) > mpf("1e-8") for g in found):
        found.append(rt)
        print("off-line zero of E*(z_1, s):", nstr(rt, 25), " |f| =", nstr(abs(f(rt)), 3)); sys.stdout.flush()
print("off-line zeros found with 1/2 < Re s, 0 < Im s <", TMAX, ":", len(found))
