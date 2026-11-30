"""Route (M): finite Krein string from a pole/weight truncation of an odd Nevanlinna function.

q(z) = c*z + sum_{n<=N} w_n * 2z/(lam_n^2 - z^2)   (odd; Nevanlinna iff c>=0 and all w_n>0, lam_n real)
S(Z) = q(z)/z, Z=z^2:  S(Z) = c + sum_n mu_n/(x_n - Z),  mu_n = 2 w_n, x_n = lam_n^2.
Stieltjes continued fraction
   S(Z) = l_0 + 1/(-m_1 Z + 1/(l_1 + 1/(-m_2 Z + ... + 1/l_N)))
is the Weyl function of the string  -phi'' = z^2 rho phi  made of a massless piece of length l_0=c followed
by point masses m_k separated by lengths l_k (fixed end after l_N).  In the canonical system
   A' = z*gamma*B,  B' = -(z/gamma)*A,    H = diag(1/gamma, gamma),
x = int dt/gamma is the string coordinate and dM = gamma dt the mass, rho = dM/dx = gamma^2.
All l_k, m_k > 0  <=>  measure positive  <=>  truncated q Nevanlinna.

Algorithm: Stieltjes procedure for monic orthogonal polynomials of the (possibly signed) measure
(alpha_k, b_k), then qd splitting  q_1=alpha_0, e_k=b_k/q_k, q_{k+1}=alpha_k-e_k, then
m_1=1/sum(mu), l_k=1/(m_k q_k), m_{k+1}=1/(l_k e_k).   Ball arithmetic (python-flint arb) so that the
radii of the outputs certify the working precision.
"""
from flint import arb, ctx

def stieltjes_string(x, mu, prec_bits=2000, nsteps=None):
    """x, mu: lists of str/float/arb. Returns dict with lists l (len N), m (len N) as arb, plus alpha,b."""
    old = ctx.prec
    ctx.prec = prec_bits
    try:
        X = [arb(v) if not isinstance(v, arb) else v for v in x]
        MU = [arb(v) if not isinstance(v, arb) else v for v in mu]
        N = len(X)
        if nsteps is None:
            nsteps = N
        c0 = sum(MU, arb(0))
        pm = [arb(0)] * N            # pi_{k-1}
        p = [arb(1)] * N             # pi_k
        hprev = None
        alpha, b, hh = [], [], []
        for k in range(nsteps):
            wp = [MU[i] * p[i] for i in range(N)]
            h = sum((wp[i] * p[i] for i in range(N)), arb(0))
            a_k = sum((wp[i] * p[i] * X[i] for i in range(N)), arb(0)) / h
            alpha.append(a_k); hh.append(h)
            if k > 0:
                b.append(h / hprev)
            bk = b[-1] if k > 0 else arb(0)
            if k < nsteps - 1:
                pn = [(X[i] - a_k) * p[i] - bk * pm[i] for i in range(N)]
                pm, p = p, pn
            hprev = h
        # qd splitting
        q = [alpha[0]]; e = []
        for k in range(1, nsteps):
            e.append(b[k - 1] / q[k - 1])
            q.append(alpha[k] - e[k - 1])
        m = [1 / c0]; l = []
        for k in range(nsteps):
            l.append(1 / (m[k] * q[k]))
            if k < nsteps - 1:
                m.append(1 / (l[k] * e[k]))
        return {"l": l, "m": m, "alpha": alpha, "b": b, "c0": c0}
    finally:
        ctx.prec = old

def to_float(v):
    return float(v.mid())

def relrad(v):
    m = abs(float(v.mid())); r = float(v.rad())
    return r / m if m > 0 else float("inf")

def profile(l0, l, m):
    """Smooth-profile estimators from the lumped string (floats).
    Each mass m_k is assigned the length cell lbar_k = (l_{k-1}+l_k)/2 (l_0 = tail length for k=1).
    gamma_k = sqrt(m_k/lbar_k), dt_k = sqrt(m_k*lbar_k), t_k = sum_{j<k} dt_j + dt_k/2,
    x_k = position of mass k, M_k = cumulative mass up to and including half of mass k."""
    import math
    N = len(m)
    out = {"t": [], "gamma": [], "x": [], "M": [], "dt": []}
    t = 0.0; x = l0; M = 0.0
    lprev = l0
    for k in range(N):
        lbar = 0.5 * (lprev + l[k])
        if m[k] > 0 and lbar > 0:
            g = math.sqrt(m[k] / lbar); dt = math.sqrt(m[k] * lbar)
        else:
            g = float("nan"); dt = float("nan")
        out["t"].append(t + dt / 2); out["gamma"].append(g); out["x"].append(x); out["M"].append(M + m[k] / 2); out["dt"].append(dt)
        t += dt; M += m[k]; x += l[k]; lprev = l[k]
    return out

def string_from_poles(lam, w, bits):
    """lam, w: lists of arb or decimal strings; they are taken as exact numbers (midpoints) and
    x = lam^2, mu = 2 w are formed at the working precision, so that the output radii measure the
    rounding of the recursion only (not the uncertainty of the inputs)."""
    old = ctx.prec
    ctx.prec = bits
    try:
        L = [arb((arb(v) if not isinstance(v, arb) else v).mid()) for v in lam]
        W = [arb((arb(v) if not isinstance(v, arb) else v).mid()) for v in w]
        x = [v * v for v in L]; mu = [2 * v for v in W]
    finally:
        ctx.prec = old
    return stieltjes_string(x, mu, prec_bits=bits)

def string_from_poles_complex(lam_real, w_real, lam_cplx, w_cplx, bits):
    """As string_from_poles, with additional non-real poles. Each entry of lam_cplx (acb or (re,im) strings) stands
    for the quadruple +-lam, +-conj(lam) of an odd real q; in Z = z^2 this is the conjugate pair of nodes lam^2,
    conj(lam)^2 with weights 2w, 2 conj(w), contributing 2 Re(.) to every moment. The recursion stays real."""
    from flint import acb
    old = ctx.prec
    ctx.prec = bits
    try:
        Xr = [arb((arb(v) if not isinstance(v, arb) else v).mid()) ** 2 for v in lam_real]
        Mr = [2 * arb((arb(v) if not isinstance(v, arb) else v).mid()) for v in w_real]
        def cx(v):
            if isinstance(v, acb): return acb(v.real.mid(), v.imag.mid())
            return acb(arb(v[0]).mid(), arb(v[1]).mid())
        Xc = [cx(v) ** 2 for v in lam_cplx]
        Mc = [2 * cx(v) for v in w_cplx]
        Nr, Nc = len(Xr), len(Xc); N = Nr + 2 * Nc
        c0 = sum(Mr, arb(0)) + sum((2 * v.real for v in Mc), arb(0))
        pm_r = [arb(0)] * Nr; p_r = [arb(1)] * Nr
        pm_c = [acb(0)] * Nc; p_c = [acb(1)] * Nc
        alpha, b = [], []; hprev = None
        for k in range(N):
            h = sum((Mr[i] * p_r[i] * p_r[i] for i in range(Nr)), arb(0)) + sum((2 * (Mc[i] * p_c[i] * p_c[i]).real for i in range(Nc)), arb(0))
            a_k = (sum((Mr[i] * p_r[i] * p_r[i] * Xr[i] for i in range(Nr)), arb(0)) + sum((2 * (Mc[i] * p_c[i] * p_c[i] * Xc[i]).real for i in range(Nc)), arb(0))) / h
            alpha.append(a_k)
            if k > 0: b.append(h / hprev)
            bk = b[-1] if k > 0 else arb(0)
            if k < N - 1:
                pn_r = [(Xr[i] - a_k) * p_r[i] - bk * pm_r[i] for i in range(Nr)]
                pn_c = [(Xc[i] - a_k) * p_c[i] - bk * pm_c[i] for i in range(Nc)]
                pm_r, p_r = p_r, pn_r; pm_c, p_c = p_c, pn_c
            hprev = h
        q = [alpha[0]]; e = []
        for k in range(1, N):
            e.append(b[k - 1] / q[k - 1]); q.append(alpha[k] - e[k - 1])
        m = [1 / c0]; l = []
        for k in range(N):
            l.append(1 / (m[k] * q[k]))
            if k < N - 1: m.append(1 / (l[k] * e[k]))
        return {"l": l, "m": m, "alpha": alpha, "b": b, "c0": c0}
    finally:
        ctx.prec = old
