"""Large-overlap (Gaussian / Ericson) limits by FFT synthesis; Gamma = 1.
usage: gp_limits.py SEED OUT.json
A real process with spectral density |t|^p exp(-Gamma |t|): p=0 cross section (many channels), p=1 equal-weight delay,
p=2 determinant delay with few ports (loss dominated), p=3 determinant delay with many ports.
Complex causal process z (amplitude correlation 1/(1 - i eps/Gamma)): single-channel intensity, sums of m intensities,
group delay Im z'/z, with and without a direct (constant) term; finite frequency step and noise for p=1.
"""
import sys, json, numpy as np
seed, outp = int(sys.argv[1]), sys.argv[2]
rng = np.random.default_rng(seed)
def nmax(y): return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum())
out = {}
n = 2**22
def cnoise(m=n): return (rng.standard_normal(m) + 1j*rng.standard_normal(m))/np.sqrt(2)
# --- real processes, spectrum t^p e^{-t}
for pts in (32,):
    d = 1.0/pts; span = n*d; dt = 2*np.pi/span; t = np.arange(n)*dt
    for p in (0, 1, 2, 3):
        y = np.fft.fft(np.sqrt(t**p*np.exp(-t)*dt)*cnoise()).real
        out['real_p%d' % p] = {'sim': nmax(y)/span, 'rice': float(np.sqrt((p+4)*(p+3))/(2*np.pi)), 'n': nmax(y)}
        if p == 1:
            y1 = y; var = y.var()
            # finite step: decimate; and white noise
            fs = {}
            for dec in (1, 2, 4, 8, 16, 32, 48, 64):
                for snr in (np.inf, 1e4, 1e3, 1e2, 10):
                    yy = y1[::dec]; dd = d*dec
                    if np.isfinite(snr): yy = yy + rng.standard_normal(len(yy))*np.sqrt(var/snr)
                    C = lambda e: (1-e*e)/(1+e*e)**2
                    c1, c2 = C(dd)/(1+1/snr), C(2*dd)/(1+1/snr)
                    rho = (1-2*c1+c2)/(2*(1-c1)); pm = 0.25 + np.arcsin(rho)/(2*np.pi)
                    fs['step=%.5f,snr=%g' % (dd, snr)] = {'sim': nmax(yy)/(len(yy)*dd), 'formula': float(pm/dd)}
            out['p1_step_noise'] = fs
# --- complex causal process
res = {}
for pts in (16, 32, 64, 128):
    d = 1.0/pts; span = n*d; dt = 2*np.pi/span; t = np.arange(n)*dt
    amp = np.sqrt(np.exp(-t)*dt)
    zs, zps = [], []
    for k in range(10 if pts == 32 else 1):
        c = amp*cnoise(); zs.append(np.fft.fft(c)); zps.append(np.fft.fft(1j*t*c))
    z, zp = zs[0], zps[0]
    r = {'span': span, 'I_1': nmax(np.abs(z)**2)/span, 'tau_group': nmax((zp/z).imag)/span,
         'absz': nmax(np.abs(z))/span, 'phase_deriv_min': nmax(-(zp/z).imag)/span}
    if pts == 32:
        I = np.abs(np.array(zs))**2
        for m in (2, 3, 5, 10): r['I_sum%d' % m] = nmax(I[:m].sum(0))/span
        for dr in (0.25, 0.5, 1, 2, 4, 8):       # direct amplitude / rms fluctuating amplitude
            w = dr + z; r['I_direct%.2f' % dr] = nmax(np.abs(w)**2)/span; r['tau_direct%.2f' % dr] = nmax((zp/w).imag)/span
        # distribution of group delay and its ACF robustly (clipped)
        tau = (zp/z).imag; r['tau_mean'] = float(tau.mean()); r['tau_median'] = float(np.median(tau))
        r['tau_quantiles_1_10_25_75_90_99'] = np.quantile(tau, [.01, .1, .25, .75, .9, .99]).tolist()
        r['frac_tau_negative'] = float((tau < 0).mean())
        # intensity ACF
        I0 = I[0] - I[0].mean(); f = np.fft.rfft(I0); a = np.fft.irfft(f*f.conj(), n)[:6*pts+1]; r['acf_I'] = (a/a[0]).tolist()
        # sign(tau - median) ACF is robust; and ACF of tanh-clipped delay
        tc = np.clip(tau, -8, 10); tc = tc - tc.mean(); f = np.fft.rfft(tc); a = np.fft.irfft(f*f.conj(), n)[:6*pts+1]; r['acf_tau_clip'] = (a/a[0]).tolist()
    res['pts%d' % pts] = r
out['complex'] = res
json.dump(out, open(outp, 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k.startswith('real')}, indent=0))
for k, v in res.items(): print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items() if not a.startswith('acf')})
for k, v in out['p1_step_noise'].items(): print(k, round(v['sim'], 4), round(v['formula'], 4))
