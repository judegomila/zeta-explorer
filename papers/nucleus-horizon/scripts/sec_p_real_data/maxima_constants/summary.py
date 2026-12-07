import json, numpy as np
L = lambda p: json.load(open('out/'+p))
an = L('analytic.json')['rice']
R = {e: L('rmt_%s.json' % e) for e in ('CUE', 'COE', 'GUE', 'GOE')}
def g(e, k, nm): d = R[e]['kappa'][str(float(k))]; return d['max_per_level_times_kappa'][nm], d['sem'][nm]
print('== equal weight v_eq and others: sim CUE | GUE | Rice(beta=2) ;; COE | GOE | Rice(beta=1)')
for nm in ('v_eq', 'P_1', 'P_2', 'P_5', 'P_10', 'P_20', 'P_50', 'P_100', 'd_inf', 'd_1', 'd_2', 'd_5', 'd_10', 'd_20', 'd_50', 'd_100', 'sigma_1pair', 'sigma_2pairs', 'sigma_10pairs', 'tau_group', 'Re_f', 'v_sig0.05', 'v_sig0.10', 'v_sig0.20', 'v_sig0.30'):
    print(nm)
    for k in (1, 2, 3, 4, 6, 8):
        a2 = an['beta2|%g' % k].get(nm); a1 = an['beta1|%g' % k].get(nm)
        print('   k=%g  %.4f(%.0f) | %.4f(%.0f) | %s ;; %.4f(%.0f) | %.4f(%.0f) | %s' % (k, *[z*s for z, s in zip(g('CUE', k, nm), (1, 1e4))], *[z*s for z, s in zip(g('GUE', k, nm), (1, 1e4))], '%.4f' % a2 if a2 else '-', *[z*s for z, s in zip(g('COE', k, nm), (1, 1e4))], *[z*s for z, s in zip(g('GOE', k, nm), (1, 1e4))], '%.4f' % a1 if a1 else '-'))
print('== Fano factor of the count of maxima (v_eq), CUE/COE: var(count)/mean(count) per realisation of 400 levels')
for e in ('CUE', 'COE'):
    for k in (2, 3, 4, 6, 8):
        d = R[e]['kappa'][str(float(k))]; m = d['n_maxima_total']['v_eq']/R[e]['NR']; sem = d['sem']['v_eq']/k*400; var = sem**2*R[e]['NR']
        m2 = d['n_maxima_total']['sigma_1pair']/R[e]['NR']; var2 = (d['sem']['sigma_1pair']/k*400)**2*R[e]['NR']
        m3 = d['n_maxima_total']['d_2']/R[e]['NR']; var3 = (d['sem']['d_2']/k*400)**2*R[e]['NR']
        print('  ', e, k, 'v_eq mean count %.1f Fano %.3f | sigma Fano %.3f | d_2 Fano %.3f' % (m, var/m, var2/m2, var3/m3))
print('== ACF of v_eq (CUE/COE sim) zero and min; analytic')
for e, b in (('CUE', 2), ('COE', 1)):
    for k in (2, 3, 4, 6, 8):
        a = np.array(R[e]['kappa'][str(float(k))]['acf']['v_eq']); a = a/a[0]; lag = np.arange(len(a))/24
        i = np.nonzero(a < 0)[0][0]; z = lag[i-1] + (lag[i]-lag[i-1])*a[i-1]/(a[i-1]-a[i]); A = an['beta%d|%g' % (b, k)]
        print('  ', e, k, 'zero %.3f (an %.3f)  min %.4f at %.2f (an %.4f at %.2f)' % (z, A['acf_zero_over_Gamma'], a.min(), lag[np.argmin(a)], A['acf_min'], A['acf_argmin_over_Gamma']))
print('== analytic Rice large kappa'); 
for b in (2, 1):
    for k in (10, 20, 50): A = an['beta%d|%g' % (b, k)]; print('  beta', b, 'k', k, {n: round(A[n], 4) for n in ('v_eq', 'd_inf', 'P_1', 'P_10', 'P_100', 'P_500', 'd_2', 'd_100', 'v_sig0.05', 'v_sig0.10', 'acf_zero_over_Gamma')})
for b in (1, 2):
    D = L('dense_b%d.json' % b); print('== dense scan beta', b)
    for k, d in D['kappa'].items(): print('   %5s v %.4f(%.0f) d %.4f(%.0f) | grid G/48,24,12,6,3: %s' % (k, d['v_max_x_kappa'][0], 1e4*d['v_sem'][0], d['d_max_x_kappa'][0], 1e4*d['d_sem'][0], np.round(d['v_max_x_kappa'], 4)))
Z = L('zeta.json')
for lab, s in Z['sets'].items():
    print('== zeta', lab, 'L=%.2f' % s['L'])
    for k, r in s['res'].items(): print('   k=%s a=%.3f ' % (k, r['a']) + ' '.join('%s=%.4f' % (n, r['max_x_kappa'][n]) for n in Z['names']) + ' sem_v=%.4f n=%d varratio=%.3f' % (r['v_eq_block_sem'], r['n_max']['v_eq'], r['var_v']/r['var_v_class']))
