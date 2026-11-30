"""Print the tables of Section 5 from data/s05_nucleus/spectra/results.json. Usage: tables.py"""
import sys, os, json, math
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'data', 's05_nucleus', 'spectra', 'results.json'))); T = R['theory']
f = lambda v, n=4: f'{v:.{n}f}'
print('## ensembles');
for k in ('GOE', 'GUE', 'Poisson'):
    e = R[k]; print(k, 'r', f(e['r']), '+-', f(e['r_err']), 'svar', f(e['spacing_var']), 'KSd GOE/GUE surmise', f(e['KS_GOE_surmise']), f(e['KS_GUE_surmise']),
                    'S2(1,5,10,20,30)', [f(e['sigma2'][i], 3) + '+-' + f(e['sigma2_err'][i], 3) for i in (0, 4, 9, 19, 29)], 'D3(5,10,20,30)', [f(e['delta3'][i], 3) + '+-' + f(e['delta3_err'][i], 3) for i in (4, 9, 19, 29)], 'Kbands', [f(v, 3) for v in e['K_bands']])
print('theory S2 GOE', [f(T['sigma2_GOE'][i], 3) for i in (0, 4, 9, 19, 29)], 'GUE', [f(T['sigma2_GUE'][i], 3) for i in (0, 4, 9, 19, 29)])
print('theory D3 GOE', [f(T['delta3_GOE'][i], 3) for i in (4, 9, 19, 29)], 'GUE', [f(T['delta3_GUE'][i], 3) for i in (4, 9, 19, 29)], 'Kbands GOE', [f(v, 3) for v in T['K_bands_GOE']], 'GUE', [f(v, 3) for v in T['K_bands_GUE']])
print('## U238')
for w, u in R['U238'].items():
    print(w, 'N', u['N'], 'D_fit', f(u['D_fit_eV'], 3), 'D_raw', f(u['D_raw_eV'], 3), 'quadrel', f(u['quad_term_rel'], 3), 'rms', f(u['staircase_rms_residual_linear'], 3), 'r', f(u['r']), '+-', f(u['r_boot_err']))
    n = u['nnsd']; print('   KS surmise GOE', n['KS_GOE_surmise'], 'GUE', n['KS_GUE_surmise'], 'Poisson', n['KS_Poisson'], 'KS2 GOE', n['KS2_GOE_ensemble'], 'GUE', n['KS2_GUE_ensemble'])
    print('   S2', [(int(L), f(v, 3)) for L, v in zip(u['L'], u['sigma2']) if L in (1, 2, 5, 10, 20, 30)], 'D3', [(int(L), f(v, 3)) for L, v in zip(u['L'], u['delta3']) if L in (5, 10, 20, 30)])
    print('   cubic unfold', {k: f(v, 3) for k, v in u['stats_cubic_unfold'].items()})
    for kk in u['stats']:
        print('   ', kk.ljust(12), f(u['stats'][kk]), ' | '.join(f"{k}: {f(u['mc'][k][kk]['mean'], 3)}+-{f(u['mc'][k][kk]['std'], 3)} z={u['mc'][k][kk]['z']:+.2f} p={u['mc'][k][kk]['p_two_sided']:.3f}" for k in ('GOE', 'GUE', 'Poisson')))
print('## zeros'); Z = R['zeros']; a = Z['all_1e6']; print('all', a['r'], a['r_boot_err'], {k: v for k, v in a['nnsd'].items() if k != 'hist'}, a['staircase_check_max_abs_x_minus_n_plus_half'])
for nm, z in Z.items():
    if nm == 'all_1e6': continue
    LX = z['LX']; ix = [LX.index(v) for v in (1.0, 5.0, 10.0, 20.0, 30.0, 50.0, 100.0)]
    print(nm, 'E', f"{z['E']:.4e}", 'lE', f(z['logE2pi'], 3), 'Lmax', f(z['L_max_berry'], 1), 'r', f(z['r']), '+-', f(z['r_boot_err']), 'svar', f(z['nnsd']['var']), 'KS GUE surm', z['nnsd']['KS_GUE_surmise'], 'KS2 GUE', z['nnsd']['KS2_GUE_ensemble'], 'taustar', f(z['berry_tau_star'], 3), 'sat', f(z['sigma2_sat_berry'], 3))
    print('   S2 L=1,5,10,20,30,50,100 meas ', [f(z['sigma2_X'][i], 3) for i in ix], 'err(L=10,20,30)', [f(z['sigma2_blockerr'][i], 3) for i in (9, 19, 29)])
    print('   S2 berry                      ', [f(z['sigma2_berry_X'][i], 3) for i in ix]); print('   S2 GUE                        ', [f(z['sigma2_gue_X'][i], 3) for i in ix])
    iD = [z['LD'].index(v) for v in (5.0, 10.0, 20.0, 30.0, 60.0, 100.0)]
    print('   D3 L=5,10,20,30,60,100 meas', [f(z['delta3'][i], 3) for i in iD], 'berry', [f(z['delta3_berry'][i], 3) for i in iD], 'GUE', [f(z['delta3_gue'][i], 3) for i in iD]); print('   Kbands', [f(v, 3) for v in z['K_bands']], 'tau2', f(z['tau_prime_2']), 'tau3', f(z['tau_prime_3']))
    import numpy as np
    s2 = np.array(z['sigma2_X']); L = np.array(LX); print('   mean S2 over L in [40,100]:', f(float(s2[(L >= 40)].mean()), 3), ' berry mean:', f(float(np.array(z['sigma2_berry_X'])[L >= 40].mean()), 3))
print('## bridge')
for k in sorted(R['bridge'], key=lambda s: (R['bridge'][s]['window'], R['bridge'][s]['a'])):
    b = R['bridge'][k]
    if 'B' not in b: print(k, 'N', b['A']['N'], 'r', f(b['A']['r']), f(b['A']['r_boot_err']), 'svar', f(b['A']['spacing_var']), 'S2(1,5,10,30)', [f(b['A']['sigma2'][i], 3) for i in (0, 4, 9, 29)], 'D3(10,30)', [f(b['A']['delta3'][i], 3) for i in (9, 29)]); continue
    print(k, 'interlace', b['interlace_strict_alternation'], 'ndphase<=0', b['grid']['n_negative_dphase'], 'min/max dphase', f(b['grid']['min_dphase'], 5), f(b['grid']['max_dphase'], 4), 'a*rho', f(b['a_in_mean_spacings'], 3), 'Bfrac', {kk: f(v, 4) for kk, v in b['B_in_A_gap_fraction'].items()})
    for nm in 'AB':
        s = b[nm]; print('   ', nm, 'N', s['N'], 'r', f(s['r']), '+-', f(s['r_boot_err']), 'svar', f'{s["spacing_var"]:.6f}', 'pred', f'{b["pred"]["spacing_var"]:.6f}', 'smin/max', f(s['spacing_min'], 3), f(s['spacing_max'], 3), 'S2(1,5,10,20,30)', [f(s['sigma2'][i], 4) for i in (0, 4, 9, 19, 29)], 'pred', [f(b['pred']['sigma2'][i], 4) for i in (0, 4, 9, 19, 29)], 'D3(5,10,20,30)', [f(s['delta3'][i], 4) for i in (4, 9, 19, 29)], 'KS GUE', f(s['nnsd']['KS_GUE_surmise'][0], 3), 'Kb', [f(v, 4) for v in s['K_bands']], 'drift', f(s['drift_x_minus_index'], 3))
    print('    v_inf', f(b['pred']['v_inf'], 5))
