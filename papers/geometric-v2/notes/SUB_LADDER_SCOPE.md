# SUB_LADDER_SCOPE: can the ladder carry the argument of "derivatives that count primes"?

Date 2026-11-29. Scoping study. Nothing in `geometric-v2/main.tex` or its sections was edited; nothing was committed.

Note of 2026-11-30: the two pages were folded into the paper as Section 8 (`sections/05c-subladder.tex`), see `CHANGES.md`. The text below is the study as written on 2026-11-29; where it says that the paper was not edited, that describes the state on that date.

This file does not say that the Riemann Hypothesis is proved. "Lean: name" means that grh-lean contains a declaration of that name with the statement quoted; its authors report machine checks only.

Sources read. Reader's edition `short-proof/tex/p02.tex`: conventions, subsections "normal form and divisibility" and "formal group" in full, the divisibility theorems of the "vacuum" subsection, the statements of "the bound is attained" and the exports; the subsections on the field `E` and on tight frames by their statements only. Lean (read as text, nothing built or run), grh-lean @72fead10: `Lib/CM/FormalGroup/PrimeNotation`, `Lib/General/NumberTheory/ImaginaryQuadraticField` (constants), `New/Derivatives/Divisibility/{Count,NullFrames}` (definitions and the deduction lemmas), `New/Derivatives/Sharpness/Cases` (two lemmas), `New/UpperBound/Size/{ShortColumns,Estimates,ArchimedeanSize}`, `New/UpperBound/Divisibility/{JetExponent,LocalDivisibility}` (head notes, definitions, main statements; head notes of `ValuationAtNonSplitPrimes`, `ChainValuation`, `ChainDatumExpansion`), `New/Reduction/{PrimeSums,ShortAndEnough}`, `New/Reduction/Zeros/PrimeError`, `New/Reduction/Data/{AdmissibleData,FieldsAndPlaces}`. Owner's side: `geometric-v2/MAPPING.md`, an unreleased working note of the author with its summary and its internal referee report (cited below as "the working note"; its item d1, section 5; points S3, S6 of the report), `geometric-v2/sections/02-framework.tex`, `04-one-sided.tex`. Not opened: the unit readings G005-G018; a further unreleased note; the Lean proofs in `New/Derivatives/{Field,Vacuum,FormalGroup}` beyond the statements quoted in the reader's edition.

Labels (binding): THEOREM (proved here, elementary, or exact reference), IDENTITY (verified numerically, digits stated), IMPORT (named Lean statement), ANALOGY (with the place where it breaks), OPEN, REFUTED.

Scripts: `notes/scripts/sub_ladder_checks.py` (mpmath, 40 digits, run under `memcap.sh 8`; log `sub_ladder_checks.log.txt`; 14 checks, none failed), `notes/scripts/count_lines.py` (log `count_lines.log.txt`). The two pages: `notes/sub_ladder.tex` (builds to 2 pages with `sub_ladder_standalone.tex`; PDF alongside).

## 0. Result

| # | claim | label | verdict |
|---|---|---|---|
| 1 | The ramp `(y/p^e - kappa)_+` is produced by Legendre-type counting with floors | REFUTED as stated | The floors of Legendre's formula are an error term in grh-lean (`f N^3 (1 + log_p B)`), not the ramp. The ramp is `u - min(u, u')`: a minimum of two costs. See section 2 |
| 2 | The linear part of the ramp is "Legendre for zeta minus half Legendre for zeta_K" | THEOREM + IMPORT (`hasSum_gammaPrime`) + IDENTITY (exact) | `gamma_p = 1/(p-1) - rho_p = eps_p sum_{e in I_p} p^-e`, three geometric series, one for each of the ladders of `zeta`, `zeta_K`, `zeta/L(chi_K)` |
| 3 | "The height of a jet is the centred ramp response at a rail" | THEOREM (from the ramp identity and IMPORT `re_logDerivMean_one`) + IDENTITY (1.2e-35) | `s_inf(y) - sum_nu lam(nu)(y/nu - kappa)_+ = -kappa g(log(y/kappa)) + y log(kappa M rd_E/2pi) + mu(y)`. The centring term of the ladder is the archimedean size `log(y!/Omega^y)` |
| 4 | Item (d1) of the working note in ladder terms | IMPORT + THEOREM + IDENTITY (7.5e-37) | `h_main - m rem` = smooth terms minus centred responses at `log x`, `log x1` (long rows) and a masked response at `log(x1/x)` (columns). Section 3.3 |
| 5 | The height splits into local terms along the rungs (product formula read rung by rung) | REFUTED | the regrouped local terms are negative at small inert primes (`h_3 = -604.2` for `d = 7, y = 3000, kappa = 30`) |
| 6 | The ladder carries the divisibility argument | REFUTED for the theorems; the exponent arithmetic only | 5 further declarations, 114 lines of `src/New`; the three inputs of the argument are untouched. Section 4 |

Verdict: (ii), a reformulation of two pages (`sub_ladder.tex`). Not (i): there is no theorem in the ladder's language whose proof would replace a divisibility theorem. More than (iii): items 2 and 3 are exact statements that were not recorded before, and item 3 reaches the archimedean side (the earlier record had identities on the prime-sum side only).

## 1. The chain, with Lean names

Place: `New/Derivatives` (23 files, 12,391 lines), then `New/UpperBound/{Divisibility,Size}`, then `New/Reduction`.

A. One curve, one prime `p` with `chi_K(p) != 1` (`FormalGroup/FrobeniusCongruence`, `Exponent`).
- IMPORT `CMLattice.exists_rescale_theta_eq_pow_mul_one_add_smul`: `theta(pi_p z) = theta(z)^{q_p} (1 + pi_p H)`, `H` integral in `y`. Multiplication by `pi_p` reduces to the Frobenius.
- IMPORT `CMLattice.exists_exponent_tsum`: there is `varpi` with `|varpi| = p^{-rho_p}` and `theta(varpi z) = W exp(c_varpi Xi)`, `c_varpi = varpi^{p+1}/p`, `W`, `Xi` integral, `Xi = sum_{e in I_p°, j} lambda_{e,j} (X^{p^e} X)^{p^j}` modulo `pi_p`; `lambda_{e,0}` a unit for `p` inert, `e` odd.

B. Products along a resolution of the identity (`FormalGroup/ThetaProducts`).
- IMPORT `norm_conj_pow_sub_partner_le`: `iota_p(conj tau(y))^{p^e} = iota_p(([-p^e] tau)(y))` modulo `pi_p`, for `e in I_p°`. This is the partner rule `pr_e tau = (-p^e) tau`.
- IMPORT `Parameters.exists_hasNormalForm`: a theta product times an integral series has the normal form `F(varpi z) = W exp(c_varpi Xi)`, `Xi = sum lambda_{e,j} Gamma_e^{p^j}`, with the couplings `Gamma_e = sum_{tau,i} z_{(tau,i)}^{p^e} z_{(pr_e tau, i)}` (`HasNormalForm`, `coupling`).

C. Jets of the integral vacuum (`Vacuum/*`).
- IMPORT `Parameters.exists_jetSeries_map_eq_thetaProd_pow_mul`, `Parameters.exists_hasNormalForm_jetSeries`, `Parameters.norm_jet_jetSeries_le_pow`: the jet series of standard data is a theta product times an integral series; it has the normal form; its jets are integral.
- IMPORT `Parameters.norm_jetScale_sq`: `|sc_E|^2 = Omega^{-1}`, `Omega = e^{c_CS} 2 pi / rd_E` (`Parameters.bigOmega`, `chowlaSelbergConst`; input `CMLattice.chowla_selberg`).

D. The count (`Divisibility/{NullFrames,NormalForm,Count}`).
- IMPORT `HasNormalForm.norm_coeff_subst_le_one`: if linear forms are substituted so that `pi_p | Gamma_e` for `e <= log_p B`, the coefficients of degree `<= B` are integral.
- IMPORT `exists_newDirection_dvd`: integral matrices `g(tau,h)` make the pairings divisible, with `|pi_p|^{sum ded} <= prod |det g|`; the cost is `deductionTerm = min(t_s/p^e, a'_s' + t_s') + a'_s/p^e + min(l_s/p^e, l_s')`.
- IMPORT `norm_jet_le_of_isHomogeneous`: a jet of degree `B` of an integral series has norm at most `p^{f N^3 (log_p B + 1) - B/(p-1)}` (Legendre for `mu!`).
- IMPORT `mul_tsum_deductionAt`: `eps_p sum_{e in I_p°} sum_tau ded = gamma_p B - pd`, `pd = predictedDivisibility`.
- IMPORT `Parameters.norm_jet_minorProd_le_of_isChargeExponent`, `..._of_charges`, `..._of_hasNormalForm`, `exists_norm_schurJet_le_norm_jet_minorProd`; then `Parameters.norm_jet_minorProd_jetSeries_le`, `Parameters.norm_schurJet_jetSeries_le_of_charges` (`Vacuum/Divisibility`): `|schurJet|_p <= p^{ch - (pd(c°) + gamma_p (B - B°) - f N^3 (1 + log_p B))}`.

E. From one jet to the composite lift (`UpperBound/Divisibility`).
- IMPORT `Data.le_divisibilityBound` (`JetExponent`): `gain(p)/m - collisionSum + ... - loss <= divisibilityBound p j S` for each stage `j < m`. Here `gain(p) = m (sum_{tau in Phi_a} s_p(a,tau) + k sum_tau s_p(kappa_tau,tau))`, `s_p = Data.localPrimeSum`.
- IMPORT `IsWeakChainDatum.gaugeLe_restrictedChain_collisionSum`, `..._of_isFullMark`, `IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow` (exceptional primes, through Hecke operators and `UpperBound/ElementaryDivisors`), `Data.exists_colengthDvd_gaugeLe_compositeLift`, `Data.exists_err_gaugeLe_compositeLift`: on a module of bounded colength the composite lift has valuation at least `gain(p) - err(p)` at every `p`, `sum err(p) log p <= f a log^3 b`.

F. Size and Theorem A (`UpperBound/Size`, `Reduction`).
- IMPORT `Data.weylNormSq_compositeLift_le`: squared norms of conjugates grow by at most `exp(h_main - m rem + 2 sum gain(p) log p + f a log^3 b)`.
- IMPORT `Data.primeSum_eq_sum_localPrimeSum`, `Data.two_mul_sum_gain_mul_log`, `Data.mainAmount_sub_add_two_mul_sum_gain` (identities (G), (H) of the working note), `Data.jetSize_sub_mainPrimeSum_le`, `Data.mul_jetSize_sub_mainPrimeSum_sub_le` (the level `N` absorbs the excess).
- IMPORT `Data.invGainFactor` (`c_B`, the product of `p^{-gain}` rounded), `Data.normSqAt_normalizedPoincare`, `Data.span_short_integralRamified_eq_top` (Theorem A(a): squared norms at most `exp(h_main - m rem + f a log^4 b)`), `Data.indexLe_normalizedPoincare` (A(b)). The prime sum enters the main inequality through `Data.totalRemainder_eq`.

G. The opposite direction (`Sharpness/*`), used in Theorem C.
- IMPORT `CMLattice.katz_divisibility_limit`, `IsCouplingFamily.norm_coeff_pairExponent`, `Data.padicValNat_factorial_sub_min_le`, `Data.leastValLE_twelve`, `Data.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`: some Taylor coefficient has valuation at most `F(p) = sum_sigma s_p(kappa_sigma, sigma)`; this gives `-h_dir` in `Data.heightLe_inv_ratio`.

## 2. The mechanism that produces the ramp and the sum over prime powers

Stated exactly. Three exponents enter the valuation of a jet `mu! [z^mu] F` of degree `B` at a non-split prime `p`.

(M1) Legendre. `v_p(mu!)` is `B/(p-1)` up to digit sums; grh-lean uses `B/(p-1) - f N^3 (log_p B + 1)`. This is the ladder of `zeta` at `p` with a staircase, `v_p(n!) = sum_e floor(n/p^e)`. The floors are discarded into the error term. So Legendre gives the rate `1/(p-1) = sum_{e>=1} p^-e`, not the ramp.

(M2) The radius. After `z -> varpi z` with `v(varpi) = rho_p = eps_p/(q_p - 1)` the series is `W exp(c_varpi Xi)` with `W`, `Xi` integral. `rho_p = sum_e (1 + chi_K(p^e))/2 p^-e`: half the rate of the ladder of `zeta_K` at `p` (THEOREM, three geometric series; IDENTITY exact, check A2). Remark (ANALOGY, not read in the Lean): for a Lubin-Tate group of the completion of `K` at the prime above `p`, `eps_p/(q_p - 1)` is the valuation of the nonzero `pi_p`-torsion points; whether the Lean `varpi` is chosen this way was not checked.

(M3) The couplings. `Xi` is a combination of `Gamma_e^{p^j}`, `Gamma_e = sum z_tau^{p^e} z_{[-p^e]tau}`, `e in I_p°` (odd `e` for inert `p`, all `e` for `p = d`). The exponential `exp(c_varpi Xi)` is integral only if `pi_p | Gamma_e`. After a linear substitution this costs, for each `e` and each place, `eps_p min(u/p^e, u')`: `u` boxes at the source, each at the price `v(pi_p^{1/p^e}) = eps_p/p^e`, or `u'` boxes at the partner place `[-p^e] tau`, each at the price `eps_p` (`deductionTerm`, `exists_newDirection_dvd`).

Total: valuation at least `(1/(p-1) - rho_p) B - eps_p sum_e sum_tau min(u_tau/p^e, u'_{[-p^e]tau})`. With `gamma_p = 1/(p-1) - rho_p = eps_p sum_{e in I_p} p^-e` (IMPORT `hasSum_gammaPrime`; check A1) and `u - min(u, u') = (u - u')_+`, this is `eps_p sum_{e in I_p} sum_tau (u_tau/p^e - u'_{[-p^e]tau})_+`: IMPORT `mul_tsum_deductionAt`; IDENTITY exact on 18 random diagrams in the Lean definitions (check B; for `p = d` the term `e = 0` is the subtracted half-sum of `predictedDivisibility`).

So:
- the sum over prime powers `p^e` is the sum over the couplings `Gamma_e`, and the rung `e log p` exists because `x -> conj(x)^{p^e}` maps the place `tau` to the place `[-p^e] tau` modulo `pi_p` (supersingular reduction; `norm_conj_pow_sub_partner_le`);
- the slope `y/p^e` is the price `1/p^e` of a `p^e`-th root of `pi_p`, summed to the rate `gamma_p` = (rate of the `zeta` ladder) - (half the rate of the `zeta_K` ladder) = half the rate of the ladder with weights `Lambda(n)(1 - chi_K(n))` (check A3: `Lambda - Lambda_K/2 = eps_p [e in I_p] log p`, exact);
- the clip at `kappa` is the capacity of the partner place: a coupling uses `p^e` boxes at the source and one box at the partner, so at most `min(y/p^e, kappa')` couplings fit.

Model computation (THEOREM for the model, check C): for `F(z) = exp(c (z_1/varpi)^{p^e} (z_2/varpi))`, `v(c) = 1/(p-1) - eps_p`, the coefficient `c^k/k!` has valuation `-k eps_p + s_p(k)/(p-1)` (digit sum `s_p`), and the jet along `z_1^{k p^e} z_2^k` has valuation `gamma_p B - eps_p k` up to digit sums (largest deviation found 2.0), `k = min(y/p^e, kappa)`. The same minimum appears in grh-lean's proof that the bound is attained: `Data.padicValNat_factorial_sub_min_le` bounds `v_p(l_tau!) - min(floor((l_tau - n#)/p), l_{[-p]tau})` by `s_p(kappa_tau, tau) + 2 v_p(B_tau)`.

Not Kummer congruences; not values of a formal logarithm as such. The formal group enters through (M2) and through the shape of `Xi` (products `X^{p^e} X` from `Y^{p+1}`, `Y = sum X^{q^j}` the scaled formal parameter).

## 3. From local valuations to one statement about the ladder

### 3.1 The constants (IMPORT)

`jetSize j = log j! + j log(M/Omega)`, `Omega = exp(c_CS) 2 pi / rd_E`, `c_CS = gamma_E - Re L'/L(1, chi_K)`; `mainPrimeSum = a (log(a/kappa-bar) + c_1)`, `c_1 = Re logDerivMean d 1 1`. IMPORT `re_logDerivMean_one`: `c_1 = -1 - c_CS`. Hence `-log Omega = 1 + c_1 + log(rd_E/2 pi)`: the constant that centres the ramp response of the ladder `mu_{d,1}` (weights `Lambda(n)(1 - chi_K(n))`) is, up to `1 + log(rd_E/2pi)`, minus the logarithm of the period.

Check D: `L'/L(1, chi_d)` = 0.0156356899937, -0.422120948038, -0.451157152122 for `d` = 7, 23, 31 (Laurent coefficients of the Hurwitz zeta function; difference quotient agrees to 5e-13; `L(1, chi) = pi h/sqrt d` to 35 digits); `c_1` = -1.56157997491, -1.99933661294, -2.02837281702; `R_1(2e5)` = 1.4e-4, 3.1e-4, -1.1e-3.

### 3.2 The statement (THEOREM, elementary; IDENTITY 1.2e-35)

For a natural number `y >= 1` and a real `kappa > 0`, with `g(t) = e^t R_1(e^t)` the centred ramp response and `mu(y) = log y! - y log y + y` (between `(1/2) log(2 pi y)` and `1 + (1/2) log y`):

    s_inf(y) - sum_nu Lambda(nu)(1 - chi_K(nu)) (y/nu - kappa)_+  =  - kappa g(log(y/kappa)) + y log(kappa M rd_E / 2 pi) + mu(y).

Proof: ramp identity (Lemma 3.2 of the paper), definition of `R_1`, and 3.1. Check E: `d` = 7, 23, 31, `(y, kappa)` = (3000, 30), (20000, 7), (20000, 2500), (517, 517), arbitrary `M`, `rd_E`: largest difference 1.2e-35 at sizes up to 5e5. Example `d = 7, y = 3000, kappa = 30`: left side 58330.2985, ladder term `-kappa g` = -21.646, `mu` = 4.922. The identity is algebraic once `c_1 = -1 - c_CS` is granted; the check tests the bookkeeping of the constants, not a theorem of analysis.

Reading. The archimedean size of a jet of order `y` is the smooth part `kappa (t e^t + c_1 e^t)`, `t = log(y/kappa)`, of the ladder response, plus `y log(kappa M rd_E/2pi) + mu(y)`. Size minus guaranteed divisibility is minus the centred response at the rail `log y - log kappa`, plus terms without primes. The paper's Proposition 5.3 (`totalRemainder_eq`) is the same statement on the prime-sum side for the long rows; what is added is the archimedean half: Stirling's main term and the period are the centring of the ladder.

The factorial as a ladder (the Legendre / von Mangoldt identity `log n! = sum_nu Lambda(nu) floor(n/nu)`): exact, and it rewrites the left side as `sum_p h_p log p + y log(M/Omega)`, `h_p = sum_e (floor(y/p^e) - (1 - chi_K(p^e))(y/p^e - kappa)_+)` (check F, differences 7.5e-37 and 0). REFUTED as a local decomposition of the height: `h_p < 0` at 8 of 430 primes for `d = 7, y = 3000, kappa = 30` (least `h_3 = -604.22`) and at 118 of 2262 primes for `d = 23, y = 20000, kappa = 7` (least `h_5 = -3293`; the non-split primes sum to -29969.4, the split primes to 88757.8, `y log(1/Omega)` = 24221.7 before `y log M`). The factorial in `s_inf` is an archimedean size (the Gram norm of a derivative), and its expansion over prime powers is a regrouping, not a sum over finite places. The place where Legendre's formula acts as a valuation is (M1).

### 3.3 Item (d1) in ladder terms (IMPORT + THEOREM; IDENTITY 7.5e-37)

(H): `h_main - m rem + 2 sum_p gain(p) log p = m #Phi_a s_main + m k sum_tau s_inf(kappa_tau)`. With `Arch` the right side and `Fin = 2 sum gain log p`: `h_main - m rem = Arch - Fin`.

- Long rows (order `a` at the `a`-places). Equality form of `jetSize_sub_mainPrimeSum_le` (THEOREM from 3.1): `s_inf(a) - s_main = a log(kappa-bar M rd_E/2pi) + mu(a)`. So `sum_{Phi_a} (s_inf(a) - s_fin(a,tau)) = #Phi_a (a log(kappa-bar M rd_E/2pi) + mu(a)) - rem`, and `rem = a (#Phi_b (R_{q0}(x) - R_{q0}(x1)) + #Phi_a R_1(x1))` (IMPORT `totalRemainder_eq`): centred responses of the ladders `mu_{d,q0}`, `mu_{d,1}` at the rails `log x`, `log x1`. `Arch` contains `s_main`, not `s_inf(a)`: the difference `m #Phi_a (a log(kappa-bar M rd_E/2pi) + mu(a))` has no primes and is what the level absorbs (`mul_jetSize_sub_mainPrimeSum_sub_le`).
- Columns of full height (order `kappa_tau`). With the two-valued weight (`a/x` on `Phi_b`, `a/x1` elsewhere) only the `b`-places contribute, and `sum_tau s_fin(kappa_tau, tau) = (a/x1) sum_{tau in Phi_b} sum_{nu : [-nu]tau not in Phi_b} Lambda(nu)(1 - chi_K(nu)) (x1/(x nu) - 1)_+`: a response at the rail `log(x1/x)`, restricted at each `b`-place to the rungs that leave `Phi_b` (THEOREM, two lines from the definition).
- Check G, three model systems of places (`d` = 7, 23, 31; `f` = 8, 32, 16; constants of 3.1; not admissible data): (H) 0, 7.5e-37, 0; excess equality 4.7e-38, 2.4e-38, 0; column formula 0, 3.7e-40, 0; at sizes `Arch` = 36579.7, 46920.5, 51323.5, `Fin` = 2718.2, 3667.3, 3302.5.

In ladder terms (d1) says: the exponent of Theorem A is (terms without primes) minus (ramp responses at three rails), and the long-row response is centred by the archimedean size itself. It is bookkeeping on top of two inputs that the ladder does not supply: `Fin` is a lower bound for valuations (section 1, A to E), and `Arch` an upper bound for sizes (`weylNormSq_compositeLift_le`).

## 4. What a ladder formulation would replace, by file

Counts by `count_lines.py` (a declaration from its docstring to the next declaration; this script finds 9,220 declarations in `src/New`, the earlier count was 9,190; lines 191,998).

Already counted in the 33 declarations / 944 lines (0.49%), from the working note, Proposition "fibre decomposition": `Size/Estimates`: `posPart_div_sub_weight_eq_zero`, `localPrimeSum_eq_zero`, `gain_eq_zero`, `localPrimeSum_eq_tsum`, `primeSum_eq_sum_localPrimeSum`; `Size/ArchimedeanSize`: `two_mul_sum_gain_mul_log`, `mainAmount_sub_add_two_mul_sum_gain` (7 declarations, 127 lines by this script).

New, provable by hand from `sub_ladder.tex`:

| file | declarations | lines |
|---|---|---|
| `New/Derivatives/Divisibility/Count.lean` | `summable_deductionAt`, `mul_tsum_deductionAt` | 57 |
| `New/UpperBound/Size/ArchimedeanSize.lean` | `jetSize_sub_mainPrimeSum_le` | 29 |
| `New/UpperBound/Size/Estimates.lean` | `localPrimeSumTotal_nonneg`, `sum_localPrimeSumTotal_mul_log_le` | 28 |
| total `src/New` | 5 | 114 |
| `Lib/CM/FormalGroup/PrimeNotation.lean` (library, outside the 191,998) | `one_sub_chiK_pow_div_two`, `hasSum_gammaPrime`, `hasSum_div_pow_positivePartnerExponents` | 55 |

Used as stated, not replaced: `re_logDerivMean_one_eq_add_re_logDeriv`, `re_logDerivMean_one` (`Reduction/Zeros/PrimeError`, 21 lines).

Can be restated with ramps, not shortened (inequalities with collisions, low columns and losses; the ladder gives no bound for them): `JetExponent`: `partnerTerm`, `sub_le_predictedDivisibility`, `localPrimeSum_add_le_mul_tsum_partnerTerm_add`, `le_divisibilityBound`; `Count`: `predictedDivisibility`, `mul_sum_deductionTerm_le` (6 declarations, 233 lines).

Shares:
- p02 = `New/Derivatives`: 2 of 702 declarations, 57 of 12,391 lines (0.46%). In `p02.tex`: equation (p2-pd) with its two lines of justification and the definitions of `rho_p`, `gamma_p`, `I_p` in the conventions, about 15 of 1,708 lines. No theorem, proposition or lemma of p02.
- `New/UpperBound/Size`: 3 new declarations, 57 lines; with the 7 already counted, 10 of 105 declarations and 184 of 2,171 lines (8.5%).
- `New/UpperBound/Divisibility`: 0 of 258 declarations, 0 of 6,038 lines.
- Whole argument: from 33 declarations / 944 lines (0.49%) to 38 / 1,058 (0.55%). No import of the paper is removed.

What remains, untouched by the ladder:
- the geometry of the CM curve at non-split primes: `FormalGroup/*` (1,914 lines) and the library behind it (Frobenius congruence, formal parameter, the unit `lambda_{e,0}`);
- the field `E`, its primes and Weil data: `Field/*` (1,878 lines);
- the integral vacuum, tight frames, integrality and conjugates of jets, Chowla-Selberg scale: `Vacuum/*` (3,705 lines);
- the linear algebra over `O_p` (change of directions, minors, Schur jets): `Divisibility/NullFrames`, `NormalForm`, and `Count` apart from 57 lines (1,638 lines);
- sharpness: `Sharpness/*` (3,199 lines);
- the composite lift: `UpperBound/Divisibility` (6,038 lines), `ElementaryDivisors` (8,308 lines), `Seesaw`, `Objects`, `Kernels`, and the size bound `weylNormSq_restrictedChain_le`.

## 5. Verdict

(ii): a reformulation worth two pages, written as `notes/sub_ladder.tex` (Lemma "three rates", the passage from the deduction to the ramp, Proposition "height of a jet", Corollary "long rows", and a list of what the ladder does not carry). The paper was not edited.

Why not (i). A full effort would need a theorem of the form "the valuation of a jet at `p` is at least the response of the sub-ladder of `p`", with a proof in which the ladder does work. The ladder is a positive measure on the logarithmic line; its properties in the framework are positivity of the weights, the ramp identity, the transform, and the Gram form of the rails. None of them refers to a power series or to a place of `E`. Each of the three exponents has its own source outside the ladder: (M1) the factorial of a derivative, (M2) the radius of the formal group, (M3) a minimum over two ways of imposing a congruence. The ladder records the outcome: `gamma_p` is its rate at `p`, and the cost minimum turns the rate into a ramp. Reversing the direction (deducing the divisibility from the product formula and the archimedean size) gives only the sum over all `p`, and only for a nonzero number; the proof needs each prime separately, on a lattice of bounded colength, and item 5 of section 0 shows that the regrouped local terms are not local heights.

Why more than (iii). Two exact statements are new relative to `MAPPING.md` section 5: the rate identity (section 2: the three rates are the rates of the ladders of `zeta`, `zeta_K` and `zeta/L(chi_K)`, and the ramp comes from a minimum, not from floors), and the height identity (section 3.2: the centring of the ladder is the archimedean size of the jet through `c_1 = -1 - c_CS`). The second corrects the earlier summary sentence "the identities are all on the prime-sum side": the period and Stirling's main term are on the other side and match the ladder's centring exactly.

OPEN (not pursued; each would be needed before reopening (i)):
1. A statement on the ladder side from which (M3) follows, that is, an object attached to the ladder on which the partner rule `tau -> [-p^e] tau` acts. In the framework the ladder `mu_{d,q}` sees residue classes modulo `q` only through the restriction `n = 1 mod q`.
2. Whether `varpi` of `exists_scaled_formalParam` is a torsion point of the formal group (remark under (M2)); this would make rate (b) a statement about the `zeta_K` ladder with a proof, instead of an equality of numbers.
3. The exact form of `h_dir` for admissible data in terms of `R_q` (section 3.3 gives it as a masked response; grh-lean only bounds it, `directionAmount_mem_Icc`).

## 6. What was not checked

- No Lean was compiled. The Lean statements are quoted from the source text and from the reader's edition; the proofs of sections 1 A to C and G were read in the reader's edition only.
- The model systems of places in check G and the diagrams in check B are not admissible data of grh-lean; the identities checked are algebraic.
- `sub_ladder.tex` uses labels of the paper (`lem:ramp`, `def:remainder`, `prop:remainder`, `sec:framework`); in the stand-alone build they print as "??".
- The count of section 4 is by a text scan, not by Lean's environment.
