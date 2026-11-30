#!/usr/bin/env python
"""Figures (plain SVG, no plotting library). Reads out/*.json, writes fig/*.svg"""
import os, sys, json, math, csv, glob
import numpy as np
from scipy import stats
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
os.makedirs(os.path.join(here, '..', '..', 'data', 's04_coupled', 'fig'), exist_ok=True)
COL = ['#1f4e79', '#b03a2e', '#1e8449', '#7d3c98', '#b9770e', '#555555']
def plot(fn, series, xlabel, ylabel, title, xr=None, yr=None, W=760, H=430, hlines=(), vlines=(), logx=False, leg=(12, 14)):
    import html
    xlabel, ylabel, title = html.escape(xlabel), html.escape(ylabel), html.escape(title)
    series = [tuple(s[:2]) + (html.escape(s[2]),) + tuple(s[3:]) for s in series]
    L, R, T, B = 70, 20, 40, 55
    xs = np.concatenate([np.asarray(s[0], float) for s in series]); ys = np.concatenate([np.asarray(s[1], float) for s in series])
    if logx: fx = np.log10
    else: fx = lambda v: v
    x0, x1 = xr if xr else (xs.min(), xs.max()); y0, y1 = yr if yr else (ys.min(), ys.max())
    X0, X1 = fx(x0), fx(x1)
    px = lambda x: L + (fx(x) - X0)/(X1 - X0)*(W - L - R); py = lambda y: H - B - (y - y0)/(y1 - y0)*(H - T - B)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Helvetica,Arial" font-size="12">' % (W, H),
         '<rect width="100%" height="100%" fill="white"/>', '<text x="%d" y="20" font-size="14">%s</text>' % (L, title),
         '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#333"/>' % (L, T, W-L-R, H-T-B)]
    for i in range(6):
        yv = y0 + (y1-y0)*i/5; o.append('<text x="%d" y="%.1f" text-anchor="end">%.3g</text><line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#ddd"/>' % (L-6, py(yv)+4, yv, L, W-R, py(yv), py(yv)))
        xv = 10**(X0 + (X1-X0)*i/5) if logx else x0 + (x1-x0)*i/5
        o.append('<text x="%.1f" y="%d" text-anchor="middle">%.4g</text>' % (px(xv), H-B+16, xv))
    for yv, lab in hlines: o.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#999" stroke-dasharray="4 3"/><text x="%d" y="%.1f" text-anchor="end" fill="#666">%s</text>' % (L, W-R, py(yv), py(yv), W-R-4, py(yv)-4, lab))
    for xv, lab in vlines: o.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="#999" stroke-dasharray="4 3"/><text x="%.1f" y="%d" fill="#666">%s</text>' % (px(xv), px(xv), T, H-B, px(xv)+3, T+12, lab))
    for k, s in enumerate(series):
        x, y, lab = s[0], s[1], s[2]; style = s[3] if len(s) > 3 else 'line'; c = COL[k % len(COL)]
        pts = [(px(a), py(min(max(b, y0), y1))) for a, b in zip(x, y) if x0 <= a <= x1 and np.isfinite(b)]
        if style == 'line': o.append('<polyline fill="none" stroke="%s" stroke-width="1.4" points="%s"/>' % (c, ' '.join('%.1f,%.1f' % p for p in pts)))
        else: o += ['<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s"/>' % (p[0], p[1], c) for p in pts]
        o.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="2"/><text x="%d" y="%d">%s</text>' % (L+leg[0], L+leg[0]+22, T+leg[1]+15*k, T+leg[1]+15*k, c, L+leg[0]+28, T+leg[1]+4+15*k, lab))
    o.append('<text x="%d" y="%d" text-anchor="middle">%s</text>' % ((L+W-R)//2, H-12, xlabel))
    o.append('<text transform="translate(16,%d) rotate(-90)" text-anchor="middle">%s</text>' % ((T+H-B)//2, ylabel)); o.append('</svg>')
    open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'fig', fn), 'w').write('\n'.join(o))
def ecdf(v): v = np.sort(v); return v, (np.arange(len(v)) + 0.5)/len(v)
# F1: CDF of normalised reduced widths
ser = []
for a, nm in [(0.25, '0.25'), (0.5, '0.5'), (1.0, '1.0')]:
    d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a%s_T0.json' % nm))); P = np.array(d['poles']); k = P[:, 0] > 3000
    x = P[k, 1]/(P[k, 1] + P[k, 2]); x /= x.mean(); ser.append((*ecdf(x), 'zeta m_a, a = %g, poles in [3000, 10000] (n = %d)' % (a, k.sum())))
rows = [r for r in csv.reader(l for l in open(os.path.join(here, '..', '..', 'data', 's05_nucleus', 'u238_resonances.csv')) if not l.startswith('#'))][1:]
R = np.array([[float(v) for v in r] for r in rows]); k = (R[:, 1] == 0) & (R[:, 0] > 0) & (R[:, 0] <= 2500); g = R[k, 7]/R[k, 7].mean()
ser.append((*ecdf(g), 'U-238 + n, s-wave, 0-2.5 keV, ENDF/B-VIII.0 (n = %d)' % k.sum()))
xx = np.linspace(0, 4, 400); ser.append((xx, stats.chi2.cdf(xx, 1), 'Porter-Thomas (chi-squared, 1 d.o.f.)'))
plot('fig1_width_cdf.svg', ser, 'reduced width / local mean', 'cumulative fraction', 'Reduced widths: zeta two-rail system and U-238', xr=(0, 4), yr=(0, 1), leg=(300, 230))
# F2: time delay for zeta
ser = []
for a, nm in [(0.25, '0.25'), (0.5, '0.5'), (1.0, '1.0')]:
    d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a%s_T0.json' % nm))); G = np.array(d['grid_sample']); k = G[:, 0] <= 60
    ser.append((G[k, 0], 2*(G[k, 1] + G[k, 2]), 'tau_a(t) = 2 Re xi\'/xi(1/2+a+it), a = %g' % a))
plot('fig2_time_delay_zeta.svg', ser, 't', 'time delay tau_a(t)', 'Wigner-Smith time delay of S_a for zeta: sum of Lorentzians of width 2a at the zeros', yr=(0, 9), hlines=[(0, '')])
# F3: DH time delay near its first off-line zero
from cslib import *
X = lambda z: Xom(z, math.pi/4); ts = np.arange(84.5, 87.0, 0.01); ser = []
for a in [0.2, 0.3, 0.32, 0.4]:
    ser.append((ts, [2*float((-(dX(X, acb(float(t), a), 1e-12)/X(acb(float(t), a))).imag)) for t in ts], 'a = %g' % a))
plot('fig3_time_delay_DH.svg', ser, 't', 'time delay tau_a(t)', 'Davenport-Heilbronn: time delay near the zero at gamma = 85.6993, b = 0.30852', yr=(-40, 40), hlines=[(0, 'tau = 0')], vlines=[(85.69934849, 'gamma')])
# F4: pencil
d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'pencil.json'))); tab = np.array(d['table']); Ts = d['Ts']; n = len(Ts); ser = []
i0 = int(np.argmin(abs(tab[:, 0]))); 
for T in [1000, 5000]:
    j = Ts.index(T); Nref = 0.5*(tab[i0, 1+j] + tab[-1, 1+j]); ser.append((tab[:, 0], (Nref - tab[:, 1+j])/Nref, 'fraction of zeros off the real axis, 0 < Re z < %d' % T))
plot('fig4_pencil_fraction.svg', ser, 'mixing angle omega (0: L(chi); pi/2: L(chibar); pi/4: Davenport-Heilbronn; -pi/4: odd combination)', 'off-axis fraction', 'Pencil cos(omega) Z(z) + sin(omega) Z(-z), characters mod 5', yr=(0, 0.45), vlines=[(math.pi/4, 'DH'), (0, 'L(chi)'), (-math.pi/4, 'odd')])
oa = d['offaxis']; pts = sorted((v['omega'], v['max_b']) for v in oa.values() if v['omega'] >= 0)
plot('fig5_pencil_thickness.svg', [([p[0] for p in pts], [p[1] for p in pts], 'max |Im z| over off-axis zeros with 0 < Re z < 1000 located from real-axis extrema', 'pts')], 'mixing angle omega', 'passivity threshold a_crit(omega; T=1000)', 'Thickness needed for passivity along the pencil (omega between the two L-functions)', xr=(0, math.pi/2), yr=(0, 0.45), vlines=[(math.pi/4, 'DH')])
# F6: lambda window
d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'lambda.json'))); aa = sorted(float(k) for k in d)
plot('fig6_lambda_window.svg', [(aa, [d[str(a)]['lam_plus'] for a in aa], 'lambda_plus(a)', 'pts'), (aa, [d[str(a)]['lam_minus'] for a in aa], 'lambda_minus(a)', 'pts')], 'thickness a', 'lambda', 'Window of lambda with arch + lambda*fin >= 0 on 0 <= t <= 3000', yr=(0.8, 3.8), hlines=[(1, 'lambda = 1 (xi)')], logx=True, xr=(0.04, 2.5))
print('figs written', os.listdir(os.path.join(here, '..', '..', 'data', 's04_coupled', 'fig')))
