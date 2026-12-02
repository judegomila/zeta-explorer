# Q5: Schwarzschild quasinormal modes (Leaver continued fraction, units 2M=1 converted to M=1) against
# the pole pattern of the two-rail S-matrix S_a (poles at gamma_n - i a).
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_n_hawking'); _os.makedirs(_DATA, exist_ok=True)
import cmath, math, json, numpy as np
def coeffs(n, rho, l, eps):
    al = n*n+(2*rho+2)*n+2*rho+1
    be = -(2*n*n+(8*rho+2)*n+8*rho*rho+4*rho+l*(l+1)-eps)
    ga = n*n+4*rho*n+4*rho*rho-eps-1
    return al, be, ga
def F(om, l, eps, ninv, N=4000):
    rho = -1j*om
    # tail from depth N down to ninv+1
    x = 0j
    for n in range(N, ninv, -1):
        al, be, ga = coeffs(n, rho, l, eps); alm, _, _ = coeffs(n-1, rho, l, eps)
        x = alm*ga/(be-x)          # x_n = alpha_{n-1} gamma_n/(beta_n - x_{n+1})
    # head: beta_n - alpha_{n-1}gamma_n/(beta_{n-1} - ...)
    y = 0j
    for n in range(0, ninv):
        al, be, ga = coeffs(n, rho, l, eps); _, _, gan = coeffs(n+1, rho, l, eps)
        y = al*gan/(be-y)
    _, be, _ = coeffs(ninv, rho, l, eps)
    return be-y-x
def root(om0, l, eps, ninv, N=4000):
    a, b = om0, om0*(1+1e-4)+1e-5j
    fa, fb = F(a, l, eps, ninv, N), F(b, l, eps, ninv, N)
    for it in range(80):
        if fb == fa: break
        c = b-fb*(b-a)/(fb-fa); a, fa = b, fb; b = c; fb = F(b, l, eps, ninv, N)
        if abs(b-a) < 1e-13*max(1, abs(b)): break
    return b
out = {}
# (A) overtones l=2 gravitational (eps=3). Seeds: Leaver 1985 Table 1 (2M=1), from memory, refined here.
seeds = [0.747343-0.177925j, 0.693422-0.547830j, 0.602107-0.956554j, 0.503010-1.410296j, 0.415029-1.893690j,
         0.338599-2.391216j, 0.266505-2.895822j, 0.185617-3.407676j, None, 0.126527-4.605289j, 0.153107-5.121653j,
         0.165196-5.630885j]
ov = []
for n, s in enumerate(seeds):
    if s is None: ov.append(None); continue
    w = root(s, 2, 3, n, N=20000)
    ok = abs(w-s) < 5e-3
    ov.append((w.real/2, w.imag/2, ok))   # convert 2M=1 -> M=1: M omega = omega/2
    print('l=2 n=%d  M omega = %.6f %+.6f i   seed dev %.1e' % (n, w.real/2, w.imag/2, abs(w-s)), flush=True)
out['l2_overtones_Momega'] = ov
asym_re = math.log(3)/(8*math.pi)
print('asymptotic (Motl): M omega_n -> %.7f - i (n+1/2)/4' % asym_re)
# (B) fundamental n=0 for l=2..40: eikonal test  M omega ~ (l+1/2)/(3 sqrt 3) - i/(6 sqrt 3)
Om = 1/(3*math.sqrt(3)); fam = []
w = seeds[0]; prev = None
for l in range(2, 41):
    guess = w if l == 2 else w+(2*Om if prev is None else (w-prev))
    prev = w; w = root(guess, l, 3, 0, N=3000)
    fam.append((l, w.real/2, w.imag/2))
for l, re, im in fam:
    if l in (2, 3, 4, 5, 10, 20, 40): print('n=0 l=%d  M omega = %.6f %+.6f i ; eikonal %.6f %+.6f i ; Gamma/D = %.4f' % (l, re, im, Om*(l+.5), -Om/2, 2*abs(im)/Om))
out['n0_family'] = fam
re = np.array([f[1] for f in fam]); im = np.array([f[2] for f in fam])
dre = np.diff(re)
out['n0_family_stats'] = dict(spacing_mean_l20_40=float(dre[18:].mean()), Omega_c=Om, im_mean_l20_40=float(im[18:].mean()), half_lambda=-Om/2,
                              GammaOverD_l40=float(2*abs(im[-1])/dre[-1]))
print(out['n0_family_stats'])
# (C) orientation statistic. For a set of poles z_k: R = std(Im z)/std(Re z).  right-side-up (model): R -> 0.
zz = [complex(o[0], o[1]) for o in ov if o]
R_tower = np.std([z.imag for z in zz])/np.std([z.real for z in zz])
R_fam = np.std(im)/np.std(re)
print('orientation R = std(Im)/std(Re):  l=2 overtone tower %.2f ; n=0 l-family %.4f ; model poles gamma_n - i a: 0 exactly (under RH)' % (R_tower, R_fam))
out['orientation'] = dict(R_tower=float(R_tower), R_family=float(R_fam), R_model=0.0)
# asymptotic tower n -> infinity: Re fixed, Im spaced: R -> infinity. Rotated by 90 deg (z -> i z):
#   'levels' at (n+1/2)/4, common half-width ln3/(8 pi):  Gamma/D = 2*ln3/(8pi) / (1/4) = ln3/pi
print('rotated tower: Gamma/D = ln3/pi = %.5f ; spacing ratio <r> = 1 (picket fence) vs GUE 0.5996, GOE 0.5307' % (math.log(3)/math.pi))
# model: Gamma/D = (a/pi) log(t/2pi). a needed to reproduce ln3/pi at height t; and for eikonal Gamma/D=1
rows = []
for t in [14.13, 1e2, 1e4, 1e6, 1e12]:
    L = math.log(t/(2*math.pi)); rows.append((t, math.log(3)/L, math.pi/L))
    print('t=%g : a for Gamma/D=ln3/pi : %.4f ; a for Gamma/D=1 : %.4f' % rows[-1])
out['a_needed'] = rows
json.dump(out, open(_os.path.join(_DATA, 'q5_qnm.json'), 'w'), indent=1)
