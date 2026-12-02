"""Equal widths on SYK levels, read as one channel.  S(E) = prod_n (E - E_n - i a)/(E - E_n + i a) (all poles at depth a) is
written as (1 + i m)/(1 - i m) with m = tan(phi), phi(E) = sum_n arctan((E - E_n)/a); the closed levels of this one-channel
form are the points phi = pi/2 mod pi and the reduced widths are w = 1/phi'.  Same construction as the rails of the paper,
with the SYK spectrum (N = 22, 18: unitary class; stored spectra) in place of the zeros.
Output: data/sec_o_syk_open/picket_local_<name>.json.   Usage: picket_local.py store/syk22.npz [nreal]"""
import sys, json, math, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openlib as ol
src = sys.argv[1]; d = np.load(src); E_all = d['E']; nreal = min(int(sys.argv[2]) if len(sys.argv) > 2 else 100, len(E_all)); n = E_all.shape[1]
i0, i1 = int(0.4*n), int(0.6*n); KS = [0.1, 0.2, 0.34, 0.6, 1.0, 2.0, 4.0]; out = {'file': os.path.basename(src), 'nreal': nreal, 'rows': []}
for kap in KS:
    xm, xv, sv, cnt = [], [], [], 0
    for r in range(nreal):
        E = E_all[r]; dens = ol.local_density(E); rho0 = float(ol.rho_of(E[n//2], dens)); Dl = 1/rho0; a = kap*Dl/2
        h = min(a/8, Dl/32); t = np.arange(E[i0], E[i1 - 1], h)
        phi = np.zeros(len(t)); dphi = np.zeros(len(t))
        for c in range(0, len(t), 20000):
            dl = t[c:c + 20000, None] - E[None, :]
            phi[c:c + 20000] = np.arctan(dl/a).sum(axis=1); dphi[c:c + 20000] = (a/(dl*dl + a*a)).sum(axis=1)
        u = (phi - math.pi/2)/math.pi; k = np.floor(u); cr = np.nonzero(np.diff(k) != 0)[0]
        fr = (k[cr + 1] - u[cr])/(u[cr + 1] - u[cr]); tn = t[cr] + fr*h; dp = dphi[cr] + fr*(dphi[cr + 1] - dphi[cr])
        x = math.pi*ol.rho_of(tn, dens)/dp                       # g_n = pi rho w_n
        sp = np.diff(tn)*ol.rho_of(tn[:-1], dens)
        xm.append(x.mean()); xv.append(x.var()/x.mean()**2); sv.append(sp.var()/sp.mean()**2); cnt += len(x)
    row = dict(kappa=kap, mean_g=float(np.mean(xm)), tanh=math.tanh(math.pi*kap/2), redwidth_relvar=float(np.mean(xv)), redwidth_relvar_se=float(np.std(xv)/math.sqrt(nreal)),
               rail_spacing_var=float(np.mean(sv)), rail_spacing_var_se=float(np.std(sv)/math.sqrt(nreal)), levels=cnt)
    out['rows'].append(row); print(row, flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'sec_o_syk_open', 'picket_local_%s.json' % os.path.basename(src)[:-4]), 'w'), indent=1)
