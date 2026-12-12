"""Time-domain content of the absorbed reflection S_b(t+ic), of the absorption A and of the time delay: lines at log n.
S_b(t+ic) = [G(s1')/G(s2')] zeta(s1')/zeta(s2'),  s1' = 1/2+(c-b)-it, s2' = 1/2+(c+b)-it ;  zeta(s1')/zeta(s2') = sum a_n n^{-s1} e^{it log n},
a_n = prod_{p|n}(1-p^{-2b}).   Usage: echo_fft.py T0 W   -> data/sec_q_absorber/echo_T0.json, echo_T0.npz"""
import os, sys, json, math
import numpy as np
from flint import acb, ctx
ctx.prec = 80
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True)
T0 = float(sys.argv[1]); W = float(sys.argv[2]); dt = 0.2
ts = np.arange(T0, T0+W, dt); w = np.hanning(len(ts)); w /= w.sum()
us = np.arange(-1.0, 3.6, 0.0005)
def cplx(v): return complex(float(v.real.mid()), float(v.imag.mid()))
def Gf(s): return s*(s-1)/2*(acb.pi()**(-s/2))*(s/2).gamma()
def factor(n):
    f = set(); p = 2
    while p*p <= n:
        while n % p == 0: f.add(p); n //= p
        p += 1
    if n > 1: f.add(n)
    return f
def mangoldt(n):
    f = factor(n); return math.log(list(f)[0]) if len(f) == 1 else 0.0
def spec(x): return np.array([np.sum(x*w*np.exp(-1j*u*ts)) for u in us])
out = dict(T0=T0, W=W, dt=dt, cases=[]); save = dict(us=us)
for b, c in [(0.25, 1.0), (0.25, 0.25), (0.5, 0.5)]:
    zr = []; full = []; tau = []
    for t in ts:
        s1 = acb(0.5+c-b, -t); s2 = acb(0.5+c+b, -t); r = s1.zeta()/s2.zeta(); zr.append(cplx(r)); full.append(cplx(r*Gf(s1)/Gf(s2)))
    zr = np.array(zr); full = np.array(full)
    sp = np.abs(spec(zr)); spf = np.abs(spec(full*(ts/(2*math.pi))**b)); spA = np.abs(spec(np.abs(zr)**2))
    rows = []
    for n in range(1, 17):
        an = np.prod([1-p**(-2*b) for p in factor(n)]) if n > 1 else 1.0
        i = int(round((math.log(n)-us[0])/0.0005)); pk = float(sp[max(0, i-3):i+4].max()); pkf = float(spf[max(0, i-3):i+4].max())
        rows.append(dict(n=n, delay=math.log(n), predicted=float(an*n**(-(0.5+c-b))), measured=pk, measured_full_S_times_power=pkf))
    out['cases'].append(dict(b=b, c=c, rows=rows, gamma_phase_over_pi_b_half=float(np.mean(np.angle(full/zr))/(math.pi*b/2)), gamma_mod_times_power=float(np.mean(np.abs(full/zr)*(ts/(2*math.pi))**b))))
    print('b=%g c=%g  <arg gamma ratio>/(pi b/2) = %.5f  <|gamma ratio|(t/2pi)^b> = %.6f' % (b, c, out['cases'][-1]['gamma_phase_over_pi_b_half'], out['cases'][-1]['gamma_mod_times_power']))
    for r_ in rows: print('   n=%2d delay %.4f  predicted %.5f  measured %.5f  (full S x (t/2pi)^b: %.5f)' % (r_['n'], r_['delay'], r_['predicted'], r_['measured'], r_['measured_full_S_times_power']))
    save['S_%g_%g' % (b, c)] = sp; save['A_%g_%g' % (b, c)] = spA
# time delay: tau_a(t) - smooth = -2 sum Lambda(n) n^{-1/2-a} cos(t log n): lines at prime powers only
for a in (0.25, 1.0):
    tau = []
    for t in ts:
        pass
        zz = acb(0.5+a, t)
        d = (acb(0.5+a+1e-9, t).zeta()-acb(0.5+a-1e-9, t).zeta())/acb(2e-9)
        tau.append(2*float((d/zz.zeta()).real.mid()))
    tau = np.array(tau); sp = np.abs(spec(tau)); rows = []
    for n in range(2, 17):
        i = int(round((math.log(n)-us[0])/0.0005)); rows.append(dict(n=n, predicted=mangoldt(n)*n**(-0.5-a), measured=float(sp[max(0, i-3):i+4].max())))
    out['cases'].append(dict(tau_a=a, rows=rows)); save['tau_%g' % a] = sp
    print('time delay a=%g: ' % a+' '.join('%d:%.4f/%.4f' % (r_['n'], r_['measured'], r_['predicted']) for r_ in rows))
json.dump(out, open(os.path.join(D, 'echo_%g.json' % T0), 'w'), indent=1); np.savez_compressed(os.path.join(D, 'echo_%g.npz' % T0), **save)
