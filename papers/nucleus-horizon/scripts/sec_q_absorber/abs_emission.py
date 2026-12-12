"""Kirchhoff emission of the absorbing two-rail system: E(t) = A_{b,c}(t) n_T(t), n_T = 1/(e^{t/T}-1).
Moments P_k(T) = int_0^inf t^k A n_T dt against the black-body values Gamma(k+1) zeta(k+1) T^(k+1).
Usage: abs_emission.py zeros_1e6.npy   -> data/sec_q_absorber/emission.json, emission_grid.npz"""
import os, sys, json, math
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta as hz, gamma as G
import abslib as al
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True)
Z = np.load(sys.argv[1]); h = 0.01; TMAX = 9000.0; R = 1500.0
ts = np.arange(h/2, TMAX, h)   # midpoint rule
pairs = [(0.1, 0.1), (0.25, 0.25), (0.5, 0.5), (1.0, 1.0), (0.25, 1.0), (0.1, 0.6)]
rho = lambda g: math.log(g/(2*math.pi))/(2*math.pi)
logS2 = np.zeros((len(pairs), len(ts))); CH = 2000
for i0 in range(0, len(ts), CH):
    t = ts[i0:i0+CH]; hi = t[-1]+R; lo = max(0.0, t[0]-R)
    g = Z[(Z > lo) & (Z < hi)]; gn = Z[Z < R-t[0]] if t[0] < R else np.array([])
    d2 = (t[:, None]-g[None, :])**2; d2n = (t[:, None]+gn[None, :])**2
    tm = 0.5*(t[0]+t[-1]); nlo = max(14.0, R-t[0])
    tail = quad(lambda x: rho(x)/(x-tm)**2, hi, np.inf)[0]+quad(lambda x: rho(x)/(x+tm)**2, nlo, np.inf)[0]+(quad(lambda x: rho(x)/(x-tm)**2, 14.0, lo)[0] if lo > 14 else 0.0)
    for j, (b, c) in enumerate(pairs):
        v = np.sum(np.log((d2+(c-b)**2)/(d2+(c+b)**2)), axis=1)-4*b*c*tail
        if len(gn): v += np.sum(np.log((d2n+(c-b)**2)/(d2n+(c+b)**2)), axis=1)
        logS2[j, i0:i0+CH] = v
A = -np.expm1(logS2)
out = dict(h=h, TMAX=TMAX, check=[], rows=[])
for j in (1, 4):
    b, c = pairs[j]
    for i in (10, 1500, 30000, 500000):
        ex = 1-al.absS2(b, c, float(ts[i])); out['check'].append((b, c, float(ts[i]), ex, float(A[j, i]))); print('check b=%g c=%g t=%.3f A: Arb %.9f zeros %.9f' % out['check'][-1])
g1 = 14.134725141734693
Ts = [1/(2*math.pi), 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0, 200.0]
for T in Ts:
    n = 1/np.expm1(ts/T)
    for j, (b, c) in enumerate(pairs):
        row = dict(T=T, b=b, c=c, planck_at_first_zero=float(1/math.expm1(g1/T)))
        for k in (1, 2, 3):
            P = float(np.sum(ts**k*A[j]*n)*h); bb = G(k+1)*hz(k+1, 1)*T**(k+1); row['eps%d' % k] = P/bb
            if k+1-2*b > 1:   # optical-model deficit: M (2pi)^(2b) Gamma(k+1-2b) zeta(k+1-2b) T^(k+1-2b)
                row['eps%d_optical' % k] = 1-(2*math.pi)**(2*b)*G(k+1-2*b)*hz(k+1-2*b, 1)*T**(-2*b)/(G(k+1)*hz(k+1, 1))
        # share of the emitted power (k=1) that lies within one half-width c+b of a zero, against the same share of a black body
        row['A_at_0'] = float(A[j, 0])
        out['rows'].append(row)
        if j in (1, 2, 4): print(' '.join('%s=%.6g' % kv for kv in row.items()))
json.dump(out, open(os.path.join(D, 'emission.json'), 'w'), indent=1)
m = ts < 400; np.savez_compressed(os.path.join(D, 'emission_grid.npz'), ts=ts[m][::5], A=A[:, m][:, ::5], pairs=np.array(pairs))
