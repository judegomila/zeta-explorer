"""POST HOC diagnostics for test 1 (run after the pre-registered statistics were computed).
(D1) which noise model describes the residuals in the frequency band of the comb: mean single-tone Delta chi2 (2 dof) over
     omega = 3..100, data vs white simulations vs simulations coloured with the lag<=10 autocovariance.
(D2) S-rep point decomposed: TE alone, EE alone; per-tooth amplitude and phase in TT and in TE+EE (free phase).
(D3) S-rep with t0 fixed at the TT value (the corrected replication statistic)."""
import sys, json, numpy as np
from scipy.special import loggamma
dd, outp = sys.argv[1], sys.argv[2]; rng = np.random.default_rng(7); NS = 500
th = np.loadtxt(dd + '/COM_PowerSpect_CMB-base-plikHM-TTTEEE-lowl-lowE-lensing-minimum-theory_R3.01.txt')
def T(w): return np.exp(loggamma(1 - 0.5j*w) - loggamma(1.5 - 0.5j*w))*np.sqrt(np.pi)/2
ch = {}; res = {}
for name, col in (('TT', 1), ('TE', 2), ('EE', 3)):
    d = np.loadtxt(dd + '/COM_PowerSpect_CMB-%s-full_R3.01.txt' % name); m = d[:, 0] >= 30
    l = d[m, 0]; sig = 0.5*(d[m, 2] + d[m, 3]); thD = np.interp(l, th[:, 0], th[:, col]); g = thD/sig; x = np.log(l/694.0)
    Q, _ = np.linalg.qr(np.stack([g*x**k for k in range(4)], 1)); r = (d[m, 1] - thD)/sig; r = r - Q @ (Q.T @ r)
    acov = np.array([np.mean(r[:len(r)-k]*r[k:]) for k in range(11)])
    M = 8192; c = np.zeros(M); c[:11] = acov; c[-10:] = acov[1:][::-1]; Pk = np.clip(np.fft.rfft(c).real, 0.05, None)
    w_ = rng.standard_normal((len(l), NS)); col_ = np.fft.irfft(np.fft.rfft(rng.standard_normal((M, NS)), axis=0)*np.sqrt(Pk)[:, None], n=M, axis=0)[:len(l)]
    ch[name] = dict(l=l, g=g, x=x, Q=Q, r=r, white=w_ - Q @ (Q.T @ w_), col=col_ - Q @ (Q.T @ col_))
def B1(name, w):
    c = ch[name]; B = c['g'][:, None]*np.concatenate([np.cos(np.outer(c['x'], np.atleast_1d(w))), np.sin(np.outer(c['x'], np.atleast_1d(w)))], 1)
    return B - c['Q'] @ (c['Q'].T @ B)
# D1
ws = np.arange(3.0, 100.01, 0.5); res['D1'] = {}
for name in ch:
    acc = {'data': 0.0, 'white': np.zeros(NS), 'col': np.zeros(NS)}; lo = {'data': 0.0, 'white': np.zeros(NS), 'col': np.zeros(NS)}
    for w in ws:
        B = B1(name, w); Gi = np.linalg.inv(B.T @ B)
        for key, v in (('data', ch[name]['r'][:, None]), ('white', ch[name]['white']), ('col', ch[name]['col'])):
            b = B.T @ v; q = np.einsum('is,ij,js->s', b, Gi, b)
            acc[key] = acc[key] + (q if key != 'data' else q[0])
            if 30 <= w: lo[key] = lo[key] + (q if key != 'data' else q[0])
    n = len(ws); n2 = int((ws >= 30).sum())
    res['D1'][name] = {'mean_dchi2_data_w3_100': acc['data']/n, 'white_mean_sd': [float((acc['white']/n).mean()), float((acc['white']/n).std())],
                       'coloured_mean_sd': [float((acc['col']/n).mean()), float((acc['col']/n).std())],
                       'p_white_ge_data': float((acc['white']/n >= acc['data']/n).mean()), 'p_coloured_ge_data': float((acc['col']/n >= acc['data']/n).mean()),
                       'mean_dchi2_data_w30_100': lo['data']/n2, 'white_w30_100': [float((lo['white']/n2).mean()), float((lo['white']/n2).std())],
                       'coloured_w30_100': [float((lo['col']/n2).mean()), float((lo['col']/n2).std())],
                       'p_coloured_ge_data_w30_100': float((lo['col']/n2 >= lo['data']/n2).mean()), 'p_white_ge_data_w30_100': float((lo['white']/n2 >= lo['data']/n2).mean())}
# D2, D3 at the S-rep point (a = 1/2 shown; s = 46.528)
PPs = [(2, np.log(2)), (3, np.log(3)), (4, np.log(2)), (5, np.log(5)), (7, np.log(7)), (8, np.log(2))]
s = 46.528; ns = np.array([n for n, _ in PPs], float); Ls = np.array([L for _, L in PPs]); w = s*np.log(ns); Tw = T(w); K = len(ns)
G = {}; b = {}
for name in ch: B = B1(name, w); G[name] = B.T @ B; b[name] = B.T @ ch[name]['r']
def zcomb(members, a, t0):
    ph = t0*np.log(ns) + np.angle(Tw); wt = -2*Ls*ns**(-0.5-a)*np.abs(Tw); u = np.concatenate([wt*np.cos(ph), -wt*np.sin(ph)])
    Gk = sum(G[m] for m in members); bk = sum(b[m] for m in members); den = u @ Gk @ u
    return {'z': float(u @ bk/np.sqrt(den)), 'eps_hat': float(u @ bk/den), 'sigma_eps': float(den**-0.5)}
res['D2_pol_best_point'] = {str(a): {'t0': t0, **{'+'.join(m): zcomb(m, a, t0) for m in (('TE',), ('EE',), ('TE', 'EE'), ('TT',))}} for a, t0 in ((0.25, 29.2), (0.5, 29.225))}
res['D3_fixed_TT_t0'] = {str(a): {'t0': t0, 'eps_TT': eTT, **{'+'.join(m): zcomb(m, a, t0) for m in (('TE',), ('EE',), ('TE', 'EE'), ('TT',))}} for a, t0, eTT in ((0.25, 55.65, 0.0239), (0.5, 55.65, 0.0321))}
for a in ('0.25', '0.5'):
    d = res['D3_fixed_TT_t0'][a]; d['expected_z_pol_if_TT_real'] = d['eps_TT']/d['TE+EE']['sigma_eps']; d['deficit_sigma'] = (d['TE+EE']['eps_hat'] - d['eps_TT'])/d['TE+EE']['sigma_eps']
rows = []
for q in range(K):
    row = {'n': int(ns[q]), 'omega': float(w[q]), 'c_n_a0.5': float(2*Ls[q]*ns[q]**-1.0)}
    for lab, members in (('TT', ('TT',)), ('pol', ('TE', 'EE'))):
        idx = [q, K + q]; Gq = sum(G[m] for m in members)[np.ix_(idx, idx)]; bq = sum(b[m] for m in members)[idx]; cq = np.linalg.solve(Gq, bq)
        # fitted dD/D = A cos(w ln(l/694) + phi)  (cq = [A cos phi, -A sin phi]); primordial amplitude = A/|T|, primordial phase = phi - arg T
        A = float(np.hypot(*cq)); phi = float(np.arctan2(-cq[1], cq[0])); cov = np.linalg.inv(Gq)
        row[lab] = {'dchi2_2dof': float(bq @ cq), 'amp_P': A/abs(Tw[q]), 'sigma_amp_P': float(np.sqrt(0.5*np.trace(cov)))/abs(Tw[q]),
                    'phase_P_rad': float((phi - np.angle(Tw[q]) + np.pi) % (2*np.pi) - np.pi), 'sigma_phase_rad': float(np.sqrt(0.5*np.trace(cov))/max(A, 1e-12))}
    row['phase_diff_pol_minus_TT_rad'] = float((row['pol']['phase_P_rad'] - row['TT']['phase_P_rad'] + np.pi) % (2*np.pi) - np.pi)
    rows.append(row)
res['D2_teeth_s46.528'] = rows
json.dump(res, open(outp, 'w'), indent=1); print(json.dumps(res, indent=1))
