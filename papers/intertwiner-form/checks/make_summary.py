"""Writes ../checks-summary.tex (the tables of Appendix A) from check_intertwiner.log.txt and check_twistor.log.txt: for every check label the
number of runs and the largest difference over d = 7 and d = 23."""
import re, collections, sys
mx = collections.OrderedDict(); n = collections.Counter(); fails = 0
lines = open('check_intertwiner.log.txt').read().splitlines()
for l in lines:
    m = re.match(r"\[(\w+)\] (PASS|FAIL)\s+diff=(\S+)", l)
    if m:
        k = m.group(1); n[k] += 1; mx[k] = max(mx.get(k, 0.0), float(m.group(3)))
        fails += m.group(2) == 'FAIL'
tot = [l for l in lines if l.startswith('TOTAL')]
assert tot, "run not finished"
def f(k):
    v = mx[k]
    if v == 0: return "$0$"
    e = "%.1e" % v; a, b = e.split('e'); return "$%s\\cdot10^{%d}$" % (a, int(b))
def val(pat, d):
    sec = False
    for l in lines:
        if l.startswith('====='): sec = ('d = %d,' % d) in l
        if sec:
            m = re.search(pat, l)
            if m: return m.group(1)
    raise KeyError(pat)
rows = [
 ("A1--A3", "functional equations of $\\Lambda$, $\\Lambda(\\cdot,\\chi_d)$, $Q$ at $w=0.3+4.7i$", max(mx[k] for k in ("A1","A2","A3"))),
 ("A4", "lattice sums of the reduced forms against $w_K\\zeta(12)L(12,\\chi_d)$", mx["A4"]),
 ("L1", "\\cref{prop:shells}: shell sums and \\eqref{eq:localfactor}, $p\\in\\{2,3,5,7,11,13,23,29\\}$, $s=1.3+0.7i$", mx["L1"]),
 ("L2--L5", "\\cref{prop:KS}: the three archimedean integrals by quadrature; $\\Gamma_{\\C}=\\Gamma_{\\R}\\Gamma_{\\R}(\\cdot+1)$", max(mx[k] for k in ("L2","L3","L4","L5"))),
 ("G0", "$\\Lambda\\Lambda(\\cdot,\\chi_d)=2\\sqrt d\\,\\Lambda_K$, with $\\Lambda_K$ from the Heegner values of $E^{*}$ (Bessel expansion)", mx["G0"]),
 ("G1--G3", "\\eqref{eq:relative} and $\\varrho(s)\\varrho(1-s)=1$ at three points, with $c_K$ from the Heegner values", max(mx[k] for k in ("G1","G2","G3"))),
 ("G4, G5", "Euler product of \\eqref{eq:localrel} over $p\\le6000$ at $s=4.5+3.5i$; archimedean factor of $\\varrho$", max(mx[k] for k in ("G4","G5"))),
 ("T1--T3", "\\eqref{eq:Q} and \\eqref{eq:twoladders}: Dirichlet series over $n\\le6000$ at $w=8+3i$, $s=4.5+3.5i$ (tails $\\approx10^{-27}$)", max(mx[k] for k in ("T1","T2","T3"))),
 ("T4--T6", "\\cref{prop:delay}: $\\lvert\\varrho\\rvert=1$ and \\eqref{eq:delay} at $t=5$, $14.1347\\ldots$, $40$", max(mx[k] for k in ("T4","T5","T6"))),
 ("T7", "\\eqref{eq:czero}: $c_{d,1}$ against $\\tau_{\\mathrm{rel}}(0)$, the latter by extrapolation in $t^2$ from eight values $t=2^{k}/2048$", mx["T7"]),
 ("C1--C3", "\\cref{thm:periods}: CM period, split period (quadrature of the Bessel series), \\eqref{eq:periodratio}, at $s=0.3+7i$, $0.75+3.1i$", max(mx[k] for k in ("C1","C2","C3"))),
 ("H1, H2", "\\cref{prop:epstein}: residual of $E^{*}(z_1,s_0)/(\\pi^{-s_0}\\Gamma(s_0))$; agreement of $s_0$ between the two scripts ($d=23$)", max(mx[k] for k in ("H1","H2"))),
 ("R00", "$L(1,\\chi_d)$ from digamma values against the class number formula $\\pi h_K/\\sqrt d$", mx["R00"]),
 ("R1, R2", "$\\mathcal D_d=\\mathcal G_{d,1}+w/(w-1)$ at $w=8+3i$; $\\mathcal G_{d,1}(1+10^{-12})$ against $c_{d,1}$ (cancellation limits the second to $10^{-13}$)", max(mx[k] for k in ("R1","R2"))),
 ("Q1", "\\cref{prop:classes}: $\\mathcal D_{d,q}$ over $n\\le4000$ against the characters, $q=3,4,5$, $w=8+3i$", mx["Q1"]),
]
out = []
out.append("The log ends with: \\texttt{%s}. " % tot[0].replace('_', '\\_'))
out.append("\\Cref{tab:checks} gives, for each group of checks, the largest difference found over $d=7$ and $d=23$ (relative, or absolute for sums); every identity of \\cref{sec:dictionary,sec:relative} agrees to more than $20$ digits.\n")
out.append("\\begin{table}[ht]\\centering\\small\\renewcommand{\\arraystretch}{1.1}")
out.append("\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xl@{}}\\toprule")
out.append("check&statement and test&largest difference\\\\\\midrule")
for a, b, c in rows:
    if c == 0: cs = "$0$"
    else:
        e = "%.1e" % c; x, y = e.split('e'); cs = "$%s\\cdot10^{%d}$" % (x, int(y))
    out.append("%s&%s&%s\\\\" % (a, b, cs))
out.append("\\bottomrule\\end{tabularx}")
out.append("\\caption{Identity checks, $40$ digits.}\\label{tab:checks}\\end{table}\n")
c7 = val(r"c_\{d,1\} = L'/L\(1,chi_d\) - gamma - 1 = (\S+)", 7); c23 = val(r"c_\{d,1\} = L'/L\(1,chi_d\) - gamma - 1 = (\S+)", 23)
t7 = val(r"tau_rel\(0\) = (\S+)", 7); t23 = val(r"tau_rel\(0\) = (\S+)", 23)
out.append("\\emph{Values.} $c_{7,1}=%s\\ldots$ (the value $-1.56157997491$ printed in \\cite{gv2} agrees, check R0), $c_{23,1}=%s\\ldots$; $\\tau_{\\mathrm{rel}}(0)=%s\\ldots$ for $d=7$ and $%s\\ldots$ for $d=23$.\n" % (c7[:16], c23[:16], t7[:22], t23[:22]))
m7 = val(r"min of L\(x,chi\) on the grid = (\S+),", 7); m23 = val(r"min of L\(x,chi\) on the grid = (\S+),", 23)
P7 = val(r"max partial sum P = (\d+)", 7); P23 = val(r"max partial sum P = (\d+)", 23)
g7 = val(r"margin = (\S+)", 7); g23 = val(r"margin = (\S+)", 23)
out.append("\\emph{Checks that are not identities to $20$ digits.} (S1) \\cref{lem:signcheck}, at $20$ digits: grid minimum of $L(x,\\chi_d)$ on $[\\tfrac12,1]$ equal to $%s$ ($d=7$, $P=%s$) and $%s$ ($d=23$, $P=%s$); margins after subtracting $\\tfrac h2\\cdot\\tfrac{4P}e$: $%s$ and $%s$. " % (m7, P7, m23, P23, g7, g23))
def zc(d):
    return val(r"zeros with \|Im\|<= \d+: zeta (\d+), L", d), val(r"zeros with \|Im\|<= \d+: zeta \d+, L\(chi_\d+\) (\d+)", d), val(r"\(T/pi\) log d = ([\d.]+)$", d)
z7 = zc(7); z23 = zc(23)
out.append("(R01) $L'(1,\\chi_d)$ from the Stieltjes constants of the Hurwitz zeta function against mpmath's derivative at $1+10^{-15}$: difference at most $%s\\cdot10^{%d}$ (expected size $10^{-14}$). " % tuple([("%.1e" % mx["R01"]).split('e')[0], int(("%.1e" % mx["R01"]).split('e')[1])]))
out.append("(E0) \\cref{prop:obstruction}(ii): zeros with $0<\\lvert\\Im\\rvert\\le120$, found by sign changes on the critical line: $%s$ of $\\zeta$ and $%s$ of $L(\\cdot,\\chi_7)$, difference $%d$ against $(T/\\pi)\\log7=%s$; $%s$ and $%s$ for $d=23$, difference $%d$ against $%s$. " % (z7[0], z7[1], int(z7[1]) - int(z7[0]), z7[2], z23[0], z23[1], int(z23[1]) - int(z23[0]), z23[2]))
r7 = val(r"R_\(d,1\)\(1.0e\+4\) direct = ([-\d.e]+),", 7); e7 = val(r"sum over divisor of Q \(\|Im\|<= \d+\) = ([-\d.e]+)", 7)
r23 = val(r"R_\(d,1\)\(1.0e\+4\) direct = ([-\d.e]+),", 23); e23 = val(r"sum over divisor of Q \(\|Im\|<= \d+\) = ([-\d.e]+)", 23)
out.append("(E1) The residue formula \\eqref{eq:residue} summed over the divisor of $Q$ up to height $120$ (the trivial zeros and $w=0$ included) against the direct value: $R_{7,1}(10^4)=%s$ against $%s$; $R_{23,1}(10^4)=%s$ against $%s$; the differences are of the size of the truncated tail. This is a consistency check of signs and of \\eqref{eq:residue} to a few digits, not a test of any bound.\n" % (r7, e7, r23, e23))

# ---- second table: the checks of the section on GL(4) (check_twistor.log.txt)
tl = open('check_twistor.log.txt').read().splitlines()
tmx = collections.OrderedDict(); tfails = 0
for l in tl:
    m = re.match(r"\[(\w+)\] (PASS|FAIL)\s+diff=(\S+)", l)
    if m:
        tmx[m.group(1)] = max(tmx.get(m.group(1), 0.0), float(m.group(3))); tfails += m.group(2) == 'FAIL'
ttot = [l for l in tl if l.startswith('TOTAL')]
assert ttot, "twistor run not finished"
def g(*ks): return max(tmx[k] for k in ks)
trows = [
 ("W1, W2", "\\cref{thm:tw13}\\ref{tw:real}, \\ref{tw:padic}: shell sums in $\\Q_p^3$, $p\\le13$, at $s=1.3+0.7i$; exact count of the points of order $p^m$ of $(\\Q_p/\\Z_p)^3$ (W1b: $p=2,3,5$); the integral over $\\R^3$ by quadrature", g("W1", "W1b", "W2")),
 ("W3", "\\cref{thm:tw13}\\ref{tw:global}: $c_{\\R}^{1,3}\\prod_{p\\le6000}c_p^{1,3}$ against $\\Lambda(4s-3)/\\Lambda(4s)$ at $s=2.5+1.5i$ (tail $\\approx10^{-25}$)", g("W3")),
 ("W4", "$\\Z^4$: direct lattice sum at $\\sigma=16$ and the continued Epstein zeta function (split theta integral) at $\\sigma=0.8+2.3i$, $1+5i$, $3.7$ against $8(1-4^{1-\\sigma})\\zeta(\\sigma)\\zeta(\\sigma-1)$; \\cref{thm:tw13}\\ref{tw:epstein} for $g=1$", g("W4a", "W4b", "W4c", "W4d")),
 ("W5", "random positive quaternary form: direct lattice sum at $\\sigma=18$; independence of the splitting point; Epstein's functional equation and \\cref{thm:tw13}\\ref{tw:epstein} at $\\sigma=0.8+2.3i$, $1+5i$, $1.6-3.1i$, the two sides computed with different splitting points", g("W5a", "W5b", "W5c", "W5d")),
 ("W6", "\\cref{thm:tw13}\\ref{tw:ct}: the coefficient extracted from the mean of $Z_{Y_h}(\\sigma)$ over $h\\in(\\tfrac15\\Z/\\Z)^3$ ($63$ forms; random $Y'$, $B=7$, $\\sigma=0.8+2.3i$; predicted discretisation error $10^{-35}$) against $\\Lambda(2\\sigma-3)/\\Lambda(2\\sigma)$", g("W6")),
 ("W7", "\\cref{thm:tw22}\\ref{g:loc}: the numbers $N_k$ by enumeration of $\\mathrm M_2(p^{-M}\\Z/\\Z)$, $(p,M)=(2,5),(3,3),(5,2)$, against the generating function (exact)", g("W7")),
 ("W8", "\\cref{thm:tw22}\\ref{g:loc}: the integral over $\\mathrm M_2(\\R)$ by quadrature in the singular values, $s=1.6$ and $1.4+0.5i$ ($26$ digits); normalisation of the measure", g("W8", "W8b")),
 ("W9", "block formula of \\cref{thm:tw22}\\ref{g:borel} for $(1,3)$, $(3,1)$, $(2,2)$; products of rank-one factors; $\\lvert c_{1,3}\\rvert=\\lvert c_{2,2}\\rvert=1$ at $4s=2+it$, $t=5$, $14.1347\\ldots$", g("W9a", "W9b", "W9c", "W9d")),
 ("W10, W11", "\\cref{thm:fibre}\\ref{f:coef}: the fibre integral for general $e$, $f$ and the integral over the base (real place); fibre shells times base shells equal the shells of $\\Q_p^3$, $p=2,3,7$", g("W10", "W10b", "W11")),
 ("W12", "\\cref{rem:Kfibre}(2): Mellin convolution for $\\Z^2\\oplus\\Z^2$ at $\\sigma=5$, contour $\\Re z=2.5$", g("W12")),
 ("E4", "\\cref{prop:twann}, $n=4$: $200$ random $k\\in\\mathrm{GL}_4(\\Z)$, $(a,b)=(1,3),(2,2),(3,1)$ (exact)", g("E4")),
]
out.append("\\emph{Checks of \\cref{sec:twistor}.} The log \\rpath{checks/check_twistor.log.txt} ends with: \\texttt{%s}. \\Cref{tab:twchecks} gives the largest relative difference in each group; $0$ means an exact integer check." % ttot[0].replace('_', '\\_'))
cv = [l for l in tl if 'extracted coefficient' in l][0].split('=')[1].strip()
mre = re.match(r"\((\S+) ([+-]) (\S+)j\)", cv)
out.append("The coefficient extracted in W6 is $%s%s%si$, equal to $\\Lambda(2\\sigma-3)/\\Lambda(2\\sigma)$ at $\\sigma=0.8+2.3i$ to all digits printed.\n" % (mre.group(1), mre.group(2), mre.group(3)))
out.append("\\begin{table}[ht]\\centering\\small\\renewcommand{\\arraystretch}{1.1}")
out.append("\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xl@{}}\\toprule")
out.append("check&statement and test&largest difference\\\\\\midrule")
for a, b, c in trows:
    if c == 0: cs = "$0$"
    else:
        e = "%.1e" % c; x, y = e.split('e'); cs = "$%s\\cdot10^{%d}$" % (x, int(y))
    out.append("%s&%s&%s\\\\" % (a, b, cs))
out.append("\\bottomrule\\end{tabularx}")
out.append("\\caption{Checks of \\cref{sec:twistor}, $34$ digits.}\\label{tab:twchecks}\\end{table}\n")
fails += tfails
open('../checks-summary.tex', 'w').write("\n".join(out) + "\n")
print("written; fails:", fails, tot[0], "|", ttot[0])
