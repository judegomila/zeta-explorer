# Referee report on `tex/main.tex` and `SUMMARY.md`

> Released on 3 December 2026 with the manuscript, as part of the record. This is the report of an internal
> adversarial check by a second AI run (Claude), not a report by a person. Paths are those of the released folder
> `papers/geometric-form/`. Since the report the four notes received a dated correction block at their head; their
> text was not otherwise corrected.

Date: 2 December 2026. Internal adversarial check; not an external referee report. The referee did not write the manuscript or notes 01 to 04. grh-lean was read as text at commit 72fead10; nothing of it was built or run. The manuscript does not state in its own voice that the Riemann Hypothesis or its analogue for Dirichlet L-functions is proved; no such sentence was found in `main.tex` or `SUMMARY.md`.

## 1. What was checked and how

- Every THEOREM was rederived by hand: Lemmas 3.2 (calculus of heights), 3.3 (product formula, both forms), 3.4, 3.8; Propositions 3.10 (dictionary), 3.13 (degree), 3.14 (defect); A1, A-section form; frame Lemma, Propositions on tightness, one translate, few translates, rank corollary, Theorem B from its inputs, sharpness; Theorem C' and Theorem C; the main inequality; the rung identity; the glue-group lemma; the period lemma.
- Every Import was compared with the Lean file: `Reduction/MainInequality.lean`, `Reduction/Lattices/Heights.lean`, `Reduction/Lattices/TwistedLattice.lean`, `Reduction/ShortAndEnough.lean`, `Determinant/Twist/LongForms.lean` (all read in full); the statements of `isSpread_of_second_moment`, `IsSpread.exists_few_le_finrank_iSup_range`, `IsNearIsometry`, `isNearIsometry_e₀_comp_scaledPoincare`, `sum_hilbertSchmidtNorm_scaledPoincare_sq_le`, `targetDim_le_card_mul_besselDegree_mul_mass`, `isSpread_goodPoincare`, `le_finrank_ramifiedSourceForms`, `f_div_N_sub_one_le`, `primeSum_eq_sum_localPrimeSum`, `two_mul_sum_gain_mul_log`, `mainAmount_sub_add_two_mul_sum_gain`, `weylNormSq_compositeLift_le`, `log_invGainFactor_le`, `localPrimeSum`, `gain`, `mainAmount`, `totalRemainder`, `primeSum`, `jetSize`, `targetLattice`, `HasSmallRatios`, `heightLe_inv_ratio`, `exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`, `sum_localPrimeSumTotal_mul_log_le`, `exists_scaled_formalParam`, `katz_divisibility_limit`, `directionAmount_mem_Icc`, `ClearsProjection`, `totalRemainder_eq`, `Data.primeRemainder_le`, `eventually_primeRemainder_le_rpow`. About 30 further names cited in the dictionary sections were checked for existence only.
- Scripts rerun under the 8 GB cap, one process each, same results as stated: `slope_toy.py` (8 + 5 cases), `degree_of_divisor.py` (13 checks), `check_04_rungs.py` (200 rungs), `a02_formal_group_checks.py` (450 cases), `check_04_katz_rate.py` with argument 200 (600 cases), `a02_period_product_formula.py` (P1 rel. diff. 1.04e-16; P2 0.56159431 against 0.56157997), `b03_frame_toy.py` (qualitative claims reproduced; figures differ from the stored output although a seed is set), `b03_stationary_toy.py`, `reach_final.py` (output identical to the stored log). Two referee scripts added: `checks/referee_R1_maxslope.py`, `checks/referee_R2_sign.py`.
- Literature: the statement of Bost's slope inequality was checked by a web search against Bost's ICM 2006 survey and lecture notes "Slopes" (Berkeley); existence of Bannai-Kobayashi Section 4 (supersingular case) confirmed. Not opened: the Bourbaki text, Katz 1981, Colmez 1993.

## 2. Direction of every claimed relation to a Lean statement

| manuscript statement | Lean statement | relation found | usable as Import in its place? |
|---|---|---|---|
| Def. of height, twisted lattice, covolume, index | `HeightLe`, `TwistedLattice`, `CovolumeLe`, `IndexLe` | identical | yes |
| product formula, second statement | `HeightLe.neg_le_of_norm_map_le` | identical | yes (proved here) |
| product formula, mean form | none | new, proved; implies the Lean form | not needed |
| dictionary Prop. 3.10 | none | one direction only, under Hypothesis D (not in Lean, open): certificate => lower bound for Arakelov degree; equality only over Q | no; D is open |
| Theorem C' | `covolume_add_index_nonneg` | identical hypotheses and conclusion; proof = Lean proof | yes |
| Theorem C (from inputs) | `integral_forms_long` | identical; derived from 6 Imports + sizes, each identical to its Lean statement | yes |
| "geometric form of C" (certified degree) | `integral_forms_long` | equivalent (unfolding of a supremum) | yes |
| Arakelov form of C (second sentence of the same proposition) | none | different statement: whole lattice only, under D and D3, constant loss + b; neither implies nor is implied by Theorem C | no |
| A1 (certified degree of the span) | A(a), A(b) | implied by them; strictly weaker (stated) | it is derived, not imported: fine |
| section form of A | A(a), A(b) | equivalent, by the rational factor c_B | yes, but no content is added |
| one translate, few translates | `isSpread_of_second_moment`, `exists_few_le_finrank_iSup_range` | identical | proved here |
| Theorem B from inputs | `enough_forms` | identical; derived from Imports identical to Lean | yes |
| frame form (near tight frame) | (H1 for U = S) + (H2) | implied by the inputs; does NOT imply Theorem B | **no** (error S3) |
| main inequality | `star_inequality` | identical | proved here |
| degree identity "= Bost equal-rank case" | `covolume_add_index_nonneg` | only under D + D3, and it is not the slope inequality | **no** (error S2) |

## 3. Errors

Fatal: none. No error invalidates the end-to-end conditional statement or the proofs of Theorem C', Theorem C, Theorem B, the main inequality.

### Serious

S1. **Sign of the prime-sum identity.** The text had `m rem = Arch - h_main - 2 deg D_v` (Analogy on Stepanov, Section "The last step") and "minus twice the degree of the divisor of vanishing" (also in SUMMARY and in note 01, lines 233 and 260). From `mainAmount_sub_add_two_mul_sum_gain` (`h_main - m rem + 2 sum gain log p = Arch`): `m rem = 2 deg D_v - (Arch - h_main)`. The manuscript's own figures decide it (d = 7: 2718.23 - 36579.69 + 34303.13 = 441.67 = m rem; the stated formula gives -441.67). Also `Arch - h_main = m #Phi_a s_main + m k sum s_fin(kappa)` contains a sum over primes; it is not an "archimedean constant". Correction applied: sign, wording (the main inequality is an upper bound for the vanishing, consistent with "zeros against poles").

S2. **Identification with Bost's slope inequality.** Bost's inequality (verified statement): for injective phi, mu_max(E) <= mu_max(F) + h(phi) with operator norms; filtered form with sums of rk * (mu_max + h). What the manuscript proves is the identity deg E = deg F + h(det phi) for an isomorphism, i.e. the definition of the degree through a section of det and the product formula. That is not "the equal-rank case of the slope inequality" (the equal-rank case of the published inequality is the operator-norm bound, which part (b) of the same proposition shows to be too weak). Moreover part (a) was labelled THEOREM without hypothesis although the bundle F^theta exists only under Hypothesis D and (D3) (in Lean the twist depends on iota, not on l). Correction: (a) THEOREM under D and D3 for the degree identity; relation to Bost ANALOGY; verdict (5), SUMMARY and title changed. Term-by-term table added (signs and normalisations checked: 0 = deg F^theta + arch part + finite part; factor 2 on the index because c is the logarithm of a Gram determinant and delta of an index; 3 = 1 (single lifts) + 1 (scalar q^-d, b <= loss) + 1 (completion, b <= loss); 4/b^2 = 2/b^2 (16 eps, eps = 1/(8b^2)) + 2/b^2 (ramified restriction) on the B side, and the largest share that the completion budget 4(2 x_1^2 + 1/b) <= b pays on the C side). All correct.

S3. **Theorem B, wrong direction.** Results table and Import table said "the frame form implies the Lean statement". The frame form (near tightness in Hilbert-Schmidt norm) is equivalent, up to eps vs sqrt(eps), to (H1 for U = S) and (H2) only. Theorem B needs (H1) for all subspaces and the ramified codimension bound. Counter-shape: B = sqrt(s) v u* of rank one with a tight orbit of v gives an exactly tight frame, eps_2 = 0, eps_1 = 0 for U = S, and needs d_0 translates. So the frame form cannot replace the Imports. Correction: tables and SUMMARY reworded; remark added with the example. The proof of Theorem B from Import 5.7 itself is correct (constants checked: b >= 9 suffices for 5 b^-4, 9 b^-4 <= 1/(8 b^2) < 1/16; (5/2)(1 + log(b^2/2)) <= 5 log(1 + 2 b^2); b^-8 * 5 log(1 + 2b^2) <= 2/b^2).

S4. **Sharpness overclaim.** "No reformulation can afford to lose a constant" (main.tex) and "no method that loses a constant can work" (SUMMARY) were not shown. Shown: lower bound (1 - 5 b^-4)^2 #G d_S^2 / d for the second moment (correct), and that the Cauchy-Schwarz route gives share 1/C. Correction: replaced by a remark that proves, with an explicit example, that any argument using only (H1) and a Hilbert-Schmidt or operator-norm bound for the frame operator with constant C > 1 cannot exceed the share 1/C; other methods are not excluded.

S5. **Maximal slope obstruction, incomplete proof.** Part (c) showed that Z(1)/Z(xi) does not determine the ratio of two forms on a line, and concluded that the data "give no bound for the maximal slope of F^theta". The example had no lattice. The conclusion is true for abstract twisted lattices and the referee supplied a complete example (V = C^2, Theta_theta = diag(N, 1/N), Lambda = O^2, theta allowed everywhere: Z(1)/Z(theta) = 1, deg F^theta = 0, a line of degree log N; Theorem C' is an equality on it). For the actual target lattice nothing is shown; labelled OPEN there. Part (d): "must" replaced by "in the arrangement of Theorem C".

S6. **Arakelov form of the upper bound asserted without proof.** After the main inequality: "on the right the Arakelov form is Proposition 3.13 with the completion by auxiliary forms". Proposition 3.13 bounds the degree of the whole lattice; by the manuscript's own remark on supremum against mean an upper bound for the certified degree does not bound the Arakelov degree of a sub-lattice. A proof would need the auxiliary forms in V_K and the scalars gamma(theta_l) in K. Correction: sentence replaced; listed as not proved.

### Minor

M1. Defect proposition: the index is taken in the lattice F^theta of one twist; grh-lean's index is in F = intersection over all allowed twists. The SUMMARY's "exact defect of grh-lean's inequality" claimed more. Remark added; SUMMARY corrected.

M2. Theorem A: D^flat is not explicit (`divisibilityError` is a `.choose`), not effective in general (gain_N = 0, so g_N <= 0; g_l < 0 wherever err_l > gain_l), and SUMMARY dropped "up to a bounded index". The "section form" is multiplication by the rational c_B and adds no content. Remark added; SUMMARY corrected.

M3. Import count: G-A, G-B, G-C, G-S name 19 declarations (2 + 8 + 6 + 3), not 18. Used and not listed: `Space.inner_formRep`, `isCentralProj_e₀`, `sourceFormCoords` (nontriviality of the source), `finrank_source_eq_sourceDim`, `normSqAt_targetLattice`, `volume_targetLattice`, `mem_integralVectors_targetLattice`, `IsAuxiliaryForm`, `HasSmallRatios.coprime`. Caption and Import 5.7(v) added.

M4. Import "prime sums are degrees" (i): hypothesis y <= a and the range p < U, U >= x_1, were missing.

M5. Import "sizes": `Lb >= 128` is not an inequality that Lean states; Lean takes |2 err| <= f a Lb^5 and 4/b^2 <= 1/2 from `le_of_hasLogBound`. It follows from the scale condition; b >= 9 added to the list. Hand arithmetic 88 Lb + 80 <= Lb^2 for Lb >= 128 is correct.

M6. Import "attainment": Lean's `heightLe_inv_ratio` is for a regular family and main pairs; attainment is for degrees in [kappa, kappa + x^42] up to a factor t. The count d m k and the archimedean reading are quoted from the reader's edition, not checked. Qualifiers added.

M7. Identity on Katz's rate (ii): the script's default bound is 110; "600 cases" needs the argument 200 (rerun: passes).

M8. Identity on rungs: tests an algebraic tautology (2 eps_p [e in I_p] = 1 - chi_K(p^e)); C(p,e) is nonzero at 1, 2, 0, 1 rungs of the four models. Verdict (6) "THEOREM: why the main terms cancel" changed to: the rung identity is a theorem; the causal reading rests on Imports whose proofs were not read.

M9. Citations: Bost 1996 annotated ("from memory" for the data; statement checked against the ICM 2006 survey and lecture notes). Bannai-Kobayashi: section exists; the exponent p/(p^2 - 1) was not re-read by the referee (it agrees with the general formula 1/(p-1) - 1/(q-1) for a Lubin-Tate group of height 2, from memory). Katz: content not read by anyone here; the published counterpart claimed in Reach item (4) therefore remains unverified. Colmez: analogy only, and it says where it breaks. The four reasons in Open problem "uniform Selmer bounds" why known main conjectures do not apply are an assessment; no reference is given; uniformity in rank and prime is correctly not claimed from the literature.

M10. Notation: s_p(n) is used for the digit sum and s_p(y, sigma) for the local prime sum. Not changed.

M11. The frame toy sets a seed but its figures are not reproduced digit for digit (stated in the manuscript as "figures vary"); the stored output and the rerun agree qualitatively.

M12. A Unicode subscript in a Lean name does not print with the fonts used; written as `e0`.

## 4. Statements that stand as labelled

Calculus of heights; product formula (both forms); what a height bounds; calculus of certificates; dictionary under D (with equality over Q); degree through one twist for each prime under D + D3 (including equality for totally real or CM K); defect formula over Q (as rescoped); Theorem C' (= Lean); Theorem C from inputs (= Lean, constants checked); frame identity; near-tightness and its partial converse; one translate; few translates (13/32 >= 2/5; count); rank corollary; Theorem B from inputs; lower bound for the second moment and (1 - 19 b^-4) #G deg mass <= d; main inequality; rung identity; glue-group lemma; period lemma (rederived: partial summation gives gamma - L'/L(1, chi_K)); Lubin-Tate one-curve lemma.

## 5. Verdict on the four lines

- **Theorem A.** Restated, equivalently, by undoing a normalisation. Nothing is proved more shortly. The local dictionary (Lubin-Tate scale, Frobenius-twisted form, period constant) is a correct reading of statements, with numerical support in models that are not admissible data.
- **Theorem B.** Proved in full from four analytic Imports plus structural facts; the proof is the Lean proof of about 400 lines in mathematical prose and is correct. The frame form is a corollary, not an equivalent. Sharpness holds in the restricted sense of S4.
- **Theorem C.** Theorem C' and Theorem C are proved in full from six Imports; the proofs are the Lean proofs and are correct. The certified-degree form is an equivalent rewording. The Arakelov form holds for the whole lattice under an open hypothesis.
- **Combination.** Correct, and equal to the Lean proof. It is a comparison of two bounds for one certified degree; under descent, the product formula on a determinant line. It is not Bost's slope inequality. The explanation of the cancellation is an identity plus Import readings.

## 6. Verdict on the reach

The script's counts are reproduced exactly: 191,998 lines and 9,220 declarations in `src/New`; replaced 100 declarations / 1,873 lines (0.98%), of which 38 / 864 from the earlier manuscripts and 62 / 1,009 new; reorganised 44 / 501 (0.26%); together 144 / 2,374 (1.24%).

Qualifications:
1. "Replaced" means a hand proof from lower Imports is on the page. In every new case the hand proof is the Lean proof retold; no proof is shorter in a sense that survives formalisation, as the manuscript says.
2. Location: 1,137 of the 1,873 replaced lines are in `New/Reduction` and `New/Main.lean`. Inside the three blocks that prove A, B, C (180,801 lines, 94.2%): 736 lines replaced (0.41%), of which 241 from the earlier manuscripts (prime-sum identities) and 495 new (389 in `Spanning/SecondMoment`, 106 in `Determinant/Twist/LongForms.lean`); reorganised inside the blocks: 241 lines (0.13%). All are in the files that state or assemble the theorems. The reach into the analytic and arithmetic proofs is 0 lines.
3. Denominator: `src/Lib` (285,088 lines), on which the blocks depend, is excluded. With it: 0.39% replaced, 0.50% replaced and reorganised.
4. The figures 5,700, 1,900 and 1,534 lines in Section "Measured reach" are not produced by the script and were not recounted; the block sizes 34,811, 21,765 (= Frames + MainTerm), 12,194 (= Chain + Exchange) in the open problems were recounted and are right.

So the earlier "about 0.4 to 0.55 percent" becomes 0.98% replaced by the same rule, and the increase is the top assembly layer of Theorems B and C plus the lattice calculus. The 99 percent is reached at the level of 19 named statements and is not shortened.

## 7. Not checked

Proofs of all Imports (the three blocks); notes `01-slopes.md` to `04-theorem-C.md` (not corrected; note 01 carries the sign error S1); the Lean package of the earlier twin-ladder paper (not rebuilt); the J8 lemmas; Hypothesis D for any data; the dictionary of Theorem B's inputs (Gan-Gross-Prasad, relative trace formula, stationary point) beyond existence of the named declarations; the content of Bannai-Kobayashi Section 4, Katz, Colmez, Bost's Bourbaki text; the claims about what the reader's edition says.

## 8. Corrections applied

To `tex/main.tex`: title; results table; verdicts (2), (4), (5), (6), (7); remarks on the defect, on D^flat, on the direction of the frame form, on the scope of sharpness; Imports 4.4(i), 5.7(v), sizes, attainment; the proposition on Bost rewritten with one label for each part, a complete example for (c) and a term-by-term table; the sentence on the Arakelov form after the main inequality; the sign in the Stepanov analogy and in the last step; Import table and caption; reach paragraph; two identities annotated; bibliography annotations; new section "Referee changes". To `SUMMARY.md`: the four bullet points, three items of the achievement lists, and an appended section "Referee changes". PDF rebuilt (27 pages). No finding of the original was deleted; labels were lowered or scopes narrowed.
