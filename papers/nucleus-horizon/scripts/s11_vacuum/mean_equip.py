"""D_a(T) = int_0^T (A_a^2 - B_a^2)/|E_a|^2 dt = int_0^T cos(2 phi_a) dt = Re int_0^T S_a(t) dt,
against the stationary-phase prediction 2 pi cos(pi a/2) sum_{m <= T/2pi} m^(-a) (+ bounded).  python-flint, 80 bits, Simpson step 0.005."""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math, sys
from flint import acb, arb, ctx
ctx.prec = 80
PI = arb.pi()
def e2iphi(t, a):
    s = acb(0.5 + a, t if t > 0 else 1e-12)
    x = s*(s-1)/2*(-(s/2)*PI.log()).exp()*(s/2).gamma()*s.zeta()
    r = x/x.conjugate()
    return float(r.real), float(r.imag)
out = {}
step = 0.005
for a in [float(x) for x in sys.argv[1:]]:
    Tmax = 2*math.pi*200.5
    n = int(Tmax/step); n += n % 2
    hstep = Tmax/n
    vals = [e2iphi(i*hstep, a) for i in range(n+1)]
    # cumulative Simpson at even indices
    cr = 0.0; ci = 0.0; rows = []
    marks = {int(round(2*math.pi*(k+0.5)/hstep/2))*2: k for k in [1, 2, 5, 10, 20, 50, 100, 150, 200]}
    for i in range(0, n, 2):
        cr += hstep/3*(vals[i][0] + 4*vals[i+1][0] + vals[i+2][0]); ci += hstep/3*(vals[i][1] + 4*vals[i+1][1] + vals[i+2][1])
        if i+2 in marks:
            k = marks[i+2]; T = (i+2)*hstep
            ps = sum(m**(-a) for m in range(1, k+1))
            rows.append(dict(k=k, T=T, D_re=cr, D_im=ci, pred_re=2*math.pi*math.cos(math.pi*a/2)*ps, pred_im=2*math.pi*math.sin(math.pi*a/2)*ps,
                             mean_excess=cr/T, share_A=0.5 + cr/(2*T)))
    out['a=%g' % a] = rows
    for r in rows: print(a, {k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()})
    sys.stdout.flush()
json.dump(out, open(_P('out/mean_equip_%s.json' % "_".join(sys.argv[1:]) + ''), 'w'), indent=1)
