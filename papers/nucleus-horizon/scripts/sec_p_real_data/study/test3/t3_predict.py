"""test-3 predictions recomputed independently of prereg/pC_zeros.py: segmented sieve to 1e8 (prereg: 2e7), tail by quadrature,
window average of exp(-2aL) analytic over the exact interior window [A,B]."""
import sys, json, numpy as np
from scipy.integrate import quad
A, B = float(sys.argv[1]), float(sys.argv[2]); NMAX = 100_000_000; X = np.log(NMAX)
# primes by odd-only sieve
h = NMAX//2; s = np.ones(h, bool); s[0] = False
for i in range(1, (int(NMAX**.5)+1)//2 + 1):
    if s[i]: s[2*i*(i+1)::2*i+1] = False
p = np.concatenate(([2], 2*np.nonzero(s)[0]+1)).astype(float); lp = np.log(p)
rows = []
for a in (0.05, 0.1, 0.25, 0.5, 1.0):
    M = {}
    for k in (0, 2, 4):
        tot = 0.0; m = 1
        while 2.0**m <= NMAX:
            sel = p <= NMAX**(1.0/m)*(1+1e-12); q = p[sel]**m; q = q[q <= NMAX]; l = lp[:len(q)]
            tot += np.sum(np.sort(l*l*(m*l)**k*q**(-1-2*a))); m += 1
        tail = quad(lambda u: u**(k+1)*np.exp(-2*a*(u-X)), X, np.inf)[0]*np.exp(-2*a*X)
        M[k] = (tot + tail, tail/(tot+tail))
    fourV = 2*M[0][0]
    # <exp(-2aL)> uniform in t on [A,B]:  (2pi)^(2a) (B^(1-2a) - A^(1-2a)) / ((1-2a)(B-A)); log form at a = 1/2
    ex = (2*np.pi)**(2*a)*((np.log(B/A)/(B-A)) if abs(a-0.5) < 1e-12 else (B**(1-2*a)-A**(1-2*a))/((1-2*a)*(B-A)))
    x = p**(-1-2*a); k3 = -6*np.sum(np.sort(lp**3*x*x/(1-x)**2)[::1])
    k3 += -6*quad(lambda u: u*u*np.exp(-(1+4*a)*(u-X)), X, np.inf)[0]*np.exp(-(1+4*a)*X)   # primes above NMAX
    var = fourV - ex/(2*a*a); rate = np.sqrt(M[4][0]/M[2][0])/(2*np.pi)
    rows.append({'a': a, 'fourV': fourV, 'tail_frac_M0': M[0][1], 'tail_frac_M2': M[2][1], 'tail_frac_M4': M[4][1], 'mean_exp_m2aL': ex, 'var_pred': var,
                 'class_term': (1-ex)/(2*a*a), 'prime_term': fourV-1/(2*a*a), 'kappa3': k3, 'skew_pred': k3/var**1.5,
                 'c_a': a/np.pi*np.sqrt(M[4][0]/M[2][0]), 'rice_rate': rate, 'rice_count_interior': rate*(B-A)})
    print(rows[-1], flush=True)
json.dump({'A': A, 'B': B, 'NMAX': NMAX, 'rows': rows}, open(sys.argv[3], 'w'), indent=1)
