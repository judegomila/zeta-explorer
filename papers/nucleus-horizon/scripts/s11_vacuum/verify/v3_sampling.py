"""V3. de Branges sampling on one rail (THEORY P3) at new parameters and with a different test vector.
F = Xi (the a = 0 function) lies in B(E_a) for a > 1.  Claim (de Branges Thm 22, needs Hermite-Biehler):
  int_R |Xi/E_a|^2 dt = sum_{A_a(t_n)=0} pi Xi(t_n)^2/(|E_a(t_n)|^2 phi_a'(t_n)) = same sum over zeros of B_a (incl. 0).
Truncation at T: relative size (T/2pi)^(1-a). Usage: v3_sampling.py a T"""
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', '..', 'data')
def _P(p, _m=[('../out/', 's11_vacuum/out'), ('../zeros_hp_', 's11_vacuum/zeros_hp_'), ('out/', 's11_vacuum/verify/out'), ('', 's11_vacuum/verify')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys, json
from vfy import *
ctx.prec = 330
a = arb(sys.argv[1]); T = int(sys.argv[2])
PI = arb.pi()
def phase(t):
    s = acb(half()+a, t)
    return (s.log() + (s-1).log() + (s/2).lgamma() - (s/2)*PI.log() + s.zeta().log()).imag
def phip(t):
    return xi_and_logder(acb(half()+a, t))[1].real
def term(t):
    x, ld = xi_and_logder(acb(half()+a, t))
    F = xi(acb(half(), t)).real
    return PI*F*F/((x.real**2 + x.imag**2)*ld.real)
# quadrature
def f(t):
    x = xi(acb(half()+a, t)); F = xi(acb(half(), t)).real
    return [F*F/(x.real**2 + x.imag**2)]
quad = 2*integrate(f, 0, T, 1)[0]
last = f(arb(T))[0]
# zeros: phase = k pi/2, k = 1, 2, ...; odd k: zeros of A; even k: zeros of B
sumA = arb(0); sumB = term(arb(0)); nA = nB = 0
t = arb(0); k = 1; lastA = lastB = None
while True:
    target = PI*k/2
    t = (t + (PI/2)/phip(t)).mid()
    for it in range(60):
        d = ((phase(t) - target)/phip(t)).mid()
        t = (t - d).mid()
        if abs(fl(d)) < 1e-85: break
    if fl(t) > T: break
    v = term(t)
    if k % 2: sumA += 2*v; nA += 1; lastA = v
    else: sumB += 2*v; nB += 1; lastB = v
    k += 1
out = dict(a=sys.argv[1], T=T, quad=S(quad, 45), sumA=S(sumA, 45), sumB=S(sumB, 45), nA=nA, nB=nB,
           relA=S((sumA-quad)/quad, 5), relB=S((sumB-quad)/quad, 5), relAB=S((sumA-sumB)/quad, 5),
           last_integrand_rel=S(last/quad, 5), lastA_rel=S(lastA/quad, 5), lastB_rel=S(lastB/quad, 5), t_last=S(t, 20))
print(json.dumps(out, indent=1))
json.dump(out, open(_P(f'out/v3_a{sys.argv[1]}_T{T}.json'), 'w'), indent=1)
