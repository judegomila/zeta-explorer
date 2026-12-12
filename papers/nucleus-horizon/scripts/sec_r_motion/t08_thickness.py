"""Part 1(d) and Part 3: motion of the levels t_n(a) (zeros of A_a(t) = Re xi(1/2 + a + i t), poles of m_a) with the
thickness a, against the heat-flow zeros at time t_heat = 2 a^2; and the exact Gaussian relations between H_t and H_0."""
import os, json, numpy as np, mpmath as mp, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
out = {}
z0 = np.load(os.path.join(D, 'zeros_t0.npy'))/2          # gamma_n, n <= 649
def levels(a, T1=1000.0, dt=0.01):
    g = hf.Grid(0.0, 2*T1 + 10, ymax=2*a)
    f = lambda t: g.eval(2*np.asarray(t) - 2j*a)[0].real
    ts = np.arange(1.0, T1, dt); v = f(ts)
    idx = np.nonzero(np.sign(v[:-1])*np.sign(v[1:]) < 0)[0]
    lo = ts[idx].copy(); hi = ts[idx+1].copy(); flo = v[idx].copy()
    for _ in range(44):
        mid = 0.5*(lo+hi); fm = f(mid); left = np.sign(fm) == np.sign(flo)
        lo = np.where(left, mid, lo); flo = np.where(left, fm, flo); hi = np.where(left, hi, mid)
    return 0.5*(lo+hi)
def rho(t): return np.log(t/(2*np.pi))/(2*np.pi)
rows = []; store = {}
for a in [0.02, 0.05, 0.1, 0.25, 0.5, 1.0]:
    tn = levels(a); th = hf.real_zeros(2*a*a, 1.0, 2000.0)/2
    n = min(len(tn), len(th), 640)
    d_heat = tn[:n] - th[:n]; d_zero = tn[:n] - z0[:n]
    def gapvar(x):
        x = x[x > 100]; return float((np.diff(x)*rho(0.5*(x[1:]+x[:-1]))).var())
    rows.append(dict(a=a, t_heat=2*a*a, n=int(n), first_levels=[float(x) for x in tn[:4]], first_heat=[float(x) for x in th[:4]],
                     rms_shift_from_zeros=float(np.sqrt((d_zero[20:]**2).mean())), mean_shift_from_zeros=float(d_zero[20:].mean()),
                     rms_diff_level_minus_heat=float(np.sqrt((d_heat[20:]**2).mean())), max_diff=float(np.abs(d_heat[20:]).max()),
                     gapvar_levels=gapvar(tn), gapvar_heat=gapvar(th), gapvar_zeros=gapvar(z0)))
    store['a%g' % a] = tn; store['h%g' % a] = th
    print(rows[-1], flush=True)
out['levels_vs_heat'] = rows
np.savez(os.path.join(D, 'levels.npz'), **store)
# exact Gaussian relations (mpmath)
mp.mp.dps = 40
def xi(s): return mp.mpf(1)/2*s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
def H0(z): return xi(mp.mpf(1)/2 + 1j*z/2)/8
chk = []
for (t, x) in [(0.3, 30.0), (0.08, 61.0), (1.0, 45.5)]:
    # H_t(x) = (pi t)^(-1/2) * int_0^oo  (1/4) A_a(x/2) exp(-a^2/t) da,  A_a(T) = Re xi(1/2 + a + i T)
    I = mp.quad(lambda a: mp.re(xi(mp.mpf(1)/2 + a + 1j*mp.mpf(x)/2))*mp.exp(-a*a/t), mp.linspace(0, 12*mp.sqrt(t), 13))/(4*mp.sqrt(mp.pi*t))
    g = hf.Grid(t, 100.0); val = g.eval([x])[0, 0].real*np.exp(-g.theta*x)
    chk.append(dict(t=t, x=x, thickness_mixture=float(I), H_t_direct=float(val), rel=float(abs(I - val)/abs(val))))
for (t, x) in [(-0.3, 30.0), (-1.0, 45.5)]:
    s = mp.sqrt(-t)
    I = mp.quad(lambda y: H0(y)*mp.exp(-(x-y)**2/(4*(-t))), mp.linspace(x - 24*s, x + 24*s, 49))/mp.sqrt(4*mp.pi*(-t))
    g = hf.Grid(t, 100.0); val = g.eval([x])[0, 0].real*np.exp(-g.theta*x)
    chk.append(dict(t=t, x=x, height_convolution=float(mp.re(I)), H_t_direct=float(val), rel=float(abs(mp.re(I) - val)/abs(val))))
for c in chk: print(c, flush=True)
out['gaussian_relations'] = chk
json.dump(out, open(os.path.join(D, 'thickness.json'), 'w'), indent=1)
