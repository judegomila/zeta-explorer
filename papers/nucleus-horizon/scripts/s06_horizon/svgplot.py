# Minimal SVG line/scatter plot writer (matplotlib is not installed in the project environment).
import math
COL = ['#1f4e79', '#b03a2e', '#2e7d32', '#7b3f9e', '#b8860b', '#444444']
def _ticks(lo, hi, n=6):
    span = hi - lo; raw = span/n; mag = 10**math.floor(math.log10(raw)); 
    for m in (1, 2, 5, 10):
        if raw <= m*mag: step = m*mag; break
    t = math.ceil(lo/step)*step; out = []
    while t <= hi + 1e-9*span: out.append(round(t, 12)); t += step
    return out
def plot(fn, series, xlabel='', ylabel='', title='', xlim=None, ylim=None, W=860, H=480, hlines=()):
    # series: list of dict(x=, y=, label=, kind='line'|'points'|'steps', dash=bool)
    xs = [v for s in series for v in s['x']]; ys = [v for s in series for v in s['y']]
    x0, x1 = xlim if xlim else (min(xs), max(xs)); y0, y1 = ylim if ylim else (min(ys), max(ys))
    L, R, T, B = 70, 20, 34, 52
    X = lambda x: L + (x - x0)/(x1 - x0)*(W - L - R); Y = lambda y: H - B - (y - y0)/(y1 - y0)*(H - T - B)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Helvetica,Arial,sans-serif" font-size="12">' % (W, H),
         '<rect width="100%" height="100%" fill="white"/>', '<clipPath id="c"><rect x="%d" y="%d" width="%d" height="%d"/></clipPath>' % (L, T, W-L-R, H-T-B)]
    for t in _ticks(x0, x1):
        o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#ddd"/><text x="%.1f" y="%d" text-anchor="middle">%g</text>' % (X(t), T, X(t), H-B, X(t), H-B+16, t))
    for t in _ticks(y0, y1):
        o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ddd"/><text x="%d" y="%.1f" text-anchor="end">%g</text>' % (L, Y(t), W-R, Y(t), L-6, Y(t)+4, t))
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#333"/>' % (L, T, W-L-R, H-T-B))
    for yv, lab in hlines:
        o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#888" stroke-dasharray="2,3"/><text x="%d" y="%.1f" text-anchor="end" fill="#555">%s</text>' % (L, Y(yv), W-R, Y(yv), W-R-4, Y(yv)-4, lab))
    for i, s in enumerate(series):
        col = s.get('color', COL[i % len(COL)])
        if s.get('kind', 'line') == 'points':
            for x, y in zip(s['x'], s['y']):
                if x0 <= x <= x1 and y0 <= y <= y1:
                    o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%.2f" stroke="%s"/>' % (X(x), Y(y), s.get('r', 3), col if s.get('fill', True) else 'none', 0.8, col))
        else:
            pts = ' '.join('%.1f,%.1f' % (X(x), Y(min(max(y, y0 - (y1-y0)), y1 + (y1-y0)))) for x, y in zip(s['x'], s['y']))
            o.append('<polyline clip-path="url(#c)" points="%s" fill="none" stroke="%s" stroke-width="1.4"%s/>' % (pts, col, ' stroke-dasharray="6,4"' if s.get('dash') else ''))
        o.append('<rect x="%d" y="%d" width="14" height="3" fill="%s"/><text x="%d" y="%d">%s</text>' % (L + 10, T + 12 + 16*i, col, L + 30, T + 17 + 16*i, s.get('label', '')))
    o.append('<text x="%d" y="%d" text-anchor="middle">%s</text>' % ((L + W - R)//2, H - 12, xlabel))
    o.append('<text transform="translate(16,%d) rotate(-90)" text-anchor="middle">%s</text>' % ((T + H - B)//2, ylabel))
    o.append('<text x="%d" y="18" text-anchor="middle" font-size="13" font-weight="bold">%s</text>' % ((L + W - R)//2, title))
    o.append('</svg>'); open(fn, 'w').write('\n'.join(o))
