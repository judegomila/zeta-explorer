# Q3: tests of "pairing". (i) dimerisation (even-odd staggering) of level sequences; (ii) twin-prime fraction;
# (iii) two-point function of zeros vs Montgomery (repulsion at u->0, no excess at any u).
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data', 'sec_n_hawking'); _os.makedirs(_DATA, exist_ok=True)
import numpy as np, math, json, csv
D = _os.path.join(_HERE, '..', '..', 'data', 's05_nucleus') + '/'
def stats(s, name):
    s = np.asarray(s); s = s/s.mean(); n = len(s)
    sgn = (-1.0)**np.arange(n)
    stag = (sgn*s).mean(); se = s.std()/math.sqrt(n)
    c1 = np.corrcoef(s[:-1], s[1:])[0, 1]; c2 = np.corrcoef(s[:-2], s[2:])[0, 1]
    r = np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:])
    d = dict(n=n, stagger=float(stag), stagger_se=float(se), z=float(stag/se), lag1=float(c1), lag2=float(c2), r_mean=float(r.mean()),
             frac_below_0p1=float((s < 0.1).mean()))
    print(name, d); return d
out = {}
for f, base in [('zeros3', 267653395647.0), ('zeros4', None), ('zeros5', None)]:
    txt = open(D+'odlyzko/'+f).read().split('\n')
    hdr = ' '.join(txt[:8]); vals = [float(x) for x in txt if x.strip() and x.strip()[0].isdigit() and len(x.split()) == 1]
    import re
    m = re.search(r'gamma - (\d+)', hdr.replace(',', '')); b = float(m.group(1)) if m else base
    g = np.array(vals)
    s = np.diff(g)*math.log(b/(2*math.pi))/(2*math.pi)
    out[f] = stats(s, 'zeta zeros %s (height %.3e)' % (f, b))
    if f == 'zeros3':
        # pair correlation histogram vs Montgomery 1-(sin pi u/pi u)^2
        u = np.cumsum(s); u = np.concatenate([[0], u]); N = len(u)
        edges = np.linspace(0, 3, 31); h = np.zeros(30)
        for k in range(1, 40):
            dlt = u[k:]-u[:-k]; h += np.histogram(dlt, edges)[0]
        h = h/(N*(edges[1]-edges[0])); mid = (edges[1:]+edges[:-1])/2
        mont = 1-(np.sinc(mid))**2
        out['pair_corr'] = dict(u=mid.tolist(), R2=h.tolist(), montgomery=mont.tolist(), rms=float(np.sqrt(((h-mont)**2).mean())), max_R2=float(h.max()))
        print('pair correlation: rms deviation from Montgomery %.4f over u in (0,3); max R2 = %.3f; R2(first bin u=0.05) = %.4f vs %.4f' % (out['pair_corr']['rms'], h.max(), h[0], mont[0]))
# U-238 s-wave resonances 0-20 keV (evaluated file; evaluators added unseen levels above a few keV: use E<2.5 keV too)
E = []
for row in csv.reader(l for l in open(D+'u238_resonances.csv') if not l.startswith('#')):
    if row[0] == 'E_eV': continue
    if int(float(row[1])) == 0 and 0 < float(row[0]) <= 20000: E.append(float(row[0]))
E = np.sort(np.array(E))
out['u238_all'] = stats(np.diff(E), 'U-238 s-wave 0-20 keV')
out['u238_low'] = stats(np.diff(E[E < 2500]), 'U-238 s-wave 0-2.5 keV')
# reference: a dimerised (paired) sequence: picket fence with alternating spacings 1-d, 1+d
dd = 0.3; s = np.where(np.arange(2000) % 2 == 0, 1-dd, 1+dd)+0.05*np.random.default_rng(1).standard_normal(2000)
out['dimer_ref'] = stats(s, 'dimerised reference (d=0.3)')
# primes: twin fraction and gap staggering
def sieve(n):
    s = np.ones(n+1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
p = sieve(10**8); gaps = np.diff(p)
C2 = 0.6601618158
tw = []
for X in [10**4, 10**6, 10**8]:
    k = np.searchsorted(p, X); g = gaps[:k-1]; nt = int((g == 2).sum())
    frac = 2*nt/k; pred = 2*2*C2/math.log(X)   # fraction of primes in a twin pair ~ 4 C2/log X (leading order)
    tw.append((X, int(k), nt, frac, pred)); print('X=%g primes=%d twin pairs=%d fraction of primes in a twin pair=%.4f (leading-order Hardy-Littlewood 4C2/logX=%.4f)' % (X, k, nt, frac, pred))
out['twins'] = tw
k0 = np.searchsorted(p, 10**7)
out['prime_gaps'] = stats(gaps[k0:k0+200000]/np.log(p[k0:k0+200000]), 'prime gaps near 1e7 (unfolded)')
# nuclear numbers
A = 238; out['pairing_gap_12_over_sqrtA_MeV'] = 12/math.sqrt(A)
Sn = {'U237': 5.126, 'U238': 6.154, 'U239': 4.806}   # MeV, AME values quoted from memory (3 digits)
d3a = 0.5*(Sn['U238']-Sn['U239']); d3b = 0.5*(Sn['U238']-Sn['U237'])
out['delta3_MeV'] = [d3a, d3b]
print('pairing gap 12/sqrt(238) = %.3f MeV ; three-point odd-even differences from S_n: %.3f, %.3f MeV ; D0 = 21.19 eV ; ratio gap/D0 = %.2e' % (12/math.sqrt(A), d3a, d3b, 12/math.sqrt(A)*1e6/21.19))
json.dump(out, open(_os.path.join(_DATA, 'q3_pairing.json'), 'w'), indent=1)
