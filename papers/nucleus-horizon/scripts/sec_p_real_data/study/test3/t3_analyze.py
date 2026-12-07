import sys, json, numpy as np
d = sys.argv[1]; pred = {r['a']: r for r in json.load(open(d+'/predict.json'))['rows']}
def load(f):
    J = json.load(open(f)); b = J['blocks']; g = lambda k: np.array([x[k] for x in b], float); return J, g
def stats(f):
    J, g = load(f); n = g('n'); m1 = g('s1')/n; m2 = g('s2')/n; m3 = g('s3')/n; m4 = g('s4')/n
    N = n.sum(); M1 = g('s1').sum()/N; M2 = g('s2').sum()/N; M3 = g('s3').sum()/N; M4 = g('s4').sum()/N
    se = lambda v: v.std(ddof=1)/np.sqrt(len(v))
    out = {'a': J['a'], 'step': J['step'], 'length': J['length'], 'A': J['A'], 'B': J['B'], 'mean': M1, 'mean_err': se(m1),
           'var0': M2, 'var0_err': se(m2),                         # second moment about the smooth mean (registered quantity)
           'var_c': M2-M1**2, 'k3_0': M3, 'k3_err': se(m3), 'k3_c': M3-3*M1*M2+2*M1**3,
           'skew0': M3/M2**1.5, 'skew_err': se(m3/m2**1.5), 'exkurt': M4/M2**2-3,
           'maxima': int(g('maxima').sum()), 'minima': int(g('minima').sum()), 'max_blocks_sd': g('maxima').std(ddof=1),
           'max_err_blocks': g('maxima').std(ddof=1)*np.sqrt(len(n)), 'var_over_mean_blocks': g('maxima').var(ddof=1)/g('maxima').mean(),
           'zeros_interior': int(g('zeros').sum()), 'mean_exp': g('sum_exp_m2aL').sum()/N, 'block_var': m2.tolist(), 'block_max': g('maxima').tolist()}
    return out
res = {}
for tag in sys.argv[2:]:
    try: res[tag] = stats(f'{d}/{tag}.json')
    except FileNotFoundError: continue
    r = res[tag]; p = pred[r['a']]
    print(f"{tag}: a={r['a']} step={r['step']:.5f} len={r['length']:.3f} mean={r['mean']:+.2e}+-{r['mean_err']:.1e} var={r['var0']:.6f}+-{r['var0_err']:.6f} (central {r['var_c']:.6f}) pred={p['var_pred']:.6f} "
          f"dev={(r['var0']-p['var_pred'])/r['var0_err']:+.2f}sig rel={(r['var0']/p['var_pred']-1)*100:+.4f}% class={p['class_term']:.5f} ({(r['var0']-p['class_term'])/r['var0_err']:+.1f}sig) prime_term/err={abs(p['prime_term'])/r['var0_err']:.0f}\n"
          f"     skew={r['skew0']:+.5f}+-{r['skew_err']:.5f} pred={p['skew_pred']:+.5f} ({(r['skew0']-p['skew_pred'])/r['skew_err']:+.2f}sig) k3={r['k3_0']:+.5f}+-{r['k3_err']:.5f} pred={p['kappa3']:+.5f} exkurt={r['exkurt']:+.4f}\n"
          f"     maxima={r['maxima']} minima={r['minima']} +-{r['max_err_blocks']:.0f} (blocks; var/mean={r['var_over_mean_blocks']:.3f}) rate={r['maxima']/r['length']:.5f} rice_count={p['rice_count_interior']:.0f} ratio_to_rice={r['maxima']/p['rice_count_interior']:.5f} zeros={r['zeros_interior']} maxima/zero={r['maxima']/r['zeros_interior']:.5f}")
json.dump(res, open(d+'/analysis.json', 'w'), indent=1)
