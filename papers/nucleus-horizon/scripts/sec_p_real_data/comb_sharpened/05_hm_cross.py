"""Step 5 (iii) input. SMICA half-mission cross spectrum TT (HM1 x HM2), pseudo-C_l with the Planck 2018 common intensity mask
(apodised), exact scalar mode-coupling matrix (Gauss-Legendre form of the MASTER kernel, own code: pymaster has no wheel here),
5 arcmin beam and NSIDE 2048 pixel window deconvolved. Same sky as the Planck likelihood: a systematics check only.
This script does NOT compare with any theory: it only writes the spectrum. usage: 05_hm_cross.py rawdir out.npz"""
import sys, time, numpy as np, healpy as hp
raw, out = sys.argv[1], sys.argv[2]; t = time.time()
LMAX, LMASK, NSIDE = 2000, 4000, 2048
def rd(f, field=0): return hp.read_map(raw + '/' + f, field=field, nest=False, dtype=np.float32)
mask = rd('COM_Mask_CMB-common-Mask-Int_2048_R3.00.fits')
m1 = rd('COM_CMB_IQU-smica_2048_R3.00_hm1.fits'); m2 = rd('COM_CMB_IQU-smica_2048_R3.00_hm2.fits')
bad = (m1 < -1e20) | (m2 < -1e20) | ~np.isfinite(m1) | ~np.isfinite(m2)
binm = (mask > 0.5) & ~bad; print('fsky binary', binm.mean(), 'bad pixels', int(bad.sum()), time.time() - t, flush=True)
sm = hp.smoothing(binm.astype(np.float64), fwhm=np.radians(1.0), lmax=1024, iter=0)
ap = np.clip(2*sm - 1, 0, 1); ap = 0.5*(1 - np.cos(np.pi*ap)); ap *= binm
w2, w4 = float(np.mean(ap**2)), float(np.mean(ap**4)); print('apodised: mean', ap.mean(), 'w2', w2, 'w4', w4, time.time() - t, flush=True)
alms = []
for m in (m1, m2):
    m = m.astype(np.float64)*1e6; m[bad] = 0.0                      # K_CMB -> muK
    mono = np.sum(m*ap)/np.sum(ap); m = m - mono
    md = hp.remove_dipole(np.where(binm, m, hp.UNSEEN), bad=hp.UNSEEN, verbose=False) if False else m
    alms.append(hp.map2alm(md*ap, lmax=LMAX, iter=1)); print('alm', time.time() - t, flush=True)
del m1, m2
pc = hp.alm2cl(alms[0], alms[1]); p11 = hp.alm2cl(alms[0]); p22 = hp.alm2cl(alms[1])
Wl = hp.anafast(ap, lmax=LMASK, iter=1); print('mask spectrum', time.time() - t, flush=True)
# coupling matrix M[l1,l2] = (2 l2+1)/2 int dmu P_l1 P_l2 xi(mu), xi = sum (2l+1)/(4pi) W_l P_l
nq = (2*LMAX + LMASK)//2 + 8; mu, wq = np.polynomial.legendre.leggauss(nq)
P = np.zeros((LMAX + 1, nq)); xi = np.zeros(nq); pm, pc_ = np.ones(nq), mu.copy()
for l in range(LMASK + 1):
    cur = pm if l == 0 else pc_
    if l >= 2:
        cur = ((2*l - 1)*mu*pc_ - (l - 1)*pm)/l; pm, pc_ = pc_, cur
    if l <= LMAX: P[l] = cur
    xi += (2*l + 1)/(4*np.pi)*Wl[l]*cur
M = (P*(wq*xi)) @ P.T*(2*np.arange(LMAX + 1) + 1)[None, :]/2
print('coupling', time.time() - t, 'row sums (should be ~w2):', M[[100, 500, 1500]].sum(1), flush=True)
bl = hp.gauss_beam(np.radians(5/60), lmax=LMAX)*hp.pixwin(NSIDE, lmax=LMAX)
Mi = np.linalg.inv(M[2:, 2:]); dec = lambda p: np.concatenate([[0, 0], Mi @ p[2:]])/bl**2
np.savez(out, cl_cross=dec(pc), cl_11=dec(p11), cl_22=dec(p22), pseudo_cross=pc, bl=bl, w2=w2, w4=w4, fsky_binary=float(binm.mean()), Wl=Wl[:200], lmax=LMAX)
print('done', time.time() - t)
