"""Finite-height variance formula applied to the windows of the earlier tables of the paper.

Usage:  python finite_height_tables.py
Reads   data/s15_limiting/delay_1e4.json, delay_1e6.json   (windows [10^4,10^4+400], [10^6,10^6+200])
        data/s13_heavy/timedelay_stats.json                (windows at 10^2 .. 10^12)
        data/sec_o_syk_open/zeta_side.json                 (windows of the open-channel section, seven overlaps each)
Writes  data/sec_p_real_data/finite_height_tables.json and prints the replaced table columns.

For each window:  new = 4V(a) + 2 <(t/2pi)^(-2a)> zeta(1-2a) zeta(1+2a) A(2a)   (window average of the power),
                  old = the stored "truncated" value (prime sum cut at t/2pi plus (L/a)(t/2pi)^(-2a), at the midpoint),
                  smooth form of old = 4V(a) - <(t/2pi)^(-2a)>/(2a^2).
The expression is stated by Conrey and Snaith for 1/log T << a < 1/4; rows with a >= 1/4 use it outside that range.
Nothing here tests the Riemann Hypothesis.
"""
import os, json, math
import numpy as np, mpmath as mp
from variance_zeros import fourV, PR

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')

def coef_any(a):
    """2 zeta(1-2a) zeta(1+2a) A(2a); at a = 1/2 this is -1 (zeta(0) = -1/2, A(1) = 1/zeta(2))"""
    e = 2 * a
    A = float(np.exp(np.sum(np.log1p(-(1 - PR ** -e) ** 2 / (PR - 1) ** 2))))
    return 2 * float(mp.zeta(1 - e) * mp.zeta(1 + e)) * A

def mean_pow(a, lo, hi):
    x, w = np.polynomial.legendre.leggauss(60)
    t = lo + (hi - lo) * (x + 1) / 2
    return float(np.sum(w * (t / (2 * math.pi)) ** (-2 * a)) / 2)

cache = {}
def new_var(a, lo, hi):
    if a not in cache: cache[a] = (fourV(a)[0], coef_any(a))
    V4, c = cache[a]; ex = mean_pow(a, lo, hi)
    return V4, c, ex, V4 + c * ex, V4 - ex / (2 * a * a)

out = dict(limiting=[], heavy=[], syk_open=[])
print('Table of Section "limiting temperature" (variance in short windows)')
print('%8s %5s %10s %10s %10s %10s %10s' % ('t0', 'a', 'measured', '4V', 'old', 'new', 'sine'))
for f in ('delay_1e4.json', 'delay_1e6.json'):
    rows = json.load(open(os.path.join(DATA, 's15_limiting', f)))
    for r in sorted(rows, key=lambda r: -r['a']):
        a, lo, hi = r['a'], r['t0'], r['t0'] + r['W']
        V4, c, ex, new, old_s = new_var(a, lo, hi)
        q = dict(t0=lo, W=r['W'], a=a, measured=r['var tau'], fourV=V4, coefficient=c, mean_power=ex, old_truncated=r['truncated form'],
                 old_smooth_form=old_s, new=new, sine_kernel=r['sine-kernel (1-e^-2aL)/(2a^2)'])
        out['limiting'].append(q)
        print('%8g %5g %10.4f %10.4f %10.4f %10.4f %10.4f' % (lo, a, q['measured'], V4, q['old_truncated'], new, q['sine_kernel']))
print('Table of Section "heavy nuclei" (sd/mean)')
print('%8s %5s %6s %9s %9s %9s %9s' % ('t0', 'W', 'a', 'sd/mean', '2sqrtV/m', 'old', 'new'))
st = json.load(open(os.path.join(DATA, 's13_heavy', 'timedelay_stats.json')))
for r in st['windows']:
    a, lo, hi = r['a'], r['t0'], r['t0'] + r['W']
    V4, c, ex, new, old_s = new_var(a, lo, hi)
    q = dict(t0=lo, W=r['W'], a=a, mean=r['mean_tau'], rel_measured=r['rel_fluct'], rel_4V=r['pred_rel'], rel_old=r['pred_rel_truncated'],
             rel_new=math.sqrt(new) / r['mean_tau'], var_measured=r['var_measured'], var_new=new, coefficient=c, mean_power=ex)
    out['heavy'].append(q)
    print('%8g %5g %6g %9.4f %9.4f %9.4f %9.4f' % (lo, r['W'], a, q['rel_measured'], q['rel_4V'], q['rel_old'], q['rel_new']))
print('Windows of the open-channel section (variance of tau_a; se = stored standard error)')
print('%8s %6s %8s %10s %9s %10s %10s %10s %10s' % ('t0', 'kappa', 'a', 'measured', 'se', '4V', 'old', 'new', 'sine'))
for r in json.load(open(os.path.join(DATA, 'sec_o_syk_open', 'zeta_side.json')))['rows']:
    a, lo, hi, L = r['a'], r['t0'], r['t0'] + r['W'], r['L']
    V4, c, ex, new, old_s = new_var(a, lo, hi)
    x, w = np.polynomial.legendre.leggauss(60); t = lo + (hi - lo) * (x + 1) / 2
    L2 = float(np.sum(w * np.log(t / (2 * math.pi)) ** 2) / 2)
    meas = r['relvar_tau'] * r['mean_tau_over_L'] ** 2 * L * L          # stored: variance over squared mean
    q = dict(t0=lo, W=r['W'], kappa=r['kappa'], a=a, measured=meas, se=r['relvar_tau_se'] * L * L, fourV=V4, old_smooth_form=old_s, new=new,
             sine_kernel=r['gue_picket'] * L * L, new_rel=new / meas - 1, old_rel=old_s / meas - 1)
    out['syk_open'].append(q)
    print('%8g %6g %8.5f %10.4f %9.4f %10.4f %10.4f %10.4f %10.4f   new %+.2e old %+.2e' % (lo, r['kappa'], a, meas, q['se'], V4, old_s, new, q['sine_kernel'], q['new_rel'], q['old_rel']))
os.makedirs(os.path.join(DATA, 'sec_p_real_data'), exist_ok=True)
json.dump(out, open(os.path.join(DATA, 'sec_p_real_data', 'finite_height_tables.json'), 'w'), indent=1)
