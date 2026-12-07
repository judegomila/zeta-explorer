"""Post hoc look at test 3 of D1: power spectrum (in time) of the receiver-summed energy, 600-1000 Hz."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor", "pyfive-0.4.0"))
import pyfive
with pyfive.File(sys.argv[1]) as f: H = np.concatenate([f['position_%d' % i]['response'][:] for i in range(7)], 1)
Gam = 0.724; d0 = 0.1; out = {}
def nmax(y): return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum())
k1, k2 = 6000, 10000
for lab, cols in (('all 2023', slice(None)), ('aperture 0 (289)', slice(0, 289)), ('one receiver', slice(0, 1)), ('every 40th (51)', slice(0, None, 40))):
    Eb = (np.abs(H[k1:k2, cols])**2).sum(1); w = 145; run = np.convolve(Eb, np.ones(w)/w, 'same'); y = (Eb/run)[72:-72]; y = y-y.mean()
    P = np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; t = np.fft.rfftfreq(len(y), d0)      # seconds
    edges = [0, 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 5.0]
    row = [float(P[(t >= a) & (t < b)].mean()) for a, b in zip(edges[:-1], edges[1:])]
    ref = [float(np.mean(np.exp(-2*np.pi*Gam*t[(t >= a) & (t < b)]))) for a, b in zip(edges[:-1], edges[1:])]
    r = np.array(row)/row[3]*ref[3]/np.array(ref)
    out[lab] = {'S4': nmax(y)/(len(y)*d0)*Gam, 'relvar': float(y.var()), 'P_over_exp(-2piGamma t), normalised at 0.3-0.4 s': np.round(r, 2).tolist()}
    print(lab, out[lab])
print('t bins (s):', edges)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
