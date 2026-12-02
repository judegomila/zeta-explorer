"""<r> of sampled GOE, GUE, GSE matrices (GSE: 2n x 2n self-dual complex Hermitian, Kramers pairs merged). Writes ../data/rmt_r_reference.json"""
import numpy as np, json, os
rng = np.random.default_rng(3)
def rm(e):
    s = np.diff(e); return (np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:])).mean()
n = 500; T = 100; out = {}
for b in (1, 2, 4):
    v = []
    for _ in range(T):
        if b == 1: a = rng.standard_normal((n, n)); e = np.linalg.eigvalsh(a + a.T)
        elif b == 2: a = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)); e = np.linalg.eigvalsh(a + a.conj().T)
        else:
            a = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)); A = a + a.conj().T
            c = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)); B = c - c.T
            e = np.linalg.eigvalsh(np.block([[A, B], [-B.conj(), A.conj()]])); e = 0.5*(e[0::2] + e[1::2])
        m = len(e); v.append(rm(e[m//4:3*m//4]))
    out[b] = (float(np.mean(v)), float(np.std(v)/np.sqrt(T))); print(b, out[b], flush=True)
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + '/../../data/sec_n_hawking/rmt_r_reference.json', 'w'))
