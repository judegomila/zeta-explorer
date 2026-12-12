"""Trajectories of the first 24 zeros of H_t (upper representatives) for t from +1 down to -6:
real zeros by sign scan, complex zeros by Newton continuation; a vanished adjacent real pair is continued as a
conjugate pair seeded from the local model z = x_c +- i sqrt(2 (t_c - t))."""
import os, json, numpy as np, hf
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', 'data', 'sec_r_motion'); os.makedirs(D, exist_ok=True)
NZ = 24; XTOP = 200.0; dt = 0.01
ts = np.round(np.arange(1.0, -6.0 - dt/2, -dt), 6)
real_hist = []; cplx_hist = []; events = []
prev_real = None; cplx = np.zeros(0, dtype=complex)
for t in ts:
    g = hf.Grid(t, XTOP + 20, ymax=6)
    r = hf.real_zeros(t, 1.0, XTOP, dx=0.01, grid=g)
    if prev_real is not None:
        # continue existing complex zeros
        if cplx.size:
            H = g.eval(cplx, 2); vel = H[2]/H[1]     # dz/dt = H_zz/H_z ; previous-time velocity not stored: plain Newton
            cplx, err = hf.newton_complex(t, cplx, grid=g)
        # which previous real zeros vanished?
        pr = prev_real[prev_real < XTOP - 8]
        used = np.zeros(len(r), bool); lost = []
        for i, x in enumerate(pr):
            j = np.argmin(np.abs(r - x) + 1e9*used)
            if abs(r[j] - x) < 0.25 and not used[j]: used[j] = True
            else: lost.append(i)
        k = 0
        while k < len(lost) - 1:
            if lost[k+1] == lost[k] + 1:
                a, b = pr[lost[k]], pr[lost[k+1]]
                try:
                    xc, tc, e = hf.double_zero(0.5*(a+b), t + 0.6*dt, xmax=XTOP+20)
                except Exception: xc, tc, e = 0.5*(a+b), t + 0.5*dt, 1.0
                if not (t <= tc <= t + dt + 1e-9): tc = t + 0.5*dt
                seed = xc + 1j*np.sqrt(max(2*(tc - t), 1e-6))
                znew, err = hf.newton_complex(t, [seed], grid=g)
                if abs(znew[0].imag) < 1e-4:   # Newton fell back on the axis: retry higher
                    znew, err = hf.newton_complex(t, [xc + 0.3j], grid=g)
                cplx = np.append(cplx, znew[0].real + 1j*abs(znew[0].imag))
                events.append(dict(t_step=float(t), x_c=float(xc), t_c=float(tc), res=float(e), pair_x_prev=[float(a), float(b)]))
                print('collision', events[-1], flush=True)
                k += 2
            else: k += 1
    cplx = cplx.real + 1j*np.abs(cplx.imag)
    real_hist.append(r.copy()); cplx_hist.append(cplx.copy()); prev_real = r
np.savez(os.path.join(D, 'tracks.npz'), ts=ts, real=np.array(real_hist, dtype=object), cplx=np.array(cplx_hist, dtype=object), allow_pickle=True)
json.dump(events, open(os.path.join(D, 'tracks_events.json'), 'w'), indent=1)
