"""(i) Damping of the prime-power components of the zero fluctuations under the forward heat flow, against
exp(-(t/4) log n (log(x/4 pi) - log n)) [the linearised gas rate 2 pi rho k - k^2 at k = (log n)/2];
(ii) height dependence of |t_n(a) - gamma_n(2 a^2)|; (iii) the collision of zeros 9 and 10 (mpmath residual)."""
import os, json, numpy as np, mpmath as mp, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
out = {}
f = np.load(os.path.join(D, 'flow_fwd.npz'))
def Nsm(x, t): return x/(4*np.pi)*np.log(x/(4*np.pi)) - x/(4*np.pi) + 7/8 + t/16*np.log(x/(4*np.pi))
z = f['t0']; sel = np.nonzero((z > 600) & (z < 1990))[0]
Lm = float(np.log(z[sel]/(4*np.pi)).mean())
rows = []
vm = {2: np.log(2), 3: np.log(3), 4: np.log(2), 5: np.log(5), 7: np.log(7), 8: np.log(2), 9: np.log(3), 11: np.log(11)}
for n, lam in vm.items():
    ln = np.log(n); amp0 = -lam/(np.pi*np.sqrt(n)*ln)       # coefficient of sin((x/2) log n) in S(T), T = x/2
    r = dict(n=n, explicit_formula_amp=float(amp0))
    for t in [0.0, 0.1, 0.2, 0.5, 1.0, 2.0]:
        zt = f['t%g' % t][sel]; u = Nsm(zt, t) - sel - 1 + 0.5      # N(x_k) - (k - 1/2): fluctuation at the zero
        u = u - u.mean()
        ph = zt*ln/2
        # least squares on sin and cos
        A = np.vstack([np.sin(ph), np.cos(ph)]).T; c, *_ = np.linalg.lstsq(A, u, rcond=None)
        r['t%g' % t] = [float(c[0]), float(c[1])]
        r['pred%g' % t] = float(amp0*np.exp(-(t/4)*ln*(Lm - ln)))
    rows.append(r); print(r, flush=True)
out['rung_damping'] = rows; out['mean_log_x_over_4pi'] = Lm
lv = np.load(os.path.join(D, 'levels.npz'))
hd = []
for a in [0.1, 0.25, 0.5]:
    tn = lv['a%g' % a]; th = lv['h%g' % a]; n = min(len(tn), len(th), 640); d = tn[:n] - th[:n]
    hd.append(dict(a=a, rms_n_20_150=float(np.sqrt((d[20:150]**2).mean())), rms_n_150_400=float(np.sqrt((d[150:400]**2).mean())), rms_n_400_640=float(np.sqrt((d[400:640]**2).mean())),
                   over_a4=[float(np.sqrt((d[20:150]**2).mean())/a**4), float(np.sqrt((d[400:640]**2).mean())/a**4)]))
    print(hd[-1])
out['level_minus_heat_by_height'] = hd
mp.mp.dps = 60
def Phi_mp(u):
    s = mp.mpf(0)
    for n in range(1, 60):
        term = (2*mp.pi**2*n**4*mp.exp(9*u) - 3*mp.pi*n**2*mp.exp(5*u))*mp.exp(-mp.pi*n*n*mp.exp(4*u))
        s += term
        if abs(term) < mp.mpf(10)**(-mp.mp.dps-10) and n > 3: break
    return s
def Hk(t, x, k):
    fn = (lambda u: mp.exp(t*u*u)*Phi_mp(u)*mp.cos(x*u)) if k == 0 else (lambda u: -u*mp.exp(t*u*u)*Phi_mp(u)*mp.sin(x*u)) if k == 1 else (lambda u: -u*u*mp.exp(t*u*u)*Phi_mp(u)*mp.cos(x*u))
    return mp.quad(fn, mp.linspace(0, 2.2, 56))
x, t, err = hf.double_zero(99.3285, -1.8779, xmax=220)
h0, h1, h2 = Hk(mp.mpf(t), mp.mpf(x), 0), Hk(mp.mpf(t), mp.mpf(x), 1), Hk(mp.mpf(t), mp.mpf(x), 2)
out['collision_9_10'] = dict(x_c=float(x), t_c=float(t), newton_res=float(err), H_over_H2=float(h0/h2), H1_over_H2=float(h1/h2), two_body=-(2*(49.773832478-48.005150881))**2/8)
print(out['collision_9_10'])
json.dump(out, open(os.path.join(D, 'rungs.json'), 'w'), indent=1)
