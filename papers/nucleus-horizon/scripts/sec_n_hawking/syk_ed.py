"""SYK (q=4, Majorana) exact diagonalisation in the even fermion-parity block.
H = sum_{i<j<k<l} J_ijkl chi_i chi_j chi_k chi_l,  {chi_i,chi_j} = 2 delta_ij,  J ~ N(0, 6/N^3) (scale is irrelevant after unfolding).
Jordan-Wigner on n = N/2 qubits: chi_{2k} = Z..Z X_k, chi_{2k+1} = Z..Z Y_k.  Each term is phase * X^x Z^z; block index = lower n-1 bits.
Usage: syk_ed.py N nreal seed out.npy [--cpu] [--test]
Output: array (nreal, 2^(N/2-1)) of sorted eigenvalues (float64)."""
import sys, time, itertools, math
import numpy as np
N = int(sys.argv[1]); nreal = int(sys.argv[2]); seed = int(sys.argv[3]); out = sys.argv[4]
cpu = '--cpu' in sys.argv
if cpu: xp = np
else:
    import cupy as xp
n = N//2; D = 1 << (n - 1); LOW = D - 1

def majorana(i):
    k = i//2
    if i % 2 == 0: return (1 << k, (1 << k) - 1, 0)          # x, z, power of i
    return (1 << k, (1 << (k + 1)) - 1, 1)                    # Y = i X Z
def mul(a, b):
    x1, z1, p1 = a; x2, z2, p2 = b
    return (x1 ^ x2, z1 ^ z2, (p1 + p2 + 2*(bin(z1 & x2).count('1') & 1)) % 4)
def terms():
    ch = [majorana(i) for i in range(N)]
    xs, zs, ps = [], [], []
    for i, j, k, l in itertools.combinations(range(N), 4):
        t = mul(mul(mul(ch[i], ch[j]), ch[k]), ch[l]); xs.append(t[0]); zs.append(t[1]); ps.append(t[2])
    return np.array(xs, np.int64), np.array(zs, np.int64), np.array(ps, np.int64)
X, Z, P = terms(); T = len(X)
order = np.argsort(X, kind='stable'); X, Z, P = X[order], Z[order], P[order]
ux, start = np.unique(X, return_index=True); bounds = list(start) + [T]
idx = xp.arange(D, dtype=xp.int64)
def parity_table(m):
    v = np.arange(m, dtype=np.int64); p = np.zeros(m, np.int8)
    while v.any(): p ^= (v & 1).astype(np.int8); v >>= 1
    return p
par_np = parity_table(D); par = xp.asarray(par_np)
ptop = par                                   # top bit of the full state in the even sector = parity of the lower bits
PH = np.array([1, 1j, -1, -1j])
def build(J):
    """J: numpy array of T couplings (in the sorted term order)."""
    H = xp.zeros((D, D), dtype=xp.complex128)
    coef = xp.asarray(J*PH[P])
    Zl = xp.asarray(Z & LOW); Zt = xp.asarray(((Z >> (n - 1)) & 1).astype(np.int8))
    for g, x in enumerate(ux):
        a, b = bounds[g], bounds[g + 1]
        v = xp.zeros(D, dtype=xp.complex128)
        for c in range(a, b, 256):
            e = min(b, c + 256)
            sg = par[Zl[c:e, None] & idx[None, :]] ^ (Zt[c:e, None] & ptop[None, :])
            v += (coef[c:e, None]*(1 - 2*sg.astype(xp.float64))).sum(axis=0)
        H[idx ^ (int(x) & LOW), idx] = v
    return H
rng = np.random.default_rng(seed); sig = math.sqrt(6.0/N**3)
if '--test' in sys.argv:
    # independent check: dense Kronecker-product Majoranas on the full space, restricted to the even sector
    I2 = np.eye(2); Xm = np.array([[0, 1], [1, 0]], complex); Ym = np.array([[0, -1j], [1j, 0]]); Zm = np.diag([1.0, -1.0]).astype(complex)
    def kron_site(op, k):                    # qubit k = bit k of the state index (bit 0 = last Kronecker factor)
        m = np.array([[1.0]], complex)
        for q in range(n - 1, -1, -1):
            m = np.kron(m, op if q == k else (Zm if q < k else I2))
        return m
    ch = []
    for i in range(N): ch.append(kron_site(Xm if i % 2 == 0 else Ym, i//2))
    for i in range(N):
        for j in range(N):
            assert np.allclose(ch[i] @ ch[j] + ch[j] @ ch[i], 2*np.eye(1 << n)*(i == j))
    J = rng.normal(0, sig, T); Jorig = np.empty(T); Jorig[order] = J
    Hf = np.zeros((1 << n, 1 << n), complex)
    for t, (i, j, k, l) in enumerate(itertools.combinations(range(N), 4)): Hf += Jorig[t]*ch[i] @ ch[j] @ ch[k] @ ch[l]
    full = np.arange(1 << n); pf = parity_table(1 << n); ev = np.arange(D) | (par_np.astype(np.int64) << (n - 1))
    assert (pf[ev] == 0).all()
    Hb = Hf[np.ix_(ev, ev)]; H = build(J); H = H if cpu else xp.asnumpy(H)
    print('N', N, 'max|H_block - H_kron|', np.abs(H - Hb).max(), 'herm', np.abs(H - H.conj().T).max(),
          'odd-even coupling', np.abs(Hf[np.ix_(ev, full[pf == 1])]).max())
    eo = np.linalg.eigvalsh(Hf[np.ix_(full[pf == 1], full[pf == 1])]); ee = np.linalg.eigvalsh(Hb)
    print('max |E_even - E_odd| (sorted):', np.abs(ee - eo).max(), ' min spacing even:', np.diff(ee).min(), ' mean spacing', np.diff(ee).mean())
    sys.exit()
E = np.empty((nreal, D)); t0 = time.time()
for r in range(nreal):
    J = rng.normal(0, sig, T)
    tb = time.time(); H = build(J)
    if r == 0:
        herm = float(abs(H - H.conj().T).max()); print('N', N, 'D', D, 'terms', T, 'hermiticity defect', herm, flush=True)
    tb = time.time() - tb; td = time.time()
    w = np.linalg.eigvalsh(H) if cpu else xp.asnumpy(xp.linalg.eigvalsh(H))
    td = time.time() - td; E[r] = np.sort(w); del H
    if not cpu: xp.get_default_memory_pool().free_all_blocks()
    if r < 3 or (r + 1) % max(1, nreal//10) == 0:
        print(f'real {r+1}/{nreal} build {tb:.2f}s diag {td:.2f}s elapsed {time.time()-t0:.0f}s', flush=True)
    if (r + 1) % 5 == 0 or r == nreal - 1 or D >= 16384: np.save(out, E[:r + 1])
print('done', time.time() - t0, 's', flush=True)
