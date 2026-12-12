"""Part 4: complex Dirichlet characters as a candidate 'rotation'. Zeros of L(s, chi) on the critical line for
t in [-T, T]: chi mod 5 with chi(2) = i (odd, order 4), chi mod 7 with chi(3) = exp(2 pi i/3) (even, order 3),
and the real character mod 5 as a control. Asymmetry of the zero set and of the time delay under t -> -t;
the chirality formula; a check of |S_a| < 1 in the upper half-plane."""
import os, json, numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
mp.mp.dps = 25
def char(q, gen, val):
    chi = [mp.mpc(0)]*q; x = 1; v = mp.mpc(1)
    for k in range(q-1):
        chi[x] = v; x = x*gen % q; v *= val
    return chi
w3 = mp.expjpi(mp.mpf(2)/3)
CH = {'mod5_chi(2)=i': (5, char(5, 2, 1j)), 'mod7_chi(3)=w3': (7, char(7, 3, w3)), 'mod5_real': (5, char(5, 2, -1))}
out = {}
for name, (q, chi) in CH.items():
    kap = 0 if abs(chi[q-1] - 1) < 1e-9 else 1
    Lf = lambda s: mp.dirichlet(s, chi)
    def Lam(s): return (mp.mpf(q)/mp.pi)**((s+kap)/2)*mp.gamma((s+kap)/2)*Lf(s)
    s0 = mp.mpf(1)/2 + 1j
    eps = Lam(s0)/mp.conj(Lam(s0))
    gauss = sum(chi[n]*mp.expjpi(mp.mpf(2*n)/q) for n in range(q)); eps_th = gauss/((1j)**kap*mp.sqrt(q))
    h = mp.sqrt(eps)
    def Z(t):
        s = mp.mpf(1)/2 + 1j*mp.mpf(t)
        return mp.re(Lam(s)/h)*mp.exp(mp.pi*abs(t)/4)
    T = 100.0; ts = np.arange(-T, T + 1e-9, 0.02); vals = [Z(t) for t in ts]
    zs = []
    for i in range(len(ts)-1):
        if vals[i]*vals[i+1] < 0:
            g = mp.findroot(Z, (ts[i], ts[i+1]), solver='anderson', tol=1e-18)
            zs.append(float(g))
    zs = np.array(zs)
    res = max(float(abs(Lf(mp.mpf(1)/2 + 1j*mp.mpf(g)))) for g in zs[::7])
    pos = zs[zs > 0]; neg = -zs[zs < 0][::-1]
    # smooth count of zeros with 0 < gamma < T (one sign of t): (T/2pi) log(qT/(2 pi e)) + O(1)
    Nsm = T/(2*np.pi)*np.log(q*T/(2*np.pi*np.e))
    n = min(len(pos), len(neg))
    # time delay at a = 1/4: tau(t) = 2 Re Lambda'/Lambda(1/2 + a + i t)
    def tau(a, t):
        s = mp.mpf(1)/2 + a + 1j*mp.mpf(t)
        return float(2*mp.re(mp.diff(lambda u: mp.log(Lam(u)), s)))
    def tau_exact(a, t):
        s = mp.mpf(1)/2 + a + 1j*mp.mpf(t)
        return float(2*mp.re(mp.log(mp.mpf(q)/mp.pi)/2 + mp.digamma((s+kap)/2)/2 + mp.diff(Lf, s)/Lf(s)))
    a = 0.25; tg = np.arange(0.05, 60, 0.05)
    tp = np.array([tau_exact(a, t) for t in tg]); tm = np.array([tau_exact(a, -t) for t in tg])
    # chirality formula: tau(t) - tau(-t) = -4 sum Lambda(n) Im chi(n) n^(-1/2-a) sin(t log n)  (absolutely convergent for a > 1/2)
    def odd_formula(a, t, N=200000):
        import sympy
        return None
    # check |S_a(z)| < 1 for Im z > 0: |Lam(1/2 - a - i z)| / |Lam(1/2 + a - i z)|, z = t + i c
    mx = 0.0; arg = None
    for a2 in [0.5, 0.25, 0.1]:
        for c in [0.02, 0.1, 0.5, 2.0]:
            for t in np.arange(-40, 40.01, 0.25):
                z = mp.mpc(t, c)
                r = float(abs(Lam(mp.mpf(1)/2 - a2 - 1j*z))/abs(Lam(mp.mpf(1)/2 + a2 - 1j*z)))
                if r > mx: mx, arg = r, (a2, c, float(t))
    out[name] = dict(q=q, kappa=kap, root_number=[float(mp.re(eps)), float(mp.im(eps))], root_number_gauss=[float(mp.re(eps_th)), float(mp.im(eps_th))],
                     n_pos=int(len(pos)), n_neg=int(len(neg)), N_smooth=float(Nsm), first_pos=[float(x) for x in pos[:8]], first_neg=[float(-x) for x in neg[:8]],
                     max_abs_L_at_zeros=res, mean_abs_diff_ordered=float(np.abs(pos[:n]-neg[:n]).mean()), mean_diff_ordered=float((pos[:n]-neg[:n]).mean()),
                     mean_spacing_at_T=float(2*np.pi/np.log(q*T/(2*np.pi))),
                     delay_a=a, delay_mean_pos=float(tp.mean()), delay_mean_neg=float(tm.mean()), delay_rms_odd=float(np.sqrt(((tp-tm)**2).mean())),
                     delay_rms_even_fluct=float((0.5*(tp+tm)).std()), max_S_ratio=mx, max_S_at=arg)
    np.savez(os.path.join(D, 'spin_%s.npz' % name.split('_')[0]) if name != 'mod5_real' else os.path.join(D, 'spin_mod5real.npz'), zeros=zs, tg=tg, tp=tp, tm=tm)
    print(name, out[name], flush=True)
json.dump(out, open(os.path.join(D, 'spin.json'), 'w'), indent=1)
