# Numerical checks for STRINGS.md. mpmath, 40 digits. Run: python strings_checks.py
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('', 's17_strings')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import json, math
from fractions import Fraction
from mpmath import mp, mpf, mpc, pi, exp, log, sqrt, gamma, zeta, quad, nsum, inf, cos, sin, bernoulli, jtheta, fabs, loggamma, euler, catalan, floor
mp.dps = 40
out = {}

# ---------- C1: vacuum energy, Euler-Maclaurin, sawtooth ----------
c1 = {}
c1['zeta(-1)+1/12'] = float(zeta(-1) + mpf(1)/12)
c1['hurwitz(-1,1/2)-1/24'] = float(zeta(-1, mpf(1)/2) - mpf(1)/24)
# cutoff independence: sum_{n>=1} n f(eps n) = C_f/eps^2 - 1/12 + O(eps^2), C_f = int_0^inf x f(x) dx
cut = {'exp': (lambda x: exp(-x), mpf(1)), 'gauss': (lambda x: exp(-x*x), mpf(1)/2),
       'lorentz4': (lambda x: 1/(1+x**4), pi/4)}
for name, (f, C) in cut.items():
    rows = []
    for eps in [mpf(1)/10, mpf(1)/100]:
        if name == 'lorentz4':
            S = nsum(lambda n: n*f(eps*n) - (0 if n == 0 else 0), [1, inf]) if False else None
            # 1/(1+x^4) decays like n^-3 after the factor n: use Euler-Maclaurin via mpmath sumem
            from mpmath import sumem
            S = sumem(lambda n: n*f(eps*n), [1, inf])
        else:
            S = nsum(lambda n: n*f(eps*n), [1, inf])
        Sh = None
        if name != 'lorentz4':
            Sh = nsum(lambda n: (n+mpf(1)/2)*f(eps*(n+mpf(1)/2)), [0, inf])
        rows.append({'eps': float(eps), 'int_ladder_finite_part': float(S - C/eps**2),
                     'half_int_ladder_finite_part': None if Sh is None else float(Sh - C/eps**2)})
    c1['cutoff_'+name] = rows
# sawtooth forms:  zeta(s) = 1/(s-1) + 1/2 - s int_1^inf ({x}-1/2) x^(-s-1) dx     (Re s > -1)
#                 zeta(s) = 1/(s-1) + 1/2 + s/12 - s(s+1)/2 int_1^inf B2({x}) x^(-s-2) dx   (Re s > -2)
def saw_int(s, N=4000):
    # exact per-cell integrals of ({x}-1/2) x^(-s-1) on [n,n+1], tail by Euler-Maclaurin estimate ignored (report N)
    tot = mpf(0)
    for n in range(1, N):
        a, b = mpf(n), mpf(n+1)
        # int (x - n - 1/2) x^(-s-1) dx
        I1 = (b**(1-s) - a**(1-s))/(1-s)
        I0 = (b**(-s) - a**(-s))/(-s)
        tot += I1 - (n + mpf(1)/2)*I0
    return tot
def b2_int(s, N=4000):
    tot = mpf(0)
    for n in range(1, N):
        a, b = mpf(n), mpf(n+1)
        # B2(x-n) = (x-n)^2 - (x-n) + 1/6 = x^2 - (2n+1) x + n^2 + n + 1/6 ; times x^(-s-2)
        def P(k):  # int x^(k-s-2)
            e = k - s - 1
            return (log(b) - log(a)) if e == 0 else (b**e - a**e)/e
        tot += P(2) - (2*n+1)*P(1) + (n*n + n + mpf(1)/6)*P(0)
    return tot
s = mpf(-1)/2
c1['sawtooth_B1_form_at_s=-1/2_minus_zeta'] = float(1/(s-1) + mpf(1)/2 - s*saw_int(s) - zeta(s))
for s in [mpf(-1)/2, mpf(-1), mpf(-3)/2]:
    val = 1/(s-1) + mpf(1)/2 + s/12 - s*(s+1)/2*b2_int(s)
    c1['sawtooth_B2_form_at_s=%s_minus_zeta' % float(s)] = float(val - zeta(s))
c1['B2_int_at_s=-1 (finite, multiplied by s(s+1)=0)'] = float(b2_int(mpf(-1)))
# Fourier series of the periodised B2: B2({x}) = (1/pi^2) sum cos(2 pi k x)/k^2 ; at x=0: 1/6 = zeta(2)/pi^2
c1['B2(0)-zeta(2)/pi^2'] = float(mpf(1)/6 - zeta(2)/pi**2)
out['C1_vacuum'] = c1

# ---------- C2: critical dimension arithmetic ----------
c2 = {}
D = 26; c2['bosonic a=(D-2)/24 at D=26'] = str(Fraction(D-2, 24))
D = 10
c2['NS a=(D-2)(1/24+1/48) at D=10'] = str(Fraction(D-2, 1)*(Fraction(1, 24)+Fraction(1, 48)))
c2['R  a=(D-2)(1/24-1/24) at D=10'] = str(Fraction(D-2, 1)*(Fraction(1, 24)-Fraction(1, 24)))
c2['fermion NS zero point -(1/2) zeta_H(-1,1/2)'] = float(-zeta(-1, mpf(1)/2)/2)
c2['fermion R zero point -(1/2) zeta(-1)'] = float(-zeta(-1)/2)
out['C2_dimension'] = c2

# ---------- C3: compact boson, T-duality, modular S, theta, eta ----------
c3 = {}
def eta(tau, N=200):
    q = exp(2j*pi*tau)
    r = exp(2j*pi*tau/24)
    for n in range(1, N):
        r *= (1 - q**n)
    return r
def Zcirc(tau, x, L=40):  # x = R^2/alpha'
    q = exp(2j*pi*tau); qb = q.conjugate()
    tot = mpc(0)
    for n in range(-L, L+1):
        for w in range(-L, L+1):
            pL2 = (n/sqrt(x) + w*sqrt(x))**2/4   # alpha' p_L^2/4
            pR2 = (n/sqrt(x) - w*sqrt(x))**2/4
            tot += exp(2j*pi*tau*pL2) * exp(-2j*pi*tau.conjugate()*pR2)
    return tot/abs(eta(tau))**2
tau = mpc('0.137', '0.83'); x = mpf('1.7')
Z0 = Zcirc(tau, x)
c3['Z(tau,x)'] = [float(Z0.real), float(Z0.imag)]
c3['T-duality |Z(tau,x)-Z(tau,1/x)|'] = float(abs(Z0 - Zcirc(tau, 1/x)))
c3['modular S |Z(tau,x)-Z(-1/tau,x)|'] = float(abs(Z0 - Zcirc(-1/tau, x)))
c3['modular T |Z(tau,x)-Z(tau+1,x)|'] = float(abs(Z0 - Zcirc(tau+1, x)))
def th_direct(t):   # Riemann theta(t) = sum_n exp(-pi n^2 t), direct sum
    N = int(math.sqrt(mp.dps*2.4/(math.pi*float(t)))) + 3
    return 1 + 2*sum(exp(-pi*n*n*t) for n in range(1, N))
def th(t):          # direct sum for t >= 0.02; below that the inversion formula (itself checked by direct sums at t = 0.37)
    t = mpf(t)
    if t == 0: return mpf(0)
    return th_direct(t) if t >= mpf('0.02') else th_direct(1/t)/sqrt(t)
t2 = mpf('0.83')
c3['Z(i t2,x) - theta(t2/x) theta(t2 x)/eta(i t2)^2'] = float(abs(Zcirc(mpc(0, t2), x) - th(t2/x)*th(t2*x)/abs(eta(mpc(0, t2)))**2))
c3['Jacobi theta(1/t)-sqrt(t) theta(t), t=0.37'] = float(th(1/mpf('0.37')) - sqrt(mpf('0.37'))*th(mpf('0.37')))
c3['eta(i/t)-sqrt(t) eta(i t), t=0.37'] = float(abs(eta(mpc(0, 1/mpf('0.37'))) - sqrt(mpf('0.37'))*eta(mpc(0, mpf('0.37')))))
# momentum theta at (t2,x) Poisson-resummed = winding theta at (1/t2, x) times sqrt(t2 x):
c3['theta(1/(t2 x)) - sqrt(t2 x) theta(t2 x)'] = float(th(1/(t2*x)) - sqrt(t2*x)*th(t2*x))
# theta_3 as eta quotient: theta(t) = eta(it)^5/(eta(it/2)^2 eta(2it)^2) with tau = i t (nome e^{i pi tau})
tt = mpf('0.9')
c3['theta(t) - eta(tau)^5/(eta(tau/2)^2 eta(2tau)^2), tau=it'] = float(abs(th(tt) - eta(mpc(0, tt))**5/(eta(mpc(0, tt/2))**2*eta(mpc(0, 2*tt))**2)))
# Riemann: pi^(-s/2) Gamma(s/2) zeta(s) = int_0^inf (theta(t)-1)/2 t^(s/2) dt/t   (Re s > 1)
sv = mpc(2.5, 3.0)
I = quad(lambda t: (th(t)-1)/2*t**(sv/2-1) if t > 0 else 0, [0, mpf(1)/100, mpf(1)/4, 1, 4, 40])
c3['Mellin of theta vs completed zeta, s=2.5+3i'] = float(abs(I - pi**(-sv/2)*gamma(sv/2)*zeta(sv)))
# symmetric form valid for all s: xi*(s) = int_1^inf (theta-1)/2 (t^(s/2)+t^((1-s)/2)) dt/t - 1/s - 1/(1-s)
sv = mpc(0.5, 14.134725141734693790457251983562)
I = quad(lambda t: (th(t)-1)/2*(t**(sv/2)+t**((1-sv)/2))/t, [1, 2, 4, 40]) - 1/sv - 1/(1-sv)
c3['|completed zeta at first zero| from theta, split at self-dual point t=1'] = float(abs(I))
# eta as a theta function: eta(it) = sum_{n>=1} chi12(n) exp(-2 pi n^2 t/24); Mellin gives L(s,chi12)
chi12 = {1: 1, 5: -1, 7: -1, 11: 1}
def eta_theta(t, N=400):
    return sum(chi12.get(n % 12, 0)*exp(-2*pi*n*n*t/24) for n in range(1, N))
c3['eta(it) - sum chi12(n) q^(n^2/24), t=0.5'] = float(abs(eta(mpc(0, mpf('0.5'))) - eta_theta(mpf('0.5'))))
def L12(s, N=None):
    # L(s,chi12) by Hurwitz zeta
    return sum(c*zeta(s, mpf(r)/12) for r, c in chi12.items())/mpf(12)**s
sv = mpf(3)
I = quad(lambda t: eta_theta(t, 200)*t**(sv/2-1), [0, mpf(1)/100, mpf(1)/10, 1, 10, 60])
c3['Mellin of eta(it): int eta t^(s/2) dt/t - (pi/12)^(-s/2) Gamma(s/2) L(s,chi12), s=3'] = float(abs(I - (pi/12)**(-sv/2)*gamma(sv/2)*L12(sv)))
Lam12 = lambda s: (pi/12)**(-s/2)*gamma(s/2)*L12(s)
sv = mpc(0.3, 2.0)
c3['functional equation Lambda12(s)-Lambda12(1-s), s=0.3+2i'] = float(abs(Lam12(sv) - Lam12(1-sv)))
# Epstein zeta of the zero-mode lattice at the self-dual radius: sum' (n^2+w^2)^(-s) = 4 zeta(s) beta(s)
sv = mpf(3)
beta = lambda s: (zeta(s, mpf(1)/4) - zeta(s, mpf(3)/4))/mpf(4)**s
E = mpf(0)
Lc = 400
for n in range(-Lc, Lc+1):
    for w in range(-Lc, Lc+1):
        if n or w:
            E += mpf(n*n + w*w)**(-3)
c3['Epstein x=1, s=3: lattice sum(|n|,|w|<=400) - 4 zeta(3) beta(3)'] = float(E - 4*zeta(3)*beta(3))
c3['beta(2)-Catalan'] = float(beta(2) - catalan)
# Mellin in t2 of zero-mode sum:  int_0^inf (theta(t/x)theta(t x) - 1) t^s dt/t = pi^-s Gamma(s) sum'(n^2/x+w^2 x)^-s  (Re s>1)
I = quad(lambda t: (th(t)**2 - 1)*t**(sv-1) if t > 0 else 0, [0, mpf(1)/100, mpf(1)/10, 1, 10, 40])
c3['Mellin of theta^2-1 at s=3 minus pi^-3 Gamma(3) 4 zeta(3) beta(3)'] = float(abs(I - pi**(-3)*gamma(3)*4*zeta(3)*beta(3)))
EpC = lambda s: pi**(-s)*gamma(s)*4*zeta(s)*beta(s)
sv = mpc(0.2, 1.3)
c3['Epstein completed functional equation x=1: Z*(s)-Z*(1-s), s=0.2+1.3i'] = float(abs(EpC(sv) - EpC(1-sv)))
out['C3_Tduality_theta'] = c3

# ---------- C4: level density of eta^-24 and Hardy-Ramanujan; Hagedorn ----------
c4 = {}
NMAX = 3000
# coefficients of prod (1-q^n)^-24 by the recurrence n d(n) = 24 sum_{k=1}^n sigma(k) d(n-k)
sig = [0]*(NMAX+1)
for i in range(1, NMAX+1):
    for j in range(i, NMAX+1, i):
        sig[j] += i
d = [1] + [0]*NMAX
for n in range(1, NMAX+1):
    d[n] = 24*sum(sig[k]*d[n-k] for k in range(1, n+1))//n
c4['d(0..5)'] = d[:6]   # 1, 24, 324, 3200, 25650, 176256
rows = []
for N in [10, 100, 1000, 3000]:
    asym = mpf(N)**(-mpf(27)/4)*exp(4*pi*sqrt(mpf(N)))/sqrt(2)
    rows.append({'N': N, 'log d(N)': float(log(mpf(d[N]))), '4 pi sqrt N': float(4*pi*sqrt(mpf(N))),
                 'd(N)/[2^(-1/2) N^(-27/4) e^(4 pi sqrt N)]': float(mpf(d[N])/asym)})
c4['hardy_ramanujan'] = rows
# Hagedorn temperatures in units 1/sqrt(alpha'): beta_H = pi (sqrt(cL/6)+sqrt(cR/6))
for name, (cL, cR) in {'bosonic closed': (24, 24), 'type II': (12, 12), 'heterotic': (24, 12)}.items():
    bH = pi*(sqrt(mpf(cL)/6) + sqrt(mpf(cR)/6))
    c4['beta_H/sqrt(alpha\') '+name] = float(bH)
    c4['T_H*sqrt(alpha\') '+name] = float(1/bH)
c4['4 pi'] = float(4*pi); c4['2 sqrt2 pi'] = float(2*sqrt(2)*pi); c4['(2+sqrt2) pi'] = float((2+sqrt(2))*pi)
# primon gas: number of states with E <= E0 is floor(e^E0); Z(beta)=zeta(beta); near beta=1
for b in [mpf('1.1'), mpf('1.01'), mpf('1.001')]:
    Zb = zeta(b); U = -zeta(b, derivative=1)/Zb
    c4['primon beta=%s' % b] = {'(beta-1) zeta': float((b-1)*Zb), '(beta-1) U': float((b-1)*U)}
out['C4_hagedorn'] = c4

# ---------- C6: Freund-Witten ----------
c6 = {}
zinf = lambda s: pi**(-s/2)*gamma(s/2)
Ginf = lambda s: zinf(s)/zinf(1-s)
Gp = lambda p, s: (1 - mpf(p)**(s-1))/(1 - mpf(p)**(-s))
chi = lambda s: pi**(s-mpf(1)/2)*gamma((1-s)/2)/gamma(s/2)
B = lambda a, b: gamma(a)*gamma(b)/gamma(a+b)
a, b = mpf('0.3'), mpf('0.45'); c = 1 - a - b
# real amplitude: direct integral over R, three Beta functions, product of Gamma_inf
f = lambda x: abs(x)**(a-1)*abs(1-x)**(b-1)
I_R = quad(f, [-inf, -1, 0]) + quad(f, [0, mpf(1)/2, 1]) + quad(f, [1, 2, inf])
c6['a,b,c'] = [float(a), float(b), float(c)]
c6['A_inf integral'] = float(I_R)
c6['B(a,b)+B(b,c)+B(c,a)'] = float(B(a, b)+B(b, c)+B(c, a))
c6['Ginf(a)Ginf(b)Ginf(c)'] = float(Ginf(a)*Ginf(b)*Ginf(c))
c6['|integral - Gamma product| (quadrature limited)'] = float(abs(I_R - Ginf(a)*Ginf(b)*Ginf(c)))
c6['|3 Betas - Gamma product|'] = float(abs(B(a, b)+B(b, c)+B(c, a) - Ginf(a)*Ginf(b)*Ginf(c)))
c6['Ginf(a) - 2 (2pi)^-a cos(pi a/2) Gamma(a)'] = float(abs(Ginf(a) - 2*(2*pi)**(-a)*cos(pi*a/2)*gamma(a)))
sv = mpc(0.31, 7.7)
c6['|Ginf(s) chi(s) - 1|, s=0.31+7.7i'] = float(abs(Ginf(sv)*chi(sv) - 1))
# p-adic amplitude: exact shell decomposition of int_{Q_p} |x|^(a-1) |1-x|^(b-1) dx
def Ap_shell(p, a, b):
    p = mpf(p); c = 1 - a - b
    near0 = (1-1/p)*p**(-a)/(1-p**(-a))        # |x|<1
    near1 = (1-1/p)*p**(-b)/(1-p**(-b))        # |1-x|<1
    unit = (p-2)/p                              # |x|=|1-x|=1
    far = (1-1/p)*p**(-c)/(1-p**(-c))          # |x|>1
    return near0 + near1 + unit + far
rows = []
for p in [2, 3, 5, 7, 101]:
    rows.append({'p': p, 'shell sum': float(Ap_shell(p, a, b)), 'Gp(a)Gp(b)Gp(c)': float(Gp(p, a)*Gp(p, b)*Gp(p, c)),
                 'diff': float(abs(Ap_shell(p, a, b) - Gp(p, a)*Gp(p, b)*Gp(p, c)))})
c6['p-adic amplitude'] = rows
# shell measures by counting residues mod p^K
def shell_counts(p, K):
    cnt = {'|x|<1,': 0, 'unit': 0, '|1-x|<1': 0}
    for xres in range(p):
        if xres == 0: cnt['|x|<1,'] += 1
        elif xres == 1: cnt['|1-x|<1'] += 1
        else: cnt['unit'] += 1
    return {k: v/p for k, v in cnt.items()}
c6['unit-shell measures p=5 (expect 1/5, 3/5, 1/5)'] = shell_counts(5, 1)
# zeta by Euler-Maclaurin continuation of the Dirichlet series (no functional equation used)
def zeta_em(s, N=40, M=30):
    s = mpc(s)
    tot = sum(mpf(n)**(-s) for n in range(1, N))
    tot += mpf(N)**(1-s)/(s-1) + mpf(N)**(-s)/2
    term = s*mpf(N)**(-s-1)
    for k in range(1, M+1):
        tot += bernoulli(2*k)/math.factorial(2*k)*term
        term *= (s+2*k-1)*(s+2*k)/mpf(N)**2
    return tot
c6['zeta_em(-1)+1/12'] = float(abs(zeta_em(-1) + mpf(1)/12))
c6['zeta_em(0.5+14.1347i) vs mpmath'] = float(abs(zeta_em(mpc(0.5, 14.1347)) - zeta(mpc(0.5, 14.1347))))
rows = []
for (aa, bb) in [(mpf('0.3'), mpf('0.45')), (mpf('2.5'), mpf('-0.25')), (mpc(0.5, 3.0), mpc(0.5, -1.0)), (mpc(1.7, 0.4), mpc(-2.2, 5.0)), (mpf(-7)/2, mpf(13)/3)]:
    cc = 1 - aa - bb
    prod = mpf(1)
    for x in (aa, bb, cc):
        prod *= Ginf(x)*zeta_em(x)/zeta_em(1-x)
    rows.append({'a': str(aa), 'b': str(bb), 'c': str(cc), '|A_inf * prod_p A_p (regularised) - 1|': float(abs(prod-1)),
                 '|A_inf|': float(abs(Ginf(aa)*Ginf(bb)*Ginf(cc)))})
c6['adelic product, Euler-Maclaurin regularisation'] = rows
# Euler product against Dirichlet series where it converges; partial adelic products do not converge
def primes_upto(n):
    sv_ = bytearray([1])*(n+1); sv_[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5)+1):
        if sv_[i]: sv_[i*i::i] = bytearray(len(sv_[i*i::i]))
    return [i for i in range(n+1) if sv_[i]]
P = primes_upto(10**6)
mp.dps = 20
ep = mpf(1)
for p in P: ep *= 1/(1-mpf(p)**(-mpf('2.5')))
c6['Euler product p<=1e6 at s=2.5 minus zeta(2.5)'] = float(ep - zeta(mpf('2.5')))
rows = []
a, b = mpf('0.3'), mpf('0.45'); c = 1-a-b
Ainf = Ginf(a)*Ginf(b)*Ginf(c)
la = lb = lc = mpf(0); idx = 0
for X in [10**2, 10**3, 10**4, 10**5, 10**6]:
    while idx < len(P) and P[idx] <= X:
        p = P[idx]; la += log(Gp(p, a)); lb += log(Gp(p, b)); lc += log(Gp(p, c)); idx += 1
    rows.append({'X': X, 'A_inf * prod_{p<=X} A_p': float(Ainf*exp(la+lb+lc)), 'log prod Gp(a)': float(la), 'log prod Gp(b)': float(lb), 'log prod Gp(c)': float(lc)})
c6['sharp-cutoff partial products (a,b,c)=(0.3,0.45,0.25)'] = rows
# critical line: every local factor is a phase
mp.dps = 40
sv = mpc(0.5, 9.3)
c6['|Gp(1/2+9.3i)| p=2,3,5'] = [float(abs(Gp(p, sv))) for p in (2, 3, 5)]
c6['|Ginf(1/2+9.3i)|'] = float(abs(Ginf(sv)))
c6['Gp(1/2), Ginf(1/2)'] = [float(Gp(7, mpf(1)/2)), float(Ginf(mpf(1)/2))]
out['C6_freund_witten'] = c6

# ---------- C6b: Veneziano poles, Virasoro-Shapiro zeta expansion ----------
c7 = {}
# residue of Gamma(-alpha_s)Gamma(-alpha_t)/Gamma(-alpha_s-alpha_t) at alpha_s = n is -(alpha_t+1)...(alpha_t+n)/n!  (degree n in t)
at = mpf('0.37')
rows = []
for n in range(0, 5):
    h = mpf(10)**(-15)
    als = n + h
    res_num = h*gamma(-als)*gamma(-at)/gamma(-als-at)
    pred = mpf(1)
    for k in range(1, n+1): pred *= (at+k)
    pred = -pred/math.factorial(n)
    rows.append({'n': n, 'residue (numeric, h=1e-15)': float(res_num), 'predicted': float(pred)})
c7['veneziano residues at alpha(s)=n'] = rows
s_, t_ = mpf('0.011'), mpf('0.017'); u_ = -s_-t_
VS = gamma(-s_)*gamma(-t_)*gamma(-u_)/(gamma(1+s_)*gamma(1+t_)*gamma(1+u_))
ex = -1/(s_*t_*u_)*exp(2*sum(zeta(2*k+1)/(2*k+1)*(s_**(2*k+1)+t_**(2*k+1)+u_**(2*k+1)) for k in range(1, 30)))
c7['Virasoro-Shapiro vs exp(odd zeta) form, rel diff'] = float(abs(VS/ex-1))
c7['VS + 1/(stu) + 2 zeta(3) (should be O(s^2))'] = float(VS + 1/(s_*t_*u_) + 2*zeta(3))
c7['2 zeta(3)'] = float(2*zeta(3))
out['C7_amplitudes'] = c7

json.dump(out, open(_P('strings_checks.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
