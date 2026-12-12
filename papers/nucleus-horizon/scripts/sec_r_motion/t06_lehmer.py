"""'The next to fall': closest pairs among the first 10^6 zeta zeros (Odlyzko's table, 9 decimals), with
 - the two-body time  -(dx)^2/8, dx = 2*dgamma  (an upper bound for the collision time t_c: see NOTE.md),
 - the Csordas-Smith-Varga number lambda_K (a lower bound for t_c when dx^2 g_K < 4/5),
 - a local estimate of t_c: backward integration of dx_k/dt = 2 sum 1/(x_k - x_j) for the pair and M neighbours
   on each side, with an outer ring of frozen zeros (validated against the exact H_t collision times of
   collisions_low.json).
Also the pair K = 1,115,578 (zeros computed with mpmath) of Csordas-Smith-Varga (published bound -4.379e-6)
and the two-body number for the pair K = 1,048,449,114 from its published gap (published bound -5.895e-9)."""
import os, json, numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
g1 = np.load(os.environ['ZEROS_1E6_NPY'])   # first 10^6 zeta zeros as float64 .npy (scripts/README.md, "Input that is not stored")
X = 2*g1
def csv_full(k):
    a, b = X[k], X[k+1]; oth = np.delete(X, [k, k+1])
    gK = np.sum(1/(a-oth)**2 + 1/(b-oth)**2) + np.sum(1/(a+X)**2 + 1/(b+X)**2)
    gK += 2*np.log(X[-1]/(4*np.pi))/(4*np.pi)/(X[-1]-a)          # zeros beyond the table (density tail)
    return gK
def lam(d, gK):
    q = d*d*gK
    return ((1 - 1.25*q)**0.8 - 1)/(8*gK) if q < 0.8 else None
def local_tc(xs, i, M=150, R=150):
    """xs: sorted zeros (x units); pair (i, i+1). Inner 2M+2 zeros move, R on each side frozen."""
    lo = max(0, i - M - R); hi = min(len(xs), i + 2 + M + R)
    w = xs[lo:hi].astype(float).copy(); c = i - lo; w -= w[c]      # offsets from the pair: keeps the tolerances meaningful
    mov = np.arange(max(0, c - M), min(len(w), c + 2 + M)); ci = c - mov[0]
    fixed = np.delete(w, mov); g0 = w[c+1] - w[c]
    def rhs(s, y):                      # s = -t >= 0 ; dy/ds = -2 sum 1/(y_k - y_j)
        d = y[:, None] - y[None, :]; np.fill_diagonal(d, np.inf)
        f = (1/d).sum(1) + (1/(y[:, None] - fixed[None, :])).sum(1)
        return -2*f
    ev = lambda s, y: (y[ci+1] - y[ci]) - 0.02*g0
    ev.terminal = True; ev.direction = -1
    def ev2(s, y):                      # another pair of the window about to collide first: stop
        d = np.diff(y); d[ci] = np.inf; return d.min() - 0.02*g0
    ev2.terminal = True; ev2.direction = -1
    sol = solve_ivp(rhs, [0, 3*g0*g0/8], w[mov], events=[ev, ev2], rtol=1e-11, atol=1e-12*g0, method='DOP853')
    if not sol.t_events[0].size: return None
    s = sol.t_events[0][0]; y = sol.y_events[0][0]; g = y[ci+1] - y[ci]
    # other pairs that came closer than the centre pair would signal an earlier collision elsewhere
    return -(s + g*g/8), float(np.diff(y).min()/g)
out = {}
# validation of the local estimate on low pairs
low = json.load(open(os.path.join(D, 'collisions_low.json')))
val = []
for r in sorted([x for x in low if x['t_c'] is not None and x['lam_CSV'] is not None], key=lambda x: -x['t_c'])[:8]:
    k = r['k'] - 1
    est = local_tc(X[:3000], k, M=25, R=60)
    val.append(dict(k=r['k'], t_c_exact=r['t_c'], t_c_local=est[0] if est else None, rel=(est[0]/r['t_c'] - 1) if est else None))
    print(val[-1], flush=True)
out['validation_local_vs_exact'] = val
# closest pairs among the first 10^6 zeros
gaps = np.diff(g1); order = np.argsort(gaps)[:15]
rows = []
for k in order:
    d = 2*gaps[k]; gK = csv_full(k); L = lam(d, gK); est = local_tc(X, k)
    rows.append(dict(K=int(k+1), gamma_K=float(g1[k]), dgamma=float(gaps[k]), s_norm=float(gaps[k]*np.log(g1[k]/(2*np.pi))/(2*np.pi)),
                     two_body=float(-d*d/8), d2g=float(d*d*gK), lam_CSV=(float(L) if L is not None else None),
                     t_c_local=(est[0] if est else None), other_min_gap_ratio=(est[1] if est else None)))
    print(rows[-1], flush=True)
out['closest_pairs_first_1e6'] = rows
# Csordas-Smith-Varga pair K = 1,115,578
mp.mp.dps = 25
K = 1115578; W = 60
zs = np.array([float(2*mp.im(mp.zetazero(n)) - 2*mp.im(mp.zetazero(K))) for n in range(K - W, K + W + 2)])   # offsets from x_K
xK = float(2*mp.im(mp.zetazero(K))); gamK = xK/2; gamK1 = float(mp.im(mp.zetazero(K+1)))
c = W; a, b = zs[c], zs[c+1]; oth = np.delete(zs, [c, c+1])
rho = np.log(xK/(4*np.pi))/(4*np.pi)
gK = np.sum(1/(a-oth)**2 + 1/(b-oth)**2) + 2*rho*(1/(zs[-1]-a) + 1/(a-zs[0]))   # neighbours + density tail both sides
d = b - a; L = lam(d, gK); est = local_tc(zs, c, M=30, R=30)
out['CSV_pair_1115578'] = dict(gamma_K='%.9f' % gamK, gamma_K1='%.9f' % gamK1, dgamma=float(d/2), dx=float(d), gK=float(gK), d2g=float(d*d*gK),
                               two_body=float(-d*d/8), lam_CSV=float(L), published=-4.379e-6, t_c_local=(est[0] if est else None))
print(out['CSV_pair_1115578'])
dg = 0.0001085696
out['COSV_pair_1048449114'] = dict(dgamma=dg, two_body=-(2*dg)**2/8, published=-5.895e-9)
print(out['COSV_pair_1048449114'])
json.dump(out, open(os.path.join(D, 'lehmer.json'), 'w'), indent=1)
