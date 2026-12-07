"""Independent computation of the prediction of pre-registration 2 (written without reusing prereg/pA_rice.py).
(1) Rice constants in closed form and by numerical quadrature.
(2) Exact effective-Hamiltonian simulation: unfolded GOE/GUE levels x_n (mean spacing 1), M=2 ports with Gaussian
    eigenvector amplitudes, H_eff = diag(x) - (i/2) s V V^dagger, uniform loss eta:
    det S(E) = prod (E + i eta - conj z_n)/(E + i eta - z_n),  tau = (1/2pi) d arg det S/dE (exact sum of Lorentzians).
    Statistic T = (maxima+minima)/2 per unit E x Gamma, for Gamma = 2 eta and for Gamma = 2 eta + <Gamma_n>.
usage: predict.py seed out.json"""
import sys, json, numpy as np
from scipy import integrate
rng = np.random.default_rng(int(sys.argv[1]))
out = {}
# (1)
def rice(k):  # spectral weight T^k exp(-T), Gamma = 1
    m2 = integrate.quad(lambda T: T**(2+k)*np.exp(-T), 0, np.inf)[0]; m4 = integrate.quad(lambda T: T**(4+k)*np.exp(-T), 0, np.inf)[0]
    return float(np.sqrt(m4/m2)/(2*np.pi))
out['rice'] = {'exp(-GT) [cross section]': [rice(0), 3**.5/np.pi], 'T exp(-GT) [equal-weight density, model tau_a]': [rice(1), 5**.5/np.pi],
               'T^2 exp(-GT) [det S delay, loss-dominated]': [rice(2), 30**.5/(2*np.pi)]}
# (2)
def levels(N, beta):
    if beta == 2:
        A = rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)); H = (A + A.conj().T)/2; R = 2*np.sqrt(N)
    else:
        A = rng.standard_normal((N, N)); H = (A + A.T)/2; R = 2*np.sqrt(N/2)
    u = np.clip(np.linalg.eigvalsh(H)/R, -1, 1)
    return N*(0.5 + (u*np.sqrt(1-u*u) + np.arcsin(u))/np.pi)
def run(beta, eta, s, N=400, nmat=24, M=2):
    cnt = 0; L = 0.0; neg = 0; npts = 0; fup = []; gam = []; m1 = 0.0; m2 = 0.0; a2 = 0.0
    for _ in range(nmat):
        x = levels(N, beta)
        V = (rng.standard_normal((N, M)) + 1j*rng.standard_normal((N, M)))/np.sqrt(2) if beta == 2 else rng.standard_normal((N, M))
        z = np.linalg.eigvals(np.diag(x).astype(complex) - 0.5j*s*(V @ V.conj().T)) if s > 0 else x.astype(complex)
        e, g = z.real, -2*z.imag                         # resonance energies and escape widths Gamma_n
        lo, hi = 0.35*N, 0.65*N; sel = (e > lo) & (e < hi); fup.append(np.mean(g[sel]/2 > eta)); gam.append(g[sel].mean())
        bmin = max(min(eta, np.min(np.abs(eta - g/2)) if s > 0 else eta), 2e-3)
        dx = min(0.01, max(bmin/6, 5e-4)); E = np.arange(lo, hi, dx); tau = np.zeros(len(E)); lnabs = np.zeros(len(E))
        for i in range(0, len(E), 3000):
            D = E[i:i+3000, None] - e[None, :]; bp = eta + g/2; bz = eta - g/2
            tau[i:i+3000] = (bp/(D*D + bp*bp) - bz/(D*D + bz*bz)).sum(1)/(2*np.pi)
            lnabs[i:i+3000] = 0.5*(np.log(D*D + bz*bz) - np.log(D*D + bp*bp)).sum(1)
        mx = np.sum((tau[1:-1] > tau[:-2]) & (tau[1:-1] >= tau[2:])); mn = np.sum((tau[1:-1] < tau[:-2]) & (tau[1:-1] <= tau[2:]))
        cnt += (mx + mn)/2; L += hi - lo; neg += np.sum(tau < 0); npts += len(tau); m1 += tau.sum(); m2 += (tau*tau).sum(); a2 += np.exp(2*lnabs).sum()
    mean = m1/npts; rms = np.sqrt(m2/npts - mean**2); G = float(np.mean(gam)); rate = cnt/L
    return {'beta': beta, 'eta': eta, 's': s, 'mean_Gamma_n': G, 'kappa_loss=2eta': 2*eta, 'kappa_total=2eta+<Gamma_n>': 2*eta + G,
            'fraction_zeros_coupling_side': float(np.mean(fup)), 'mean_tau': float(mean), 'G1_ratio_abs_mean_over_rms': float(abs(mean)/rms),
            'fraction_tau_negative': float(neg/npts), 'mean_abs_detS_sq': float(a2/npts), 'extrema_one_kind': float(cnt),
            'extrema_one_kind_per_level': float(rate), 'T_with_2eta': float(rate*2*eta), 'T_with_total': float(rate*(2*eta + G)),
            'poisson_rel_err': float(1/np.sqrt(cnt))}
res = []
# (i) loss-dominated limit, weak coupling (s = 0.02: Gamma_n << eta), the regime of the 0.872 prediction
for beta in (2, 1):
    for kap in (1, 2, 3, 5, 8):
        r = run(beta, kap/2, 0.02); r['case'] = 'limit'; res.append(r); print(json.dumps(r), flush=True)
# (ii) billiard-like (Fig_S1 file): orthogonal, kappa_total = 2.08, 5.4 % of zeros on the coupling side
r = run(1, 0.775, 0.265); r['case'] = 'billiard-like (matched to kappa_total=2.08 and mean tau x D=0.054)'; res.append(r); print(json.dumps(r), flush=True)
r = run(1, 1.04, 0.02); r['case'] = 'billiard kappa, pure loss (kappa=2.08, coupling negligible)'; res.append(r); print(json.dumps(r), flush=True)
# (iii) graph-like: Fig_1 (unitary, kappa_total 0.558, 75 % coupling side), Fig_S8 file (orthogonal, 0.541, 67 %)
r = run(2, 0.0905, 0.1885); r['case'] = 'graph-like Fig_1 (matched)'; res.append(r); print(json.dumps(r), flush=True)
r = run(1, 0.077, 0.193); r['case'] = 'graph-like Fig_S8 file (matched)'; res.append(r); print(json.dumps(r), flush=True)
out['simulation'] = res
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out['rice'], indent=1))
