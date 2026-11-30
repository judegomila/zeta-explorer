#!/usr/bin/env python
"""Print the time-delay table of HEAVY_LIMIT.md (markdown) and of section_heavy.tex (LaTeX) from data/timedelay_stats.json."""
import json, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 's13_heavy')
st = json.load(open(os.path.join(D, 'timedelay_stats.json')))
lab = {100.0: '10^2', 1e4: '10^4', 1e6: '10^6', 1e8: '10^8', 1e10: '10^10', 1e12: '10^12'}
print('| t0 | window | a | kappa | mean tau | mean of smooth part | sd(tau) | 2 sqrt(V) | sd/mean | 2 sqrt(V)/mean | truncated heuristic | sine-kernel 1/(sqrt2 pi kappa) | min tau/mean | HWHM measured | HWHM prime sum | first zero measured / prime sum | abs(<S>) | (t/2pi)^-a |')
print('|' + '---|' * 18)
for r in st['windows']:
    print(f"| {lab[r['t0']]} | {r['W']:.0f} | {r['a']} | {r['kappa']:.3f} | {r['mean_tau']:.4f} | {r['mean_smooth']:.4f} | {r['sd_tau']:.4f} | "
          f"{math.sqrt(r['var_pred_4V']):.4f} | {r['rel_fluct']:.4f} | {r['pred_rel']:.4f} | {r['pred_rel_truncated']:.4f} | {r['gue_rel']:.4f} | "
          f"{r['min_tau_over_mean']:.3f} | {r['hwhm']:.3f} | {r['hwhm_pred']:.3f} | {r['zero']:.3f} / {r['zero_pred']:.3f} | {r['absSbar']:.3g} | {r['r_pred']:.3g} |")
print()
print(r'''\begin{table}[t]
\centering\small
\begin{tabular}{rrrrrrrrrr}
\toprule
$t_0$ & $W$ & $a$ & $\kappa$ & $\langle\tau_a\rangle$ & sd$(\tau_a)$ & sd/mean & $2\sqrt V$/mean & truncated & half width\\
\midrule''')
for r in st['windows']:
    e = int(round(math.log10(r['t0'])))
    print(f"$10^{{{e}}}$ & {r['W']:.0f} & {r['a']} & {r['kappa']:.3f} & {r['mean_tau']:.4f} & {r['sd_tau']:.4f} & {r['rel_fluct']:.4f} & "
          f"{r['pred_rel']:.4f} & {r['pred_rel_truncated']:.4f} & {r['hwhm']:.3f}\\\\")
print(r'''\bottomrule
\end{tabular}
\caption{Time delay $\tau_a(t)=2\re\,\xi'/\xi(\tfrac12+a+\ii t)$ on windows $[t_0,t_0+W]$, step 0.05. ``$2\sqrt V$/mean'':
\eqref{eq:relfluct} with the measured mean. ``Truncated'': diagonal prime sum cut at $n\le t/2\pi$ plus the term
$(L/a)(t/2\pi)^{-2a}$ (heuristic). Half width: half width at half maximum of the measured autocorrelation of
$\tilde\tau_a$; the prime sum~\eqref{eq:tau-fluct} gives $0.230,\,0.446,\,0.802$ for $a=\tfrac14,\tfrac12,1$.}
\label{tab:heavy-tau}
\end{table}''')
print()
print('autocorrelation at selected lags (measured / predicted):')
for r in st['windows']:
    print(lab[r['t0']], r['a'], '  '.join(f"{x['delta']}: {x['measured']:+.3f}/{x['predicted']:+.3f}" for x in r['acf_at']))
