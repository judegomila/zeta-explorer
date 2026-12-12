"""Schwarzschild greybody factors from the Regge-Wheeler equation (M = 1), absorption cross-section and Hawking power.
psi'' + (om^2 - V) psi = 0 in the tortoise coordinate x = r + 2 ln(r/2 - 1),  V = (1-2/r)(l(l+1)/r^2 + 2(1-s^2)/r^3).
Usage: greybody.py 0|1|2 (one spin, writes greybody_s*.json), then greybody.py post   -> data/sec_q_absorber/greybody.json"""
import os, sys, json, math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import lambertw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_q_absorber'); os.makedirs(D, exist_ok=True)
def r_of_x(x):
    if x < -30: return 2*(1+math.exp(x/2-1))
    if x < 500: return 2*(1+lambertw(math.exp(x/2-1)).real)
    r = x
    for _ in range(80): r = x-2*math.log(r/2-1)
    return r
def V(x, l, s):
    r = r_of_x(x); return (1-2/r)*(l*(l+1)/r**2+2*(1-s*s)/r**3) if x > -30 else math.exp(x/2-1)/(1+math.exp(x/2-1))*(l*(l+1)/r**2+2*(1-s*s)/r**3)
def grey(args):
    om, l, s = args
    x0 = -80.0 if om > 0.03 else -120.0; x1 = max(1500.0, 1500.0/om)
    rhs = lambda x, y: [y[1], -(om*om-V(x, l, s))*y[0]]
    y0 = np.array([np.exp(-1j*om*x0), -1j*om*np.exp(-1j*om*x0)], dtype=complex)   # purely ingoing at the horizon, unit amplitude
    sol = solve_ivp(rhs, [x0, x1], y0, rtol=1e-11, atol=1e-14, method='DOP853')
    psi, dpsi = sol.y[0, -1], sol.y[1, -1]
    # far field: outgoing/ingoing solutions with the first centrifugal correction, f_pm = e^{+-i om x}(1 +- i l(l+1)/(2 om r))
    r = r_of_x(x1); lam = l*(l+1)/(2*om*r)
    fp = np.exp(1j*om*x1)*(1+1j*lam); dfp = 1j*om*fp+np.exp(1j*om*x1)*(-1j*lam/r)*(1-2/r)
    fm = np.conj(fp); dfm = np.conj(dfp)
    det = fp*dfm-fm*dfp
    Aout = (psi*dfm-fm*dpsi)/det; Ain = (fp*dpsi-psi*dfp)/det
    T = 1/abs(Ain)**2; Rf = abs(Aout/Ain)**2
    return om, l, s, T, Rf
LMAX = 8
oms = np.concatenate([[0.005, 0.01, 0.02, 0.03, 0.04], np.arange(0.05, 1.6001, 0.025)])
if __name__ == '__main__':
    if sys.argv[1] != 'post':
        s = int(sys.argv[1]); tab = {}
        for l in range(s, LMAX+1):
            tab['%d,%d' % (s, l)] = [(lambda r: (r[0], r[3], r[4]))(grey((float(om), l, s))) for om in oms if om > 0.035*l-0.08]
            print('done', s, l, flush=True)
        json.dump(tab, open(os.path.join(D, 'greybody_s%d.json' % s), 'w')); sys.exit()
    tab = {}
    for s in (0, 1, 2): tab.update(json.load(open(os.path.join(D, 'greybody_s%d.json' % s))))
    res = [(x[0], 0, 0, x[1], x[2]) for v in tab.values() for x in v]
    out = dict(table=tab)
    G = lambda s, l, om: float(np.interp(om, [x[0] for x in tab['%d,%d' % (s, l)]], [x[1] for x in tab['%d,%d' % (s, l)]], left=0.0)) if om > 0.035*l-0.08 else 0.0
    out['flux_check_max_T_plus_R_minus_1'] = max(abs(T+Rf-1) for _, _, _, T, Rf in res)
    for s, l in [(0, 0), (0, 1), (1, 1), (2, 2)]:
        print('s=%d l=%d' % (s, l), ' '.join('%g:%.6g' % (om, G(s, l, om)) for om in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.6, 1.0]))
    print('low-frequency check s=0 l=0: T/(16 om^2) =', [(om, G(0, 0, om)/(16*om*om)) for om in (0.005, 0.01, 0.02)])
    # absorption cross-section of the scalar: sigma = (pi/om^2) sum (2l+1) Gamma_l
    sig = [(float(om), math.pi/om**2*sum((2*l+1)*G(0, l, om) for l in range(0, LMAX+1))) for om in oms]
    out['sigma_scalar'] = sig
    print('sigma/(16 pi) at low om:', [(om, sg/(16*math.pi)) for om, sg in sig[:4]])
    print('sigma/(27 pi) :', [(round(om, 3), round(sg/(27*math.pi), 4)) for om, sg in sig if 0.6 < om < 1.62 and abs(om*8 % 1) < 1e-6])
    # Sanchez: sigma ~ 27 pi [1 - 8 pi e^{-pi} sinc(2 pi sqrt(27) om)], sinc(x)=sin(x)/x
    out['sigma_sanchez'] = [(om, 27*math.pi*(1-8*math.pi*math.exp(-math.pi)*math.sin(2*math.pi*math.sqrt(27)*om)/(2*math.pi*math.sqrt(27)*om))) for om, _ in sig]
    # Hawking power P = sum_l (2l+1) g_s/(2 pi) int Gamma_l om/(e^{8 pi om}-1) d om , units hbar c^6/(G^2 M^2); g_s = 1, 2, 2 polarisations
    fine = np.arange(0.0025, 2.0, 0.0025); powers = {}
    for s, gs in ((0, 1), (1, 2), (2, 2)):
        per_l = []
        for l in range(s, LMAX+1):
            xs = np.array([x[0] for x in tab['%d,%d' % (s, l)]]); Ts = np.array([x[1] for x in tab['%d,%d' % (s, l)]])
            # interpolate log T (smooth) ; below the table extrapolate with the power law om^(2l+2)
            from scipy.interpolate import PchipInterpolator
            lt = PchipInterpolator(np.log(xs), np.log(np.maximum(Ts, 1e-300)))(np.log(np.clip(fine, xs[0], xs[-1]))); lt[fine > xs[-1]] = 0.0
            lowm = fine < xs[0]; lt[lowm] = math.log(max(Ts[0], 1e-300))+(2*l+2)*(np.log(fine[lowm])-math.log(xs[0]))
            f = np.exp(lt)*fine/np.expm1(8*math.pi*fine); per_l.append(float((2*l+1)*gs/(2*math.pi)*np.sum(f)*0.0025))
        powers[s] = dict(total=sum(per_l), per_l=per_l); print('Hawking power spin %d: %.4e  (per l: %s)' % (s, sum(per_l), ' '.join('%.3e' % x for x in per_l[:4])))
    sz = dict(sig); sn = dict(out['sigma_sanchez']); out['sanchez_max_rel_dev_above_0.5'] = max(abs(sz[o]/sn[o]-1) for o in sz if o > 0.5); print('max |sigma/Sanchez - 1| for M om > 0.5:', out['sanchez_max_rel_dev_above_0.5'])
    out['powers'] = powers; out['blackbody_1d_channel'] = math.pi/12/(8*math.pi)**2
    json.dump(out, open(os.path.join(D, 'greybody.json'), 'w'), indent=1)
