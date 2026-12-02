# 04. Theorem C (integral forms are long) in geometric form

> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. Read it with
> these corrections of the internal check: (1) the Arakelov form of Theorem C holds for the whole lattice only,
> under the open descent hypothesis; for sub-lattices it is not proved (S6); the combination is not Bost's slope
> inequality (S2); (2) the explanation of the cancellation of the main terms is an identity on rungs together with
> readings of Imports whose proofs were not read, not a theorem on the cause (M8); (3) the attainment statement is
> for a regular family and main pairs, up to a stated factor, and the count quoted from the reader's edition was
> not checked (M6).
> The internal check (`REFEREE.md`) did not read or correct this note; where it differs from the manuscript
> (`tex/main.tex`, `Geometric_Form_Of_The_Argument.pdf`), the manuscript holds. `short-proof/tex/...` is the folder
> `papers/short-proof/tex/` of this repository; `memcap.sh` is a memory-cap wrapper that is not part of this folder.
> The text below the line is as written on 2 December 2026, apart from the path and reference edits recorded in
> `papers/RELEASE_NOTES_V3.md`.

---

Date 2026-12-02. Line 4 of the crux study. Nothing was committed; nothing outside the folder of this study was written.

This file does not say that the Riemann Hypothesis is proved. "Lean: name" means that grh-lean (commit 72fead10) contains a declaration of that name whose statement was read in the Lean file and is quoted or paraphrased here; its authors report machine checks only, and no referee report has been published.

Sources read. Reader's edition `short-proof/tex/p07.tex` (subsections on Theorem C, the lift and its norm, the exchange identity, one square, square law, triangles, moduli, the norm of a chain; the list of statements of the auxiliary forms), `p08.tex` (tested forms, comparison operator, Hecke values in full; the gluing map by its statements), `p09.tex` (conclusion, twisting theorem, the list of statements), `p10.tex` by its role only. Lean, read as text, nothing built or run: `New/Determinant/Twist/{FitTwists,LongForms}`, `New/Reduction/Lattices/{Heights,TwistedLattice}`, `New/Reduction/{MainInequality,PrimeSums}`, `New/Reduction/Data/AdmissibleData` (amounts), `New/UpperBound/Size/{ShortColumns,Estimates}` (prime sums), `New/Congruences/FitTwistsExist` (head note, budget lemmas), `New/Congruences/FirstOrder/TraceRelations` (constants), `New/Congruences/GaloisRepresentations/SelmerHypotheses` (`twistError`), head notes of `New/Derivatives/{FormalGroup/Exponent,Divisibility/Count,Sharpness/OneCurve,Sharpness/BoundAttained}`. Owner's side: an earlier working note of the author (not published), `geometric-v2/notes/SUB_LADDER_SCOPE.md`, a further unpublished working note of the author (a remark on Bost and Stepanov). Not opened: the unit readings G035-G057 beyond their titles and counts in `units.json`; the Lean proofs in `New/Determinant/{Exchange,AuxiliaryForms}`, `New/OneLift/ComparisonOperator`, `New/Congruences/{FirstOrder,Selmer,LocalLoss,Lifting}` beyond head notes and the statements quoted in the reader's edition.

Labels (binding): THEOREM (proved here or exact reference), IDENTITY (verified numerically, digits or range stated), IMPORT (named Lean statement, checked against the Lean file), ANALOGY (with the place where it breaks), OPEN, REFUTED.

Checks (exact rational arithmetic, run under `memcap.sh 8`): `checks/check_04_rungs.py`, `checks/check_04_katz_rate.py`.

Not repeated here: the intertwiner normalising factor as the source of the main-term cancellation, the reach of the twistor reading, surface tension (all refuted earlier). The bundle language for the combination of A, B, C is the subject of line 1 (`01-slopes.md`); Section 2 below states only what is specific to Theorem C.

## 0. Result

| # | objective | label | verdict |
|---|---|---|---|
| a1 | Theorem C is a product-formula (slope) inequality for one Gram determinant | THEOREM (restatement of IMPORT `TwistedLattice.covolume_add_index_nonneg`, `Data.integral_forms_long`; 6-line proof in 2.2) | yes, with one twist for each prime; in the sup-over-conjugates form of the degree, not the averaged Arakelov degree |
| a2 | the determinant is "a nonzero algebraic number times explicit periods" | IMPORT (five named identities composed in 2.3) | `Z(1)/Z(theta)` = (unit at l) x (ratios of ramified Hecke values) x (m compression determinants) x (m k d ratios of squared norms of CM jet vectors = critical Hecke L-values). Non-vanishing: injectivity of every lift. Integrality: three sources, listed in 2.4. No Bloch-Kato formula is used: only "denominator <= Selmer length of a twist chosen for the prime" |
| b1 | determinant of the chain = product of determinants of the single lifts | IMPORT; "multiplicativity of degree in a filtration" is ANALOGY | it is not automatic (the maps are not square); it holds because every unit square of the triangle commutes up to a scalar. The classical statement behind it: the Hecke parameters of a theta lift are those of the source plus a string of `t` Hecke characters |
| b2 | the grid and the `m^2` turns as a bicomplex / parallel transport | bicomplex: REFUTED; parallel transport: THEOREM (tautological restatement) | no differential squares to zero. A diagram on the grid that commutes up to nonzero scalars is a projectively flat transport; the scalar of a unit square has modulus `sqrt(C lValueProd)` |
| b3 | exchange identity = annihilator duality of Grassmannians | THEOREM (definition of `AreMatched`; recorded in an earlier working note of the author, not published) | finite part only |
| b4 | exchange identity = functional equation of a doubling zeta integral | ANALOGY, precise obstruction | it has the shape of the Siegel-Weil first term identity for complementary spaces (`rk V + rk V' = rk W`). The literature proves that identity through Siegel Eisenstein series on quasi-split `U(n,n)`; here `U(W)` has signature `(N - neg, neg)` with `2 neg + 2 <= N`, is not quasi-split, and the data at the tame places are explicit. Not citable |
| c | the Selmer bounds as a known theorem (main conjecture for CM fields, Gross-Zagier) | precise obstruction (4 items in Section 4) | not citable. Gross-Zagier / Zhang: REFUTED as relevant (no central derivative occurs). Main conjectures for CM fields cover rank one, ordinary `l`, `l` large; the proof needs rank up to `r`, every `l`, and the main term sits at the non-split (non-ordinary) `l` |
| d1 | the l-adic main amount of Theorem C is a sum over rungs `l^e`, the same sum as in the gain of Theorem A | IDENTITY (exact rationals, 200 rungs in 4 model systems, 0 failures) + IMPORT (both sides use `Data.localPrimeSumTotal`) | yes. At every prime `l` and every rung `e`: `A(l,e) - C(l,e) = Out(l,e)`, the `nu = l^e` term of the prime sum that the proof bounds. The column part of the gain cancels rung by rung; the long-row part is the output |
| d2 | `denominatorBudget`, `clearingBound`, `lRatioProd` are rung sums of the same kind | REFUTED | they are error terms: valuations of group orders and class numbers, one Legendre sum `v_l((2b)!)` from the crystalline loss, and ratios of height `<= x_1` |
| d3 | one-place rung law in a model CM field | IDENTITY (exact, `n <= 200`, `p` = 3, 5, 13 inert, 11, 23 split, `K = Q(sqrt -7)`) | least valuation of the `n`-th jet of an integral series: `val_p(n) = ceil(gamma_p n) - 1`, `gamma_p = p/(p^2-1) = sum_{e odd} p^-e`, and `0` at split `p` |
| e | compression | counts in Section 6 | restated: 74,855 lines (Theorem C and the lattice layer) organised by one displayed chain (2.5); 1,884 of them (0.98% of `src/New`) stated completely; the determinant spine, 19 declarations / 734 lines, is one identity (C6) plus a table of heights. Proved more shortly: 0 lines beyond that; citable: nothing in `New/Congruences`, `New/Determinant/Exchange` |

## 1. Place and size of Theorem C

Counts from the Lean files (lines; declarations by keyword count):

| folder | lines | decl. | content |
|---|---|---|---|
| `New/Reduction/Lattices` | 1,014 | 64 | heights, colength, twisted lattices |
| `New/Determinant/Twist` | 485 | 25 | regular families, Theorem C |
| `New/Determinant/Norms` | 1,253 | 68 | the lift, its adjoint, its norm |
| `New/Determinant/Exchange` | 8,762 | 273 | exchange identity, one square |
| `New/Determinant/Chain` | 3,432 | 184 | square law, triangle, norm of the chain |
| `New/Determinant/AuxiliaryForms` | 7,775 | 394 | spanning forms with bounded denominators |
| `New/OneLift` | 17,323 | 729 | comparison operator, false lifts, Hecke values |
| `New/Congruences` | 34,811 | 1,445 | Ribet's method, Selmer groups, twists, local loss |
| total | 74,855 | 3,182 | 39.0% of `src/New` (191,998), 15.7% of `src` (477,124) |

`New/Appendix/DiscreteSeries` (4,979 lines) serves `AuxiliaryForms` and Theorem B and is not counted. Units G035-G055 of `units.json` (73,841 lines) are the three folders `Determinant`, `OneLift`, `Congruences`.

## 2. (a) The statement as a product formula for one Gram determinant

### 2.1 The objects (IMPORT)

- `TwistedLattice V T` (Lean: `New.TwistedLattice`): a complex space `V`, an index type `T` of twists with `1`, linear maps `Theta_xi : V -> H_xi` to inner product spaces, in each `H_xi` and for each pair `iota = (l, C = Qbar_l)` a module `L_{xi,iota}` over the valuation ring `O_iota`, a relation "`xi` is allowed at `l`", and for `xi = 1` coordinates in which the inner product has a rational matrix. Axiom `norm_inner_le_one`: for `xi` allowed at `l`, `<phi, phi'>` is integral at `iota` when `phi` is integral at `iota-bar` and `phi'` at `iota`.
- `Z(xi) = det(Theta_xi* Theta_xi)` (Lean: `TwistedLattice.volume`, `volume_eq_det_adjoint_comp`).
- For a family `w` in `V`: `G_xi(w) = det <Theta_xi w_i, Theta_xi w_k>`. Lean (`det_gram_comp`, used in the proof of `covolume_add_index_nonneg`): if `w` is a basis, `G_xi(w) = Z(xi) det<w_i, w_k>`.
- Covolume (Lean: `CovolumeLe y c`): `|sigma G_1(y)| <= e^c` for every automorphism `sigma` of `C` (the conjugates are formed with the rational Gram matrix). Index (Lean: `IndexLe y delta`): numbers `e_l >= 0`, `sum e_l log l <= delta`, and for each `iota | l` a matrix `u_iota` over `O_iota` with `|iota det u_iota| >= l^{-e_l}` whose combinations `sum_k u_ik y_k` are integral at `iota` for all twists allowed at `l` (`PrimePadicIso.Carries`); the matrix does not depend on the twist.
- Height (Lean: `New.HeightLe c y`) of a family `iota -> y_iota`: there are `H != 0`, `alpha`, `h_l >= 0` with `|sigma H| <= e^alpha` for all `sigma`, `|iota(H y_iota)| <= l^{h_l}`, `alpha + sum h_l log l <= c`.
- For the data: `V` = target forms, `d = dim V` (`targetDim`), `Theta_theta` = the chain of `m` theta lifts restricted to the target forms (Lean: `Data.Θ`), `Z(theta)` = `Data.chainDeterminant`.

### 2.2 The slope form (THEOREM; restatement of IMPORT)

Lemma P (product formula; Lean: `HeightLe.nonneg_of_one`, `HeightLe.neg_le_of_norm_map_le`). Let `g != 0` in `C` with `|sigma g| <= e^{c'}` for all `sigma` in `Aut(C)`, and suppose the constant family `g` has height at most `c`. Then `c + c' >= 0`.
Proof (as in Lean). The constant family `1 = g^{-1} g` has height at most `c' + c`: there are `H != 0`, `alpha`, `h_l >= 0` with `|sigma H| <= e^alpha` for all `sigma`, `|iota H| <= l^{h_l}` for all `iota | l`, `alpha + sum h_l log l <= c + c'`. A number with bounded conjugates under `Aut(C)` is algebraic. Let `q` be the norm of `H` from `Q(H)` to `Q`, `n` the degree; at every place `q` is a product of `n` conjugates of `H`, so `log|q| <= n alpha` and `log|q|_l <= n h_l log l`; the product formula for `q` gives `0 <= n (c + c')`.

Theorem C' (slope form of Theorem C). Let all `Theta_xi` be injective, let `theta_iota` be a twist allowed at the prime of `iota`, for every `iota`, and let `w = (y_1..y_n, z_1..z_n')` be a basis of `V`. Then for every `iota`

    G_1(w) = (Z(1) / Z(theta_iota)) * G_{theta_iota}(w),                                  (P1)

and if `y` has covolume `<= c` and index `<= delta`, the `z_i` satisfy `|sigma|`-norms `<= e^{b_short}` and `gamma(xi) Theta_xi z_i` integral, the family `|gamma(theta_iota)|^{-2}` has height `<= b_denom` and `Z(1)/Z(theta_iota)` has height `<= b_vol`, then

    0 <= c + 2 delta + n'(b_short + b_denom) + b_vol.                                      (P2)

Proof (the Lean proof, 50 lines, in six lines). (P1) is `det_gram_comp` twice. `G_1(w) != 0` since `Theta_1` is injective. By `norm_inner_le_one`, `|iota(conj(det u') G_{theta_iota}(w) det u)| <= 1` for matrices `u`, `u'` carrying `Theta w` into the vectors integral at `iota`, `iota-bar`; with the index matrices on `y` and the scalars `gamma` on `z` this bounds the height of `|gamma|^{2n'} G_{theta_iota}(w)` by `2 delta`. By (P1) and the height calculus the constant `G_1(w)` has height `<= 2 delta + n' b_denom + b_vol`. Hadamard for the block of `z` gives `|sigma G_1(w)| <= e^{c + n' b_short}`. Lemma P.

Theorem C (Lean: `Data.integral_forms_long`) is (P2) with `b_vol = d (b + f a log^4 b - h_main)` (Section 2.3), `n' <= 4 d / b^2`, `b_short = 2 x_1^2 b^2`, `b_denom = b`:

    d (h_main - 3 f a log^4 b) <= c + 2 delta       for every independent family y of n >= (1 - 4/b^2) d target forms.

Reading in the geometry of numbers. Write `T` for the lattice of target forms that are integral at every `iota` (for all allowed twists), with the hermitian norms `||Theta_1 . ||_sigma`. For a family `y` in `V`, `c + 2 delta` bounds `log covol^2` of `T` intersected with the span of `y` (the index is that of `O y cap T` in `O y`). So Theorem C says: every sublattice of `T` of rank `n >= (1 - 4/b^2) d` has `log covol^2 >= d (h_main - 3 err)`, in the sup-over-conjugates form. For `n = d`: `deg-hat(T) <= -(d/2)(h_main - 3 err)`.

- Exact: (P1), (P2), and the statement on sublattices (THEOREM; they are the Lean statements).
- ANALOGY for the words "Arakelov degree" and "slope inequality": (i) Lean uses the supremum over all `sigma` in `Aut(C)` and all `iota`, never the average over the places of a number field; the averaged degree is at most the sup form, so the inequality for the averaged degree follows, but the proof never forms it. (ii) The norms at the finite places come from the twist `theta_iota`, those at the infinite places from the twist `1`; the two are compared by the global number `Z(1)/Z(theta_iota)`, which plays the role of the height of the evaluation map in Bost's slope inequality. In Bost's method the height of an evaluation map is bounded by operator norms; here the determinant of the map is computed (2.3). (iii) The guide's remark that the original construction controls errors by Bost's slope inequality is consistent with this; the Lean head note cites Bost 2001 and Laurent 1994 for the device and Gaudron and Bombieri-Gubler for heights.

### 2.3 The determinant as a product of L-values and periods (IMPORT, composed)

For every `m`-fold twist `theta` with modulus `Q`, `N = NmQ(theta)`:

    Z(theta)/Z(1) = ( N^{e/2} prod_{0<i<j<=m} q_{i,j}(theta) )^d * prod_{j=1}^m Z_j(theta)/Z_j(1)                    (C1)
    Z_j(theta) * Delta_j(theta^j) = C_j * rho_j(theta^j)^d,      rho_j = hv_j(theta^j)/hv_j(1)                        (C2)
    hv_j(theta) = N^{e_0} ( prod_{a in A_j} ratio_{p_a}(theta) * prod_{b in B_j} ratio_{q_b}(theta, s_b) )^2 hv_j(1)  (C3)
    ratio_p(theta) = |L^{S u Q}((nu theta)^{-1}, z)| / |L^S(nu^{-1}, z)| = alg_p(theta)/alg_p(1),
                     alg_p(theta) = ||phi_{p,theta}||^2 / N^{2z-1}                                                   (C4)
    q_{i,j}(theta) = prod_{z=1}^t |L^{S u Q}((mu_j/mu_i)^{-1} theta^{-(j-i)}, z)| / |L^S((mu_j/mu_i)^{-1}, z)|       (C5)

Lean names: (C1) `Data.exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq`; (C2) `Data.IsComparisonOperator.exists_normDet_sq_mul_det_eq` with `Data.isComparisonOperator_comparisonOp`; (C3) `Data.exists_heckeValueProd_eq_mul_prod_ratio` (`#A_j = k/2` main pairs, `#B_j = 5m` ramified pairs); (C4) `Data.CriticalPair.ratio_eq_algPart_div`, from `LValueData.inner_trivialLift_self_eq_L` (the squared norm of the theta lift of a character of `U(1)` to the definite `U(2z)` is a constant times the partial Hecke L-value at `z`); (C5) `Data.lRatioProd`, `Data.quotientRatio`. Here `Z_j` = `Data.liftDeterminant`, `Delta_j(theta)` = the determinant of the compression of the comparison operator to the space of lifts (`Data.liftCompression`), `phi_{p,theta}` = the scaled lift `CriticalPair.trivialLift`, a vector of jets of theta functions at CM points of order `c_tau - z` at the place `tau`, with `c_tau - z` in `[kappa_tau, kappa_tau + x^42]` for a main pair.

Composed, for the twist `theta_iota` at `iota` (all powers of `N` are units at `iota`):

    Z(1)/Z(theta) = (unit at l) * [prod_{i<j} q_{i,j}]^{-d} * prod_j [prod_{B_j} ratio_{q_b}]^{-2d}
                    * prod_j Delta_j(theta^j)/Delta_j(1)
                    * prod_{j=1}^m prod_{a in A_j} ( ||phi_{p_a,1}||^2 / ||phi_{p_a,theta^j}||^2 )^{2d}.                (C6)

The last factor has `2 d m (k/2) = d m k` quotients of squared norms of CM jet vectors. The heights (Lean: `Data.heightLe_inv_ratio`, `Data.heightLe_inv_heckeValueProd_div`, `Data.heightLe_liftDeterminant_ratio`, `Data.heightLe_chainDeterminant_one_div`):

| factor of (C6) | number | height of each | source of the bound |
|---|---|---|---|
| ramified ratios (in `q_{i,j}` and `B_j`) | at most `d (t m^2 + 10 m^2)` | `x_1` | twisting theorem (P9), clause (3) |
| `Delta_j(theta^j)/Delta_j(1)` | `m` | `d (3 A_0 + r B)` | integrality of the comparison operator; `ClearsProjection` (P9) |
| jet-vector quotients | `d m k` | `6 B - h_dir` | four factors, below |

with `B = f a log^3 b/(m k)` the denominator budget. The four factors of one jet-vector quotient (proof of `heightLe_inv_ratio`):

    ratio_p(theta)^{-1} = N^{2z-1} * ||phi_1||^2 * <pr Xi, pr Xi'> * rho^{-2} * rho^2 / (<Xi, phi_theta> <phi_theta, Xi'>)

1. `||phi_1||^2`: height `<= B - sum_tau s_inf(kappa_tau)`. Archimedean: all conjugates over `K` are compared with those of a pair with empty row by the Galois law for jets (`LValueData.map_trivialLift`); the logarithms differ by `sum_tau s_inf(c_tau - z)`, `s_inf(j) = log j! + j log(M/Omega)`.
2. `<pr Xi, pr Xi'>` for test forms: `|iota(.)| <= e^{gamma_l}`, `sum gamma_l <= B` (the clause `mainPair` of `HasDenominatorsLe`; Selmer group of a character).
3. `rho^{-2}`, `rho` the ratio of a ramified pair on a block of rank 4: height `2 x_1`.
4. `rho^2/(<Xi,phi><phi,Xi'>)`: `|iota <Xi, phi_theta>| >= |iota(c_0 rho)| l^{-F(l)}` for a test form `Xi` built from a Taylor coefficient that attains the divisibility bound (`Data.exists_isTestForm_le_norm_inner_trivialLift`, from `Data.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`); exponents `2 F(l) log l`, `sum_l 2 F(l) log l <= sum_tau s_fin(kappa_tau, tau)` with equality when all primes below `x_1` are included (`Data.sum_localPrimeSumTotal_mul_log_le`).

Sum: `4 B + 2 x_1 - h_dir`, `h_dir = sum_tau (s_inf(kappa_tau) - s_fin(kappa_tau, tau))` (`Data.directionAmount`), and `h_main = m k h_dir`.

So the main amount of Theorem C is: `d m k` times the height of one quotient `||phi_1||^2/||phi_theta||^2`, whose archimedean part is the size of a CM jet of order `kappa` (factorial times a power of the Chowla-Selberg period `Omega`) and whose `l`-adic part is the exact divisibility `2 F(l)` of that jet. By (C4) the same number is the height of `|L^S(nu^{-1}, z)| / |L^{S u Q}((nu theta)^{-1}, z)|`.

### 2.4 What guarantees non-vanishing and integrality

Non-vanishing of `G_1(w)`, `Z(xi)`, `Z_j`, `rho_j`:
- `Theta_xi` is injective for every twist (Lean: `Data.lowerChainAtLevel_injective`, from `Exchange.IsTriangle.eq_zero_of_weightedChain_eq_zero` and `Data.singleLift_injective`); each `Z` is a positive real (`chainDeterminant_pos`, `liftDeterminant_pos`).
- the scalars of the squares are nonzero because `C lValueProd != 0` (Lean: `Exchange.exchange_identity`, clause (b)): the Hecke values are taken at real points `z >= 1` of characters of nonzero weight.
- `rho_j(theta) != 0` (first clause of `Data.IsComparisonOperator`).

Integrality at `iota | l`, for a twist of modulus prime to `l`:
- products of integral forms are integral (`norm_inner_le_one` for the target lattice): class sums with stabiliser orders dividing `chosenGroupOrder`;
- the comparison operator preserves integral forms (clause 4 of `IsComparisonOperator`; tight frames) and its conjugates at the twist `1` are bounded (clause 5);
- the projection to the lifts has bounded denominator: `ClearsProjection iota theta j beta` (an operator `Lambda` on the space `R` of lifts with `|iota det Lambda| >= e^{-dim R r beta}` such that `Lambda pr_R y` is integral for `y` integral and orthogonal to the false lifts). This is the only place where Galois representations enter the determinant.

Why a twist for each prime. At a fixed `l` the untwisted projection can have a large denominator (a congruence between a lift and a non-lift), and the untwisted `Delta_j(1)`, `||phi_1||^2` can be divisible by `l`. A statement of Bloch-Kato type would equate these valuations with lengths of Selmer groups and valuations of L-values. The proof uses neither equality. It uses: (i) denominator of the projection `<=` length of a Selmer group of the twisted main summand, plus explicit errors (Ribet's method to first order; Lean: `Selmer.exists_operator_det_clearingBound`); (ii) for each `l` a twist of `l`-power order, tamely ramified at auxiliary places, for which these Selmer groups have normalised length `<= e_l^tw = (4f+3) r v_l(#GL_{rt}) + 2^{-l}` and for which every ratio of twisted to untwisted Hecke value has valuation `<= e_l^tw` (Lean: `Selmer.exists_mFoldTwist_hasDivisibleSelmerLengthLe`); (iii) Lemma P, in which the infinite places see only the twist `1` because the multiplier `H` of a height does not depend on `iota` (head note of `Heights.lean`). The geometric content of (i) is in Section 4.

### 2.5 The whole of Theorem C in one chain

    0  <=  [ sup_sigma log|sigma G_1(y,z)| ]  +  [ sum_l over iota: index of (y,z) at theta_iota ]  +  ht( Z(1)/Z(theta) )
       <=  [ c + n' b_short ]                 +  [ 2 delta + n' b_denom ]                         +  d ( b + f a log^4 b - h_main ),      h_main = m k h_dir.

Everything in `New/Determinant`, `New/OneLift`, `New/Congruences` serves one of: (C1) [Exchange, Chain]; the completion `z` [AuxiliaryForms, Appendix]; (C2)-(C4) [OneLift]; the existence of `theta` with the three height bounds [Congruences].

## 3. (b) The geometric skeleton

### 3.1 Determinant of a chain = product of determinants of the lifts

IMPORT (C1), with `Theta_theta* Theta_theta = c(theta) c_Q^m R_1(theta) ... R_m(theta)` on the target forms (Lean: `Data.exists_adjoint_chain_comp_eq_smul_rallisProduct`), `R_j` the Rallis operators.

"Multiplicativity of the degree in a filtration": ANALOGY. It breaks at the first step: for non-square maps `det((AB)*(AB))` is not `det(A*A) det(B*B)`; one needs `A*A` on the range of `B`. The Lean proof supplies this by the triangle `F_{i,n}` of spaces with arrows `a` (lifts) and descents `d`:

- IMPORT `Exchange.IsTriangle`, `HasSquareModuli`: `w_n a_{i+1,n} d_{i,n} = (w_{n+2}/conj beta) d_{i,n+1} a_{i,n+1}` with `|beta| = q_{i+1,i+n+2}` up to a power of `N` (`Data.exists_triangleLift_triangleTransposedLift_comm`), and the adjoint law with a scalar of modulus `1` up to a power of `N`.
- IMPORT `Exchange.IsTriangle.exists_inner_weightedChain_eq` (64 lines): the Gram form of the chain of length `n` in row `i` is a scalar times the Gram form of the chain of length `n-1` in row `i+1`, composed with `S_i`; induction gives the product. This is linear algebra and is already short.

Statement in classical terms (THEOREM in the literature for the unramified parameters; ANALOGY as a proof of (C1)): the Satake parameters of a theta lift from `U(W)` to `U(V)`, `rk V = rk W + t`, are those of the source, twisted, together with the string `chi |.|^{(t-1)/2}, ..., chi |.|^{-(t-1)/2}` (Rallis 1982; Kudla 1986, from memory; Lean has the same fact as `DescentPair.hasHeckePolynomial_thetaLift`, `liftHeckeRoot`, and for Galois representations as the "string of powers of the cyclotomic character" in `IsMainSummand`). Hence the standard L-function of the `(j-1)`-st lift twisted by `mu_j` is that of the source times `prod_{z=1}^t L(z, mu_j/mu_i)`, and the Rallis inner product of the `j`-th lift applied to it gives `R_j` times the string: the `q_{i,j}` of (C5) are these strings, in ratio twisted to untwisted. Where it breaks as a proof: Lean's Rallis inner product formula is a convergent series (`rallis_inner_product_cosetTerm`), not a product of local zeta integrals; a proof through L-functions needs the local doubling integrals at the chosen places and at `Q` for the specific tame data. The Lean device `HasAbsUpToNormPower` (the scalar is known up to `C N^k`) avoids them. Whether a proof through local integrals would be shorter than `Chain` (3,432 lines) plus `Exchange` (8,762): OPEN; no reference computes the needed local integrals for these data.

### 3.2 The grid and the `m^2` turns

- Bicomplex: REFUTED. No map in the triangle or in the two grids squares to zero; arrows and descents are theta lifts and transposed lifts, and their composites are nonzero (they compute the Gram forms).
- Parallel transport: THEOREM (tautological). A diagram of inner product spaces on the vertices of a planar grid whose unit squares commute up to nonzero scalars assigns to two lattice paths with the same ends composites that differ by the product of the scalars of the squares between them. Lean uses exactly this: `TwoGridPath.turn_induction` (a path is moved from the first path to the last by elementary turns), `Data.Corner.IsTurn.exists_isPathDatum`, `Data.exists_transfersPeriods_off_diagonal`; the scalar of the turn `(i,j)` has modulus `turnRatio i j` up to a power of `N` (`Data.exists_squareLaw_grid_hasAbsUpToNormPower`), and the product over the `m^2` turns is the modulus of `gamma_theta` in `Data.exists_span_isAuxiliaryForm_eq_top`. The square scalars are not a curvature in any further sense: each is `|c|^2 = C lValueProd(places, nu, t_0)`, a product of `t_0` squared Hecke values (`Exchange.exists_sum_pairLift_comp_pairTransposedLift_eq_smul`).
- In the owner's terms: the triangle and the grids are not the twin ladder (rungs are not prime powers; an earlier working note of the author, not published). No change to that verdict.

### 3.3 The exchange identity

IMPORT `Exchange.exchange_identity`: for `rk W = rk V + rk V'`, `rk V = rk V' + 2e`, `neg(W) = neg(V) + neg(V')`, `2 neg(W) + 2 <= rk W <= 2 mu_tau + 2 neg(W)`: the theta integral of the constant from `V` to `W` equals `c` times that from `V'` to `W`, on matched data at the tame places, `|c|^2 = C (prod q_w)^{e^2} prod_{z=1}^e |L^A(nu, z)|^2`, `C > 0` not computed.

- Annihilator duality: THEOREM (definition). `AreMatched`: `Phi` is supported on the rows `a` of `k^{-1}`, `Psi` on the columns `b` of `k`, `k` in `GL_n(O)`; the row space of the first is the annihilator of the column space of the second. Over the finite ring the passage is the Fourier transform of the indicator of a submodule (Lean: `SquareLaw.sum_eq_nextDatum`, `matrixFourier`).
- Functional equation: the Lean proof uses Tate's functional equation in absolute value at real points and constant terms along an isotropic line (recorded in an earlier working note of the author, not published). The classical statement of the same shape is the Siegel-Weil first term identity for complementary hermitian spaces, `rk V + rk V' = 2n` for `U(n,n)` (Kudla-Rallis 1994 for symplectic-orthogonal pairs; Ichino 2004, 2007 and Yamana for unitary groups, from memory; Gan-Qiu-Takeda, arXiv:1207.4709, verified, cited in the Lean head note). There the identity is the functional equation `E(s, Phi) = E(-s, M(s) Phi)` of the Siegel Eisenstein series at the two points attached to `V` and `V'`. ANALOGY; it breaks in two places: (i) those theorems take the theta integrals on the quasi-split `U(n,n)`; the group `U(W)` here has signature `(rk W - neg, neg)` at each real place with `2 neg + 2 <= rk W`, has no Siegel parabolic, and no Siegel Eisenstein series; (ii) the needed statement is for explicit matched data at the tame places with the modulus of `c` known up to a constant independent of the character. Not citable. Whether `c` is a normalising factor of an intertwining operator stays OPEN as in an earlier working note of the author (not published).

## 4. (c) The arithmetic core

What Theorem C takes from `New/Congruences` (Lean: `exists_isRegularFamily`): for every `iota = (l, C = Qbar_l)` an `m`-fold twist `theta_iota` of modulus prime to `l` such that for `1 <= j <= m`:

- (N1) every ramified pair has inverse ratio `|L(nu theta^{+-j})|/|L(nu)|` of height `<= x_1` (family over all `iota`);
- (N2) `ClearsProjection iota theta^j j beta_l` for the lift `W_j -> V_j`, `rk W_j = r`;
- (N3) for each main pair, projections of test forms to the line of the lift of `nu theta^j` to `U(2z)` have products of norm `<= e^{beta_l}`;
- with `sum_l beta_l <= B = f a log^3 b/(m k)`.

Geometric formulation of (N2), (N3): THEOREM (lattice theory, standard). Let `L` be a lattice in a hermitian space `H = Z + Z^perp` with `L cap Z`, `L cap Z^perp` of full rank. Then `pr_Z(L)/(L cap Z)`, `L/(L cap Z + L cap Z^perp)` and `pr_{Z^perp}(L)/(L cap Z^perp)` are isomorphic (the glue group; the congruence module of `Z` in `L`). `ClearsProjection` bounds the length of the `l`-part of `pr_Z(L')/(L' cap Z)` by `dim Z * r * beta_l / log l`, for `L'` the integral forms orthogonal to the false lifts and `Z` the lifts. In slope terms: the sub-lattice `L cap Z` and the quotient lattice `pr_Z L` have degrees that differ by the logarithm of the order of the glue group. The arithmetic statement is that this glue group is controlled by a Selmer group:

- congruence between a lift and a non-lift gives, by Ribet's lattice construction, an extension class of the twisted main summand by a character of the string (Lean: `Selmer.exists_isCommonRibetElement_addVal_le`, `Selmer.ribet_columns`, `Selmer.exists_operator_det_clearingBound`);
- the Selmer group is made short by the twist (Lean: `Selmer.SelmerDatum.exists_length_tiedSelmer_le`, a count of Greenberg-Wiles type with tied auxiliary primes; `Selmer.exists_twistPolynomials`: all twists of `l`-power order unramified outside `Q` are the points `X_v = zeta_v - 1` of one matrix over a polynomial ring);
- above `l` the local condition is crystalline, with an explicit loss (`Selmer.summand_defect_le_at_place`; lifting of crystalline classes in large weight).

Coverage of known theorems (references from memory unless marked):

| candidate | what it gives | what is missing for (N1)-(N3) |
|---|---|---|
| Rubin 1991, main conjectures for imaginary quadratic fields | characters of `K`, `l` not dividing `#O_K^x`; equality of characteristic ideals | the characters here are characters of `E` (degree `2f`, `f >= m^22`) with non-parallel weights (`b` on `Phi_b`, `a/x_1` elsewhere); they are not base changes from `K`. Rank one only |
| Hida-Tilouine 1993-94; Hida 2006-09; Hsieh, J. AMS 27 (2014) 753-862 (verified: divisibility towards the main conjecture for CM fields, `p`-ordinary case, by Eisenstein congruences on `U(2,1)`) | rank one over a CM field, `l` ordinary (primes above `l` split in `E/E^+`), `l` odd and unramified, further hypotheses | (i) the main amount `2 F(l)` lives at the primes that do not split in `K`: these are not ordinary for `E`; (ii) `l = 2`, `l` ramified, `l <= t`; (iii) statements in the Iwasawa algebra; a bound at one finite-order twist needs control and `mu = 0`; (iv) no uniformity in `f`; (v) rank one only |
| Hida 2004, Finis 2006, Hsieh 2012 (non-vanishing of Hecke L-values modulo `p` under anticyclotomic twists) | for (N1): twists of `l'`-power conductor, `p != l'` | the twists here have `l`-power order and are measured `l`-adically; Lean proves (N1) by an elementary lemma on polynomials over `Zbar_l` relative to the untwisted value (`Selmer/RootsOfUnity`), so nothing is needed from this literature |
| Main conjectures for unitary groups (Skinner-Urban for `GL_2`, Wan and others) | (N2) would need the standard L-function of forms on `U(W_j)`, `rk W_j = r` about `x^5`, twisted by characters | no theorem in this rank; and the proof never needs the L-value of the rank-`r` object (the comparison operator of P8 replaces `det R_j` by Hecke values of characters) |
| Bellaiche-Chenevier (generalised matrix algebras), Urban 2001 (lattice construction) | the direction needed: reducibility ideal gives extension classes | (i) residual multiplicity: the string has the characters `cyc^{-e}`, `0 <= e < t = 5r`, which coincide modulo `l` when `l - 1` divides a difference; the theory assumes residually multiplicity free, Lean pays `denominatorError` for it; (ii) lengths are needed with explicit errors at every `l` including `l <= rank` |
| Gross-Zagier, Zhang, heights of Heegner cycles | central derivatives | REFUTED as relevant: the values are critical values at integers `z` in `(m, r]` or `[1, t]` away from the centre, in the range where the Euler product is used; no derivative of an L-function and no cycle occurs |
| Chowla-Selberg; Colmez (abelian CM fields) | the period `Omega` in `s_inf` | this is a library input already (`CMLattice.chowla_selberg`, for one CM curve of `K`); nothing further is needed from this direction |

Verdict (c): precise obstruction. The needed bound is not a known theorem nor a consequence of one, for four independent reasons: rank `r`, non-ordinary `l` (where the main term is), small and ramified `l`, uniformity in the degree. What the proof needs is weaker than a main conjecture in one respect (an inequality `denominator <= Selmer`, and a Selmer group of a twist chosen freely) and stronger in another (every prime, explicit errors summing to `B`). A geometric formulation exists for the statement (glue group of the lifts inside the integral forms; slopes of sub and quotient), not for the proof.

## 5. (d) Rungs

### 5.1 The definitions (IMPORT)

With `w = Data.weight` (`b` on `Phi_b`, `a/x_1` elsewhere), `eps_p = v(pi_p)` (`1/2` at `p = d`, else `1`), `I_p` = odd `e` for `p` inert in `K`, all `e >= 1` for `p = d`, empty for `p` split:

    s_p(y, sigma)  = eps_p sum_{e in I_p} ( y/p^e - w([-p^e] sigma) )_+          Data.localPrimeSum
    F(p)           = sum_sigma s_p(w(sigma), sigma)                              Data.localPrimeSumTotal
    gain(p)        = m ( sum_{tau in Phi_a} s_p(a, tau) + k F(p) )               Data.gain
    s_fin(y,sigma) = sum_{nu <= a} Lambda(nu)(1 - chi_K(nu)) ( y/nu - w([-nu] sigma) )_+     Data.primeSum
    h_dir          = sum_sigma ( s_inf(w sigma) - s_fin(w sigma, sigma) ),   h_main = m k h_dir.

Theorem A divides squared norms by `p^{2 gain(p)}` (`Data.gainExponent`, `invGainFactor`). Theorem C uses at `l` the exponent `2 F(l)` for each of the `d m k` jet-vector quotients of (C6) (Section 2.3, factor 4).

### 5.2 The rung identity (IDENTITY exact; IMPORT for both sides)

For a prime `p` and `e >= 1` put, as coefficients of `log p` per dimension of the target:

    A(p,e)   = 2 m eps_p [e in I_p] ( sum_{Phi_a} (a/p^e - w([-p^e]tau))_+ + k sum_sigma (w_sigma/p^e - w([-p^e]sigma))_+ )
    C(p,e)   = 2 m k eps_p [e in I_p] sum_sigma (w_sigma/p^e - w([-p^e]sigma))_+
    Out(p,e) = m (1 - chi_K(p^e)) sum_{Phi_a} (a/p^e - w([-p^e]tau))_+ .

Then `C(p,e)` is the `nu = p^e` term of the finite part `m k sum_sigma s_fin(w_sigma, sigma)` of `h_main`, and

    A(p,e) - C(p,e) = Out(p,e) = the nu = p^e term of m sum_{tau in Phi_a} s_fin(a, tau).

Proof: `2 eps_p [e in I_p] = 1 - chi_K(p^e)` (three cases). Lean has the summed forms: `Data.primeSum_eq_sum_localPrimeSum`, `Data.two_mul_sum_gain_mul_log`, `Data.sum_localPrimeSumTotal_mul_log_le` (its proof comment: "Enlarge T to all primes below a bound U >= x_1, where equality holds"). Check `check_04_rungs.py`: four model systems of places (`d` = 7, 23, 31, 7; `f` = 8, 32, 16, 96), all 200 rungs `p^e <= a`, exact rationals, 0 failures.

Meaning. On the columns of full height (jets of order `kappa_sigma`) the proof knows the valuation from both sides: at least `F(l)` (divisibility, used in A) and at most `F(l)` for one coefficient (sharpness, used in C). These cancel at every prime and every rung separately, before any summation. The archimedean sizes `s_inf(kappa_sigma)` cancel separately (the same jets, by the Galois law). What is left is the long rows (jets of order `a` at the `a`-places): present in A only, at each rung with the weight `Out(p,e)`. The main inequality `m rem <= error` is the statement that the sum of the `Out(p,e) log p` is at most its expected value plus the errors.

In the owner's terms this applies exactly: a rung is a prime power `p^e`; the term of the rung in the output prime sum is the gain of the long-row jets at that rung, and the rung exists because `x -> conj(x)^{p^e}` carries the place `tau` to `[-p^e] tau` modulo `pi_p` (`SUB_LADDER_SCOPE`, Section 2, M3). New here: the column part of the ladder is common to the upper and the lower bound rung by rung. Not claimed: a decomposition of the archimedean term over rungs (REFUTED in `SUB_LADDER_SCOPE`, item 5; unchanged).

### 5.3 What is not a rung sum (REFUTED for d2)

- `denominatorBudget = f a log^3 b/(m k)`: a number, the allowance.
- `clearingBound l = loc_l + (1 + 2t) e_l^tw + e_l + v_l(#GL_{rt})` (Lean: `Selmer.clearingBound`): `e_l^tw` and `e_l` are valuations of `chosenGroupOrder` and of a bound for odd class groups; `loc_l = 4 f * 10^6 (m/k)(b v_l(M) + v_l((2b)! Pi^{h^3}))` (`sum_defectBound_mul_log_le`). The term `v_l((2b)!) = sum_e floor(2b/l^e)` is a sum over rungs, at every `l` (split or not), of total `log (2b)!`; it is an upper bound for a crystalline loss, of the size of the budget, and has no counterpart in A. The others are not sums over `e`.
- `lRatioProd`, `quotientRatio`, `turnRatio`: products of ratios of twisted to untwisted Hecke values, each of height `<= x_1` by the choice of the twist.

So the valuation budget of Theorem C is: main part `2 m k F(l)` (rung sum, identical to the column part of A), plus errors that are not of this form.

### 5.4 One place, one curve (IDENTITY exact)

Model: `K = Q(sqrt -7)`, `y^2 = x^3 - 35x - 98`, formal parameter `t = -x/y`, additive variable `z`. `val_p(n)` = least `v_p(g^(n)(0))` over `g` in `Z_(p)[[t]]` = `min_{1<=m<=n} v_p(n! [z^n] t(z)^m)`. Lean: `CMLattice.katz_divisibility_limit` and `Divisibility/Count` give `val_p(n) = gamma_p n + O(log n)`, `gamma_p = 1/(p-1) - rho_p = eps_p sum_{e in I_p} p^-e`.

`check_04_katz_rate.py`, `n <= 200`: for `p` = 3, 5, 13 (inert) `val_p(n) = ceil(gamma_p n) - 1` in all 600 cases, `gamma_p = p/(p^2-1)`; `val_p(n) - sum_{e odd} floor(n/p^e)` is in `{0, 1, 2}`; for `p` = 11, 23 (split) `val_p(n) = 0` for all `n`. The closed form `ceil(gamma_p n) - 1` is an observation in the model; it is not in Lean and is not proved here (OPEN; it would follow from the exact valuations of the coefficients of the formal exponential of a Lubin-Tate group of height 2). `p = 7` (ramified; the model has bad reduction) and `p = 2` were not tested.

This is the one-place content of both the gain and the sharpness: the least valuation of a jet is a two-sided, exactly known function of the order, and at one place it has no clip (`u' = u`). The clip `(u/p^e - u')_+` needs two places and was checked only in the Lean definitions (`SUB_LADDER_SCOPE`, checks B, C), not in a model field.

## 6. (e) Compression

| part | lines | geometric statement | status |
|---|---|---|---|
| `Reduction/Lattices` + `Twist/LongForms` | 1,264 | Theorem C' (2.2): product formula for `G_1(w)` with a twist for each prime | restated; the Lean proof is already 50 + 42 lines. A citation of Bost / Gaudron does not replace it: sup over `Aut(C)`, twist for each prime |
| determinant spine: 19 declarations in `Chain/NormOfChain`, `Chain/TriangleNorms`, `Twist/LongForms`, `OneLift/LiftVolumeHeight`, `HeckeValues/{TwistedRatio,TwistedValueHeights}`, `Size/Estimates`, `FitTwistsExist` | 734 | identity (C6) and the table of heights | reorganised into one identity and one table; by hand 1 page |
| `Determinant/Chain` (rest) | 3,192 | transport on the triangle; string of the theta lift | restated; shorter proof OPEN |
| `Determinant/Exchange` | 8,762 | first term identity for complementary spaces; annihilator duality | restated; not citable (3.3) |
| `Determinant/AuxiliaryForms`, `Norms` | 9,028 | none found beyond transport along grid paths | untouched |
| `OneLift` (rest) | 17,001 | L-value = squared norm of a CM jet vector (C4); comparison by a gluing map | (C4) restated; gluing map and false lifts untouched |
| `Congruences` | 34,811 | glue group of the lifts; denominator `<=` Selmer of a twist | restated in 3 sentences; nothing citable (Section 4); must be proved |
| rung identity 5.2 | 26 (one further declaration, `sum_localPrimeSumTotal_mul_log_le`; the others were counted in `SUB_LADDER_SCOPE`) | `A - C = Out` rung by rung | proved by hand in one line |

Totals. Restated geometrically: the 74,855 lines of Section 1 are organised by the chain of 2.5; of these, 1,264 + 734 - 114 (the four spine declarations of `LongForms`, counted twice) = 1,884 lines (0.98% of `src/New`) are stated completely by Theorem C', (C6) and the table of heights. Proved more shortly than in Lean: nothing of substance (the two proofs given here, 2.2 and 5.2, are the Lean proofs). Citable from the literature instead of proved: 0 lines of `New/Congruences`, 0 lines of `New/Determinant/Exchange`. Must be proved in any write-up: (C1) (exchange and triangle), (C2) (gluing), (N1)-(N3).

## 7. The most promising statement, and what stays open

Statement (THEOREM as a restatement of IMPORTs; the two halves are 2.2-2.3 and 5.2). Let `T` be the lattice of integral target forms with the norms of the chain at the twist `1`. Then, in the sup form of the degree and per dimension,

    h_main - 3 err   <=   -(2/d) deg-hat(T)        (Theorem C for n = d: a product formula for one Gram determinant, with a twist for each prime)
    c + 2 delta   <=   n (h_main - m rem + err) + d * indexPerDim   for a family y of n >= (1 - 4/b^2) d forms   (Theorems A, B, Hadamard)
    d (h_main - 3 err)   <=   c + 2 delta   for the same family                                                (Theorem C)

with `h_main = m k h(J_kappa)`, where `h(J_kappa) = sum_tau s_inf(kappa_tau) - sum_l 2 F(l) log l` is the height of the vector of CM jets of order `kappa` (equivalently, by the Rallis formula for `U(1) -> U(2z)`, of a critical Hecke L-value against its twist). At the finite places `h(J_kappa)` is known rung by rung from both sides, and the difference of the two displayed lines is, rung by rung, the output prime sum `m sum_{Phi_a} s_fin(a, tau)` against its expected value.

Open:
1. A proof of (C1) through local doubling integrals (string of the theta lift) shorter than `Chain` + `Exchange`. Needs the local integrals for the tame data; no reference.
2. The closed form `val_p(n) = ceil(gamma_p n) - 1` at inert `p` (5.4) and its two-place form with the clip.
3. Whether the constant `C` of the exchange identity is a normalising factor (as in an earlier working note of the author, not published).
4. The averaged (Arakelov) form of Theorem C': it follows from the sup form; whether it has a direct proof that avoids `Aut(C)` was not examined (line 1).

## References

Verified by web search (existence, title, venue): J.-B. Bost, Algebraic leaves of algebraic foliations over number fields, Publ. Math. IHES 93 (2001) 161-221; J.-B. Bost, Evaluation maps, slopes, and algebraicity criteria, ICM 2006; M.-L. Hsieh, Eisenstein congruence on unitary groups and Iwasawa main conjectures for CM fields, J. Amer. Math. Soc. 27 (2014) 753-862; K. Bannai, S. Kobayashi, S. Yasuda, The radius of convergence of the p-adic sigma function, Math. Z. 286 (2017) 751-781; W. T. Gan, Y. Qiu, S. Takeda, The regularized Siegel-Weil formula (the second term identity) and the Rallis inner product formula, arXiv:1207.4709.

From memory (not verified here; several are cited in the Lean head notes): N. Katz, Divisibilities, congruences, and Cartier duality (1981); K. Rubin, The "main conjectures" of Iwasawa theory for imaginary quadratic fields (1991); H. Hida, J. Tilouine, On the anticyclotomic main conjecture for CM fields (1994); H. Hida, Non-vanishing modulo p of Hecke L-values (2004); T. Finis, Divisibility of anticyclotomic L-functions and theta functions with complex multiplication (2006); M.-L. Hsieh, On the non-vanishing of Hecke L-values modulo p (2012); K. Ribet, A modular construction of unramified p-extensions of Q(mu_p) (1976); K. Prasanna, Integrality of a ratio of Petersson norms and level-lowering congruences (2006); K. Klosin, Congruences among modular forms on U(2,2) and the Bloch-Kato conjecture (2009); B. Mazur, K. Rubin, Ranks of twists of elliptic curves and Hilbert's tenth problem (2010); J. Bellaiche, G. Chenevier, Families of Galois representations and Selmer groups (2009); E. Urban, Selmer groups and the Eisenstein-Klingen ideal (2001); S. Kudla, S. Rallis, A regularized Siegel-Weil formula: the first term identity (1994); A. Ichino, On the Siegel-Weil formula for unitary groups (2007); S. Rallis, Langlands' functoriality and the Weil representation (1982); S. Kudla, On the local theta correspondence (1986); E. Gaudron, Pentes des fibres vectoriels adeliques sur un corps global (2008); M. Laurent, Linear forms in two logarithms and interpolation determinants (1994); P. Colmez, Periodes des varietes abeliennes a multiplication complexe (1993).
