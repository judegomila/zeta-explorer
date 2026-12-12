"""Mean and fluctuation of the absorption A_{b,c}(t) = 1-|S_b(t+ic)|^2 in windows, from the zeros (product form) with
an Arb cross-check; ripple against the overlap kappa.   Usage: abs_stats.py zeros_1e6.npy T0 W   -> data/sec_q_absorber/stats_T0.json"""
import os, sys, json, math
import numpy as np
from scipy.integrate import quad
import abslib as al
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True)
Z = np.load(sys.argv[1]); T0 = float(sys.argv[2]); W = float(sys.argv[3]); R = 2000.0; step = 0.05
ident = json.load(open(os.path.join(D, 'identities.json')))
ts = np.arange(T0, T0+W, step)
Lmid = math.log((T0+W/2)/(2*math.pi))
pairs = [(0.25, 1.0), (0.25, 0.75), (0.1, 0.6), (0.5, 1.5), (0.5, 1.0), (0.25, 0.5), (0.1, 0.1), (0.25, 0.25), (0.5, 0.5), (1.0, 1.0)]
kap = [0.1, 0.2, 0.34, 0.6, 1.0, 1.5, 2.0, 3.0, 4.0]
ripple = [(k*math.pi/Lmid, k*math.pi/Lmid+0.5) for k in kap]+[(k*math.pi/Lmid, k*math.pi/Lmid) for k in kap]
allp = pairs+ripple
rho = lambda g: math.log(g/(2*math.pi))/(2*math.pi)
def tailsum(t, lo, hi):  # sum over zeros outside [lo,hi] (and all negative ones) of 1/(t-g)^2, smooth density
    v = quad(lambda g: rho(g)/(g-t)**2, hi, np.inf)[0]+quad(lambda g: rho(g)/(g+t)**2, 14.0, np.inf)[0]
    if lo > 14.0: v += quad(lambda g: rho(g)/(g-t)**2, 14.0, lo)[0]
    return v
logS2 = np.zeros((len(allp), len(ts)))
CH = 1000
for i0 in range(0, len(ts), CH):
    t = ts[i0:i0+CH]; lo = max(0.0, t[0]-R); hi = t[-1]+R
    g = Z[(Z > lo) & (Z < hi)]; d2 = (t[:, None]-g[None, :])**2
    tl = np.array([tailsum(x, lo, hi) for x in (t[0], t[-1])]); tail = np.interp(t, [t[0], t[-1]], tl)
    for j, (b, c) in enumerate(allp):
        logS2[j, i0:i0+CH] = np.sum(np.log((d2+(c-b)**2)/(d2+(c+b)**2)), axis=1)-4*b*c*tail
out = dict(T0=T0, W=W, step=step, Lmid=Lmid, pairs=[], ripple=[])
# Arb cross-check
chk = []
for j in (0, 3, 7):
    b, c = allp[j]
    for i in (0, len(ts)//3, len(ts)-1):
        ex = al.absS2(b, c, float(ts[i])); chk.append((b, c, float(ts[i]), ex, float(np.exp(logS2[j, i]))))
        print('check b=%g c=%g t=%.2f  Arb %.8e  zeros %.8e' % chk[-1])
out['arb_check'] = chk
pw = lambda b: float(np.mean((ts/(2*math.pi))**(-2*b)))
def blockerr(x, nb=10):
    m = [np.mean(y) for y in np.array_split(x, nb)]; return float(np.std(m, ddof=1)/math.sqrt(nb))
for j, (b, c) in enumerate(allp):
    s2 = np.exp(logS2[j]); A = 1-s2; X = s2*(ts/(2*math.pi))**(2*b)
    d = dict(b=b, c=c, kappa_b=b*Lmid/math.pi, mean_S2=float(s2.mean()), err=blockerr(s2), rms_S2=float(s2.std()), mean_A=float(A.mean()), min_A=float(A.min()), max_A=float(A.max()),
             mean_X=float(X.mean()), err_X=blockerr(X), rms_X=float(X.std()), smooth=pw(b), mean_optical_depth=float(-logS2[j].mean()), two_b_L=2*b*float(np.mean(np.log(ts/(2*math.pi)))))
    if c > b:
        key = '%g,%g' % (b, c)
        if key in ident['euler_means']: d['M2'] = ident['euler_means'][key]['M2']; d['rmsX_pred'] = ident['euler_means'][key]['rms']
    else:
        key = '%g' % b
        if True:
            G0, g1 = al.diagonal_constants(b, 200000)
            d['X_pred'] = G0*(float(np.mean(np.log(ts/(2*math.pi))))+2*ident['euler_gamma']+g1); d['G0'] = G0; d['g1'] = g1
    (out['pairs'] if j < len(pairs) else out['ripple']).append(d)
    print(' '.join('%s=%.5g' % (k, v) for k, v in d.items() if v is not None))
json.dump(out, open(os.path.join(D, 'stats_%g.json' % T0), 'w'), indent=1)
if T0 == 1e4: np.savez_compressed(os.path.join(D, 'grid_1e4.npz'), ts=ts[:40000], logS2=logS2[:len(pairs), :40000], pairs=np.array(pairs))
