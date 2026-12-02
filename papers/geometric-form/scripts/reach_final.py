"""reach_final.py -- measured reach of tex/main.tex.
Reads grh-lean as text only (nothing is built or run).
Usage: python -I reach_final.py /path/to/grh-lean/grh/src
A declaration runs from its docstring to the line before the next declaration
(the rule of geometric-v2/notes/scripts/count_lines.py and scripts/count_reach.py).
Three classes:
  REPLACED     statement proved in the manuscript (or in the two earlier papers it cites)
               from named lower imports and classical facts;
  REORGANISED  statement restated in geometric form, with a proof in the manuscript that the
               geometric statement is equivalent to it, follows from it or implies it;
               its Lean proof remains an import;
  DESCRIBED    blocks named by a dictionary entry only (no credit)."""
import sys, re, os
SRC = sys.argv[1]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |nonrec )*(lemma|theorem|def|abbrev|instance|structure|class|inductive)\b\s*([^\s:({\[]*)')
def decls(path):
    L = open(path, encoding='utf-8').read().split('\n')
    starts = []
    for i, ln in enumerate(L):
        m = KW.match(ln)
        if m:
            s = i
            while s > 0 and (L[s-1].startswith('omit ') or L[s-1].startswith('@[') or (L[s-1].startswith('variable') and L[s-1].rstrip().endswith(' in')) or (L[s-1].startswith('open ') and L[s-1].rstrip().endswith(' in'))): s -= 1
            if s > 0 and L[s-1].rstrip().endswith('-/'):
                t = s - 1
                while t >= 0 and not L[t].startswith('/--'): t -= 1
                if t >= 0: s = t
            starts.append((s, i, m.group(2), m.group(1)))
    out = {}
    for j, (s, i, name, kind) in enumerate(starts):
        e = starts[j+1][0] if j + 1 < len(starts) else len(L)
        while e > i + 1 and (L[e-1].strip() == '' or L[e-1].startswith(('/-!', 'end ', 'end', 'section', 'namespace', 'variable', 'open '))):
            e -= 1
        out.setdefault(name, []).append((e - s, kind))
    return out, len(L) - (1 if L and L[-1] == '' else 0), len(starts)

def walk(sub):
    for root, _, files in os.walk(os.path.join(SRC, sub)):
        for f in sorted(files):
            if f.endswith('.lean'): yield os.path.join(root, f)

NEW_LINES = NEW_DECL = 0
for p in walk('New'):
    d, nl, nd = decls(p); NEW_LINES += nl; NEW_DECL += nd
print("src/New: %d lines (wc convention), %d declarations" % (NEW_LINES, NEW_DECL))

def count(title, groups, seen=None):
    tl = td = 0
    print("\n== " + title)
    for f, names in groups:
        d, nl, nd = decls(os.path.join(SRC, f))
        if names == 'ALL':
            names = [n for n in d]
        fl = fd = 0; miss = []
        for n in names:
            if seen is not None and (f, n) in seen: continue
            if n not in d: miss.append(n); continue
            for (ln, kind) in d[n]:
                fl += ln; fd += 1
            if seen is not None: seen.add((f, n))
        if miss: print("   MISSING in %s: %s" % (f, miss))
        if f.startswith('New/'):
            tl += fl; td += fd
            print("   %-52s %3d decl %5d lines" % (f[4:], fd, fl))
        else:
            print("   %-52s %3d decl %5d lines  (library, not in the total)" % (f, fd, fl))
    print("   total: %d declarations, %d lines = %.3f%% of src/New lines, %.3f%% of declarations" % (td, tl, 100.0*tl/NEW_LINES, 100.0*td/NEW_DECL))
    return td, tl

seen = set()
EARLIER = [
 ('New/Reduction/MainInequality.lean', ['star_inequality']),
 ('New/Reduction/OneSidedBound.lean', 'ALL'),
 ('New/Reduction/Zeros/Criterion.lean', 'ALL'),
 ('New/Main.lean', 'ALL'),
 ('New/Reduction/PrimeSums.lean', ['lambdaKResidueClass_eq_ite', 'sum_lambdaKResidueClass_mul_posPart', 'sum_aPlaces_lambdaKResidueClass_mul_posPart', 'sum_aPlaces_primeSum', 'sum_log_weight', 'card_aPlaces_mul_mainPrimeSum', 'totalRemainder_eq']),
 ('New/Reduction/Zeros/PrimeError.lean', ['primeRemainder_eq_sum_posPart', 'primeRemainder_eq_sum', 'abs_primeRemainder_exp_le', 'tendsto_sub_mul_logDerivMean', 'tendsto_logDerivMean_residue', 'isPolar_primeRemainder']),
 ('New/UpperBound/Size/Estimates.lean', ['posPart_div_sub_weight_eq_zero', 'localPrimeSum_eq_zero', 'gain_eq_zero', 'localPrimeSum_eq_tsum', 'primeSum_eq_sum_localPrimeSum', 'localPrimeSumTotal_nonneg', 'sum_localPrimeSumTotal_mul_log_le']),
 ('New/UpperBound/Size/ArchimedeanSize.lean', ['two_mul_sum_gain_mul_log', 'mainAmount_sub_add_two_mul_sum_gain', 'jetSize_sub_mainPrimeSum_le']),
 ('New/Derivatives/Divisibility/Count.lean', ['summable_deductionAt', 'mul_tsum_deductionAt']),
]
e_d, e_l = count("REPLACED, earlier papers (geometric-v2 Table 'replaced' and SUB_LADDER_SCOPE), recounted by this script", EARLIER, seen)

NEWREP = [
 ('New/Reduction/Lattices/Heights.lean', ['log_product_formula', 'mono', 'of_mul_le', 'of_le', 'inv_const', 'mul', 'prod', 'pow', 'norm_algebraMap_norm_gen_le', 'nonneg_of_one', 'neg_le_of_norm_map_le']),
 ('New/Reduction/Lattices/TwistedLattice.lean', ['conj_snd_apply', 'norm_place', 'Carries.fromBlocks', 'mem_integralVectors', 'IndexLe.mono', 'IndexLe.of_comp_equiv', 'IndexLe.sumElim', 'indexLe_card_mul', 'toBlocks₁₁_formGram_sumElim', 'toBlocks₂₂_formGram_sumElim', 'map_inner_lift_one', 'CovolumeLe.norm_map_det_gram_le', 'covolumeLe_of_normSqAt_le', 'CovolumeLe.sumElim', 'volume_eq_det_adjoint_comp', 'volume_ne_zero', 'norm_det_mul_det_gram_le_one', 'exists_matrix_elim_mem_lattice', 'norm_pow_mul_det_gram_le', 'heightLe_pow_mul_det_gram', 'covolume_add_index_nonneg']),
 ('New/Determinant/Twist/LongForms.lean', ['mul_completion_cost_le', 'exists_chainDeterminant_one_div_eq', 'heightLe_chainDeterminant_one_div', 'integral_forms_long']),
 ('New/Reduction/ShortAndEnough.lean', ['indexLe_normalizedPoincare', 'five_halves_mul_one_add_log_le', 'exists_le_finrank_iSup_range_normalizedPoincare', 'enough_forms']),
 ('New/Spanning/SecondMoment/FewTranslates.lean', ['hilbertSchmidtNorm_nonneg', 'inner_hilbertSchmidtVector', 'hilbertSchmidtNorm_sq_eq_trace', 'hilbertSchmidtNorm_adjoint', 'adjoint_orthoProj', 'orthoProj_comp_self', 'hilbertSchmidtNorm_orthoProj_sq', 'hilbertSchmidtNorm_comp_orthoProj_le', 'hilbertSchmidtNorm_orthoProj_comp_sq', 'adjoint_rep_of_unitary', 'inner_hilbertSchmidtVector_translate', 'sq_sum_hilbertSchmidtNorm_orthoProj_comp_le', 'isSpread_of_second_moment', 'finrank_sup_range_add_finrank_comap', 'IsSpread.exists_codim_le', 'IsSpread.exists_codim_le_max', 'IsSpread.exists_few_le_finrank_iSup_range', 'finrank_biSup_map_le', 'finrank_biSup_range_le']),
 ('New/Spanning/SecondMoment/PositiveType.lean', ['inner_sum_sum_eq_card_mul']),
 ('New/Spanning/SecondMoment/SpanningTheorem.lean', ['targetDim_mul_sum_hilbertSchmidtNorm_sq_le', 'isSpread_goodPoincare']),
]
n_d, n_l = count("REPLACED, new in this manuscript (statements proved in Sections 2-5)", NEWREP, seen)
print("\nREPLACED, union: %d declarations, %d lines = %.3f%% of src/New lines, %.3f%% of declarations" % (e_d+n_d, e_l+n_l, 100.0*(e_l+n_l)/NEW_LINES, 100.0*(e_d+n_d)/NEW_DECL))

REORG = [
 # definitions restated exactly in the dictionary
 ('New/Reduction/Lattices/Heights.lean', ['PrimePadicIso', 'HeightLe']),
 ('New/Reduction/Lattices/TwistedLattice.lean', ['conj', 'place', 'integers', 'Carries', 'conjAut', 'TwistedLattice', 'integralVectors', 'IndexLe', 'conjCoord', 'normSqAt', 'CovolumeLe', 'volume']),
 ('New/Reduction/IntegralTargetForms.lean', ['targetLattice', 'mem_integralVectors_targetLattice', 'normSqAt_targetLattice', 'volume_targetLattice', 'injective_lift_targetLattice']),
 # Theorem A: imports of the geometric form (A)
 ('New/Reduction/ShortAndEnough.lean', ['span_short_integralRamified_eq_top', 'indexLe_of_mem_image_normalizedPoincare', 'normalizedPoincare', 'integralRamified', 'range_normalizedPoincare', 'targetDim_pos']),
 # Theorem B: imports of the frame form (B)
 ('New/Spanning/SecondMoment/FewTranslates.lean', ['IsSpread', 'IsNearIsometry']),
 ('New/Spanning/SecondMoment/SpanningTheorem.lean', ['targetDim_le_card_mul_besselDegree_mul_mass', 'isNearIsometry_e₀_comp_scaledPoincare', 'sum_hilbertSchmidtNorm_scaledPoincare_sq_le', 'comap_scaledPoincare_eq_comap_goodPoincare']),
 ('New/UpperBound/Size/ShortColumns.lean', ['le_finrank_ramifiedSourceForms', 'f_div_N_sub_one_le']),
 # Theorem C: imports of the degree form (C)
 ('New/Determinant/Twist/LongForms.lean', ['IsAuxiliaryForm', 'exists_span_isAuxiliaryForm_eq_top', 'HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio', 'exists_hasSmallRatios_heightLe_liftDeterminant_div']),
 ('New/Determinant/Chain/NormOfChain.lean', ['exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq', 'HasSmallRatios.heightLe_inv_rpow_mul_prod_quotientRatio']),
 ('New/Determinant/Twist/FitTwists.lean', ['HasSmallRatios']),
 ('New/Reduction/PrimeSums.lean', ['mainAmount', 'mainPrimeSum', 'totalRemainder', 'mainAmount_nonneg']),
]
r_d, r_l = count("REORGANISED (restated, relation to the Lean statement proved; Lean proof still imported)", REORG, seen)

print("\n== blocks whose only role is to prove the reorganised imports (DESCRIBED; no credit)")
def folder(sub):
    tl = td = 0
    for p in walk(sub):
        d, nl, nd = decls(p); tl += nl; td += nd
    return tl, td
for name, subs in [('Theorem A: New/Derivatives + New/UpperBound', ['New/Derivatives', 'New/UpperBound']),
                   ('Theorem B: New/Spanning', ['New/Spanning']),
                   ('Theorem C: New/Determinant + New/OneLift + New/Congruences', ['New/Determinant', 'New/OneLift', 'New/Congruences']),
                   ('New/Appendix', ['New/Appendix']), ('New/Reduction', ['New/Reduction'])]:
    tl = td = 0
    for s in subs:
        a, b = folder(s); tl += a; td += b
    print("   %-62s %6d lines %5d decl  %.1f%%" % (name, tl, td, 100.0*tl/NEW_LINES))
print("\nSUMMARY")
print("   REPLACED   earlier %d/%d (%.2f%%), new %d/%d (%.2f%%), union %d/%d (%.2f%%)" % (e_d, e_l, 100.0*e_l/NEW_LINES, n_d, n_l, 100.0*n_l/NEW_LINES, e_d+n_d, e_l+n_l, 100.0*(e_l+n_l)/NEW_LINES))
print("   REORGANISED %d declarations, %d lines (%.2f%%)" % (r_d, r_l, 100.0*r_l/NEW_LINES))
print("   REPLACED + REORGANISED %d declarations, %d lines (%.2f%%)" % (e_d+n_d+r_d, e_l+n_l+r_l, 100.0*(e_l+n_l+r_l)/NEW_LINES))
