"""count_lines.py -- line and declaration counts for SUB_LADDER_SCOPE.md (reads grh-lean as text only).
Usage: python3 -I count_lines.py /path/to/grh-lean/grh/src
A declaration runs from its docstring (or its first attribute/`omit` line) to the line before the
next declaration starts; blank lines and section comments after its proof are not counted."""
import sys, re, os
SRC = sys.argv[1]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |nonrec )*(lemma|theorem|def|abbrev|instance|structure|class|inductive)\b\s*([^\s:({\[]*)')
def decls(path):
    L = open(os.path.join(SRC, path), encoding='utf-8').read().split('\n')
    starts = []
    for i, ln in enumerate(L):
        m = KW.match(ln)
        if m:
            s = i
            while s > 0 and (L[s-1].startswith('omit ') or L[s-1].startswith('open ') and L[s-1].rstrip().endswith(' in') or L[s-1].startswith('@[')): s -= 1
            if s > 0 and L[s-1].rstrip().endswith('-/'):
                t = s - 1
                while t >= 0 and not L[t].startswith('/--'): t -= 1
                if t >= 0: s = t
            starts.append((s, i, m.group(2)))
    out = {}
    for j, (s, i, name) in enumerate(starts):
        e = starts[j+1][0] if j + 1 < len(starts) else len(L)
        while e > i + 1 and (L[e-1].strip() == '' or L[e-1].startswith('/-!') or L[e-1].startswith('end ') or L[e-1].startswith('section') or L[e-1].startswith('namespace') or L[e-1].startswith('variable') or L[e-1].startswith('open ')):
            e -= 1
        # drop a trailing section comment block
        out.setdefault(name, (s + 1, e, e - s))
    return out, len(L), len(starts)

GROUPS = [
 ("already counted in the 33 declarations / 944 lines (working note, Prop. fibre decomposition)", [
  ('New/UpperBound/Size/Estimates.lean', ['posPart_div_sub_weight_eq_zero', 'localPrimeSum_eq_zero', 'gain_eq_zero', 'localPrimeSum_eq_tsum', 'primeSum_eq_sum_localPrimeSum']),
  ('New/UpperBound/Size/ArchimedeanSize.lean', ['two_mul_sum_gain_mul_log', 'mainAmount_sub_add_two_mul_sum_gain'])]),
 ("new, src/New: statements a ladder formulation proves by hand", [
  ('New/Derivatives/Divisibility/Count.lean', ['summable_deductionAt', 'mul_tsum_deductionAt']),
  ('New/UpperBound/Size/ArchimedeanSize.lean', ['jetSize_sub_mainPrimeSum_le']),
  ('New/UpperBound/Size/Estimates.lean', ['localPrimeSumTotal_nonneg', 'sum_localPrimeSumTotal_mul_log_le'])]),
 ("new, src/Lib (not part of the 191,998 lines)", [
  ('Lib/CM/FormalGroup/PrimeNotation.lean', ['one_sub_chiK_pow_div_two', 'hasSum_gammaPrime', 'hasSum_div_pow_positivePartnerExponents'])]),
 ("used as stated, not replaced", [
  ('New/Reduction/Zeros/PrimeError.lean', ['re_logDerivMean_one_eq_add_re_logDeriv', 're_logDerivMean_one'])]),
 ("exponent arithmetic that can be restated with ramps but not shortened", [
  ('New/UpperBound/Divisibility/JetExponent.lean', ['partnerTerm', 'sub_le_predictedDivisibility', 'localPrimeSum_add_le_mul_tsum_partnerTerm_add', 'le_divisibilityBound']),
  ('New/Derivatives/Divisibility/Count.lean', ['predictedDivisibility', 'mul_sum_deductionTerm_le']),
  ('New/Derivatives/Sharpness/Cases.lean', [])]),
]
for title, items in GROUPS:
    print("==", title)
    tot = n = 0
    for path, names in items:
        d, nl, nd = decls(path)
        for nm in names:
            if nm not in d: print("   MISSING", path, nm); continue
            s, e, k = d[nm]; tot += k; n += 1
            print("   %-48s %-52s lines %4d-%4d  (%d)" % (path.replace('New/', ''), nm, s, e, k))
    print("   subtotal: %d declarations, %d lines" % (n, tot))

def tree(sub):
    tl = td = tf = 0
    for root, _, files in os.walk(os.path.join(SRC, sub)):
        for f in files:
            if f.endswith('.lean'):
                d, nl, nd = decls(os.path.relpath(os.path.join(root, f), SRC)); tl += nl - 1; td += nd; tf += 1
    return tf, td, tl
print("== totals (files, declarations, lines)")
for sub in ['New/Derivatives/Divisibility', 'New/Derivatives/Field', 'New/Derivatives/FormalGroup', 'New/Derivatives/Vacuum', 'New/Derivatives/Sharpness',
            'New/Derivatives', 'New/UpperBound/Size', 'New/UpperBound/Divisibility', 'New/UpperBound', 'New']:
    print("   %-32s %4d %6d %7d" % ((sub,) + tree(sub)))
