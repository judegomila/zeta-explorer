#!/usr/bin/env python
"""Prints the markdown table of section 2.2 from out/widths_stats.json"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_stats.json')))
print('| a | window in t | n | phi_s\' | G/D | var(x) | V/phi_s\'^2 | nu_ML | KS | min x | max x | var(s) |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in sorted(d['zeta'], key=lambda r: (r['a'], r['T0'], r['T1'])):
    if r['T0'] == 9000: continue
    w = '[%g, %g]' % (r['T0'], r['T1']) if r['T0'] < 1e5 else '%.0e + [0, %g]' % (r['T0'], r['T1']-r['T0'])
    print('| %g | %s | %d | %.3f | %.3f | %.5f | %.5f | %.0f | %.3f | %.3f | %.3f | %.4f |' % (r['a'], w, r['n'], r['mean_smooth_dphi'], r['Gamma_over_D'], r['var'], r['var_pred_from_V'], r['nu_ML_gamma_fit'], r['KS_D_vs_PT'], r['min'], r['max'], r['pole_spacing_var']))
