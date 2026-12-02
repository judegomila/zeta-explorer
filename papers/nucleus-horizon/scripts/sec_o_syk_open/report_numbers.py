"""Compact print of the numbers quoted in the section (from data/sec_o_syk_open/summary.json).  Usage: report_numbers.py"""
import json, os, math
here = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(here, '..', '..', 'data', 'sec_o_syk_open', 'summary.json')))
print('== checks ==')
for k, v in S['one'].items():
    for ch, o in v.items():
        c = o['checks']; ig = [r[1] for r in c['integral']] if c['integral'] else []
        print('%-8s %-5s sumrule %.1e fallbacks %d eigdist %s kform %s phase %s integral %s min tau %.2e' % (k, ch, c['sumrule_defect'], c['eig_fallbacks'], ('%.1e' % c['eig_distance_over_D']) if c['eig_distance_over_D'] else '-',
              ('%.1e' % c['kform']) if c['kform'] else '-', ('%.1e' % c['phase']) if c['phase'] else '-', ('%.5f..%.5f' % (min(ig), max(ig))) if ig else '-', c['min_tau']))
print('== reduced ==')
for k, v in S['one'].items():
    for ch, o in v.items():
        if 'reduced' in o:
            r = o['reduced']; print('%-8s %-5s nu %d relvar %.4f+-%.4f frac %.4f+-%.4f (law %.4f) ks %.4f n %dx%d' % (k, ch, r['nu'], r['relvar'], r['relvar_se'], r['frac_below'], r['frac_below_se'], r['law'], r['ks'], r['samples'], r['nw']))
print('== one channel: per g ==')
for k, v in S['one'].items():
    for ch, o in v.items():
        print(k, ch)
        for r in o['g']:
            print('  g %5.2f kMS %6.3f mean %.4f+-%.4f med %.4f fsmed %s relvar %7.3f+-%.3f ksFS %s ksDelay %s ksCtrl %s/%s max %.4f+-%.4f <tau> %.4f+-%.4f <1/tau> %.3f+-%.3f th %s mintau %.1e gsr %.3f rvtau %.2f n %d' % (
                r['g'], r['kappa_MS'], r['mean'], r['mean_se'], r['median_mean'], ('%.4f' % r['fs_median']) if 'fs_median' in r else '-', r['relvar'], r['relvar_se'], ('%.4f' % r['ks_fs']) if 'ks_fs' in r else '-',
                ('%.4f' % r['ks_delay']) if 'ks_delay' in r else '-', ('%.4f' % r['ks_ctrl_width']) if 'ks_ctrl_width' in r else '-', ('%.4f' % r['ks_ctrl_delay']) if 'ks_ctrl_delay' in r else '-',
                r['maxima'], r['maxima_se'], r['tau_mean'], r['tau_mean_se'], r['inv_tau'], r['inv_tau_se'], ('%.3f' % r['inv_tau_theory']) if 'inv_tau_theory' in r else '-', r['min_tau'], r['gsr'], r['relvar_tau'], r['n_res']))
print('== multi ==')
for k, v in S['multi'].items():
    print(k, v['label'], v['n'], v['nreal'], 'defect', v['defect'])
    for r in v['rows']:
        print('  M %3d k %4.2f mean %.4f+-%.4f relvarG %.5f+-%.5f relvarTau %.5f+-%.5f maxima %.4f+-%.4f mintau %.4f acfhw %.3f acfmin %.3f' % (r['M'], r['kappa'], r['mean'], r['mean_se'], r['relvar'], r['relvar_se'], r['relvar_tau'], r['relvar_tau_se'], r['maxima'], r['maxima_se'], r['min_tau'], r['acf_hw_over_Gamma'], r['acf_min']))
print('== zeta ==')
for r in S['zeta']['rows']:
    print('  t0 %g k %4.2f a %.4f relvarTau %.5f+-%.5f 4V/L2 %.5f picket %.5f maxima %.4f+-%.4f min %.4f acfhw %.3f acfmin %.3f redw %.5f+-%.5f g %.4f railsp %.4f' % (r['t0'], r['kappa'], r['a'], r['relvar_tau'], r['relvar_tau_se'], r['fourV_over_L2'], r['gue_picket'],
          r['maxima_per_zero'], r['maxima_se'], r['min_tau_over_mean'], r['acf_hwhm_over_Gamma'], r['acf_min'], r['redwidth_relvar'], r['redwidth_relvar_se'], r['redwidth_mean'], r['rail_spacing_var']))
print('== nv ==')
for k, v in S['nv'].items():
    print(k, v['label'], 'r %.4f+-%.4f' % (v['r_mean'], v['r_se']), 'L', v['L'], 'p3', ['%.3f' % x for x in v['sigma2_p3']], 'p8', ['%.3f' % x for x in v['sigma2_p8']])
for z in S['zeta']['number_variance']: print('zeros', z['lo'], z['hi'], z['sigma2'])
