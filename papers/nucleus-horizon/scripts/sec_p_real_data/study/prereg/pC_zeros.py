"""Numbers for prereg-3 (kind B, mathematics data): time delay of the zeros with index 1,000,001..2,000,000."""
import sys, json, numpy as np, mpmath as mp
def vm(N):
    s = np.ones(N+1, bool); s[:2] = False
    for i in range(2, int(N**.5)+1):
        if s[i]: s[i*i::i] = False
    ps = np.nonzero(s)[0]; n = []; lam = []
    for p in ps:
        q = int(p)
        while q <= N: n.append(q); lam.append(np.log(p)); q *= int(p)
    n = np.array(n, float); o = np.argsort(n); return n[o], np.array(lam)[o], ps
mode = sys.argv[1]
if mode == 'numbers':
    NMAX = 20_000_000; n, lam, ps = vm(NMAX); ln = np.log(n); X = np.log(NMAX)
    def M(k, a):   # sum Lambda^2 (log n)^k n^(-1-2a) with prime-number-theorem tail  int_X^inf u^(k+1) e^(-2a u) du
        tail = float(mp.gammainc(k+2, 2*a*X)/mp.mpf(2*a)**(k+2))
        return float((lam**2*ln**k*n**(-1-2*a)).sum() + tail), tail
    # window: zeros number 1,000,001 .. 2,000,000
    Nc = lambda T: mp.re(mp.siegeltheta(T)/mp.pi + 1)
    T1 = float(mp.findroot(lambda T: Nc(T) - 1_000_000.5, 6.0e5)); T2 = float(mp.findroot(lambda T: Nc(T) - 2_000_000.5, 1.13e6))
    ts = np.linspace(T1, T2, 200001); Lw = np.log(ts/(2*np.pi))
    out = {'window': {'T1_smooth_count': T1, 'T2_smooth_count': T2, 'length': T2-T1, 'L_min': float(Lw[0]), 'L_max': float(Lw[-1]), 'L_mean': float(Lw.mean())}, 'rows': []}
    for a in (0.02, 0.05, 0.1, 0.25, 0.5, 1.0):
        M0, tl0 = M(0, a); M2, tl2 = M(2, a); M4, tl4 = M(4, a)
        fourV = 2*M0; ex = float(np.exp(-2*a*Lw).mean()); var = fourV - ex/(2*a*a); rm = (1-ex)/(2*a*a)
        x = ps.astype(float)**(-1-2*a); lp = np.log(ps)
        k3 = float(-6*(lp**3*x*x/(1-x)**2).sum())     # converges absolutely for a > 0 (x^2 = p^(-2-4a))
        rate = np.sqrt(M4/M2)/(2*np.pi)
        out['rows'].append({'a': a, 'kappa_mean': a*float(Lw.mean())/np.pi, 'fourV': fourV, 'tail_fraction_M0': tl0/M0, 'mean_exp_m2aL': ex,
                            'var_pred': var, 'rm_term': rm, 'prime_term': fourV - 1/(2*a*a), 'kappa3_limit': k3, 'skew_limit': k3/fourV**1.5,
                            'skew_with_var_pred': k3/var**1.5, 'c_a': a/np.pi*np.sqrt(M4/M2), 'rice_rate_per_unit_t': float(rate),
                            'rice_maxima_in_window': float(rate*(T2-T1)), 'tail_fraction_M4': tl4/M4})
    json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
else:   # Kac-Rice / Gaussian-Rice ratio at a, truncated at n <= NT, on a t-window disjoint from the test window
    a = float(sys.argv[3]); t0 = float(sys.argv[4]); length = float(sys.argv[5]); NT = int(sys.argv[6])
    n, lam, ps = vm(NT); ln = np.log(n); w = lam*ln*n**(-0.5-a)
    M2 = (lam**2*ln**2*n**(-1-2*a)).sum(); M4 = (lam**2*ln**4*n**(-1-2*a)).sum(); rate_g = np.sqrt(M4/M2)/(2*np.pi)
    dt = 0.02; nb = 20; counts = []
    for b in range(nb):
        tt = t0 + b*length/nb + np.arange(0, length/nb + dt, dt); d = np.empty(len(tt))
        for i in range(0, len(tt), 20000):
            d[i:i+20000] = np.sin(np.outer(tt[i:i+20000], ln)) @ w      # tau'(t)/2 for the truncated sum
        counts.append(int(np.sum((d[:-1] > 0) & (d[1:] <= 0))))
    c = np.array(counts, float); tot = c.sum(); r = tot/(rate_g*length)
    res = {'a': a, 't0': t0, 'length': length, 'n_trunc': NT, 'terms': int(len(n)), 'maxima': int(tot), 'gauss_rice_rate_trunc': float(rate_g),
           'ratio': float(r), 'ratio_err_subblocks': float(c.std(ddof=1)/np.sqrt(nb)/(rate_g*length/nb)), 'count_var_over_mean': float(c.var(ddof=1)/c.mean())}
    json.dump(res, open(sys.argv[2], 'w'), indent=1); print(json.dumps(res))
