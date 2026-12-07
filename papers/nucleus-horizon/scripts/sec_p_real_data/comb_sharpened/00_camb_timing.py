import sys, time, numpy as np, camb
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); import comblib as cl
lmax = int(sys.argv[1]); out = sys.argv[2]
res = {}
for tag, kw in (('base', dict(acc=2, lacc=2, intk=3)), ('hi', dict(acc=2, lacc=2, intk=7))):
    t = time.time(); p = cl.camb_params(lmax, **kw); r = camb.get_transfer_functions(p); print(tag, 'transfer', time.time() - t, flush=True)
    for w in (0.0, 10.0, 30.0, 60.0, 100.0):
        d = 0.02; t = time.time()
        o = []
        for sg in (1, -1):
            for ph in (0, np.pi/2):
                sp = cl.splined_power(lambda x: sg*d*np.cos(w*x - ph)); r.power_spectra_from_transfer(sp)
                c = r.get_cmb_power_spectra(lmax=lmax - 500, CMB_unit='muK', raw_cl=True)
                o.append((c['lensed_scalar'], c['unlensed_scalar']))
        res[f'{tag}_{w}_cl'] = (o[0][0] - o[2][0])/(2*d); res[f'{tag}_{w}_sl'] = (o[1][0] - o[3][0])/(2*d)
        res[f'{tag}_{w}_cu'] = (o[0][1] - o[2][1])/(2*d); res[f'{tag}_{w}_su'] = (o[1][1] - o[3][1])/(2*d)
        res[f'{tag}_{w}_sum'] = (o[0][0] + o[2][0])/2
        print(tag, w, 'time per 4 calls', time.time() - t, flush=True)
np.savez(out, **res)
