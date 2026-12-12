# Key results: assessment of 2 December 2026

This folder records how the list on the site's Key results page (`src/data/key-results.js`) was extended and
re-ranked on 2 December 2026. It continues the two-stage stress test of 21 November 2026
(`research-checkpoints/key-results-stress-test-2026-11-21/`).

The assessment was made by one AI agent. It is not an external or peer review.

## What was done

- The 22 items of the stress test keep the referee's statement, limits and scores. Each now has a one-sentence
  statement and an evidence line in front of the full statement. One score was changed (see "Changes").
- 16 items were added for work released or written from 24 November to 1 December 2026: the documents under
  `papers/` (version 2, 1 December 2026), the Observatory workbenches, and texts in preparation.
- The added items were assessed from the documents each one links to: READMEs, build and checker logs, check
  reports, the sources of the papers. They were **not re-run** and had **no second reviewer**. Their
  "verification" label says what the documents record, not what this assessment reproduced.
- Two added items rest on texts that are not in the repository. They are marked "in preparation", described
  without files, and placed in a tier of their own below the items a reader can check.
- Novelty was read against the other public expositions of the Lean proofs, as listed in the "Related
  expositions" sections of the papers. Where another text did the same thing first, the item says so.

## Importance scale

Levels 1 and 2 are those the stress test used. Levels 3 to 5 were written out before scoring, so that a higher
score has a test.

- **1.** Consequence inside the project only: a restatement of known mathematics in the project’s vocabulary, a display, a recomputation of known facts, or a refutation of the project’s own proposal.
- **2.** A correct statement or artefact that a reader outside the project could use or check, of modest content: known in another form, a formalisation or certificate of a known fact, a replication, an exposition, a conditional or unrefereed value, or a numerical observation.
- **3.** All of: evidence at the level of a machine check or certificate accepted by independent tools; usable by an outside reader as it stands; not available elsewhere in the same form.
- **4.** A new theorem of interest to specialists, with a proof checked outside the project (by machine or by a referee).
- **5.** A result that settles an open question or changes a refereed bound, verified outside the project.

Arbitrariness is unchanged: 1 = canonical, no choices; 5 = an artefact of the project's own choices.

## Outcome

- importance 5: 0; importance 4: 0; importance 3: 0; importance 2: 16; importance 1: 22.
- No item is scored 3 or above. The Lean 4 reduction of the last step of grh-lean (`twin-ladder-lean`) was first scored 3 and is set to 2 on the strict reading, by the owner's decision of 2 December 2026: the deduction is classical, proved by hand elsewhere, and already contained in grh-lean.
- Nothing is scored 4 or 5. No item is a new theorem checked outside the project, none settles an open question,
  and none changes a refereed bound.
- No item gives new information on the location of zeros of ζ.

## Ranked table

| Rank | Item (id) | Direction | Kind | Imp. | Arb. | Assessed | Statement |
|---|---|---|---|---|---|---|---|
| 1 | Lean 4 reduction of the last step of grh-lean (package TwinLadder) (`twin-ladder-lean`) | Compressed routes | machine-checked theorem | 2 | 2 | 2 Dec | From eight imported statements of grh-lean, among them its Theorems A, B and C, a separately written Lean 4 development proves that no Dirichlet L-function vanishes in Re s > 1/2. |
| 2 | Interval certificate for pole-free Weil positivity, support width up to ln 3 (`toeplitz-krein`) | Alternative routes | interval-arithmetic certificate | 2 | 2 | 21 Nov | For h in L²(−a, a) with 2a ≤ ln 3 and ĥ(±i/2) = 0, Weil’s quadratic form with the archimedean term and the prime 2 satisfies W(h) ≥ 8.2045e-4 ‖h‖². |
| 3 | Semilocal Sonine trace identity for S = {∞, 2} (`semilocal-sonine`) | Alternative routes | theorem proved in text, unrefereed | 2 | 2 | 21 Nov | For S = {∞, 2}: Tr(ϑ(f) P P̂_S P) = W_∞(f) + W_2(f) + D_S(f), with an explicit remainder kernel that has logarithmic singularities at ρ = 2^k. |
| 4 | Finite Lee-Yang stage theorem and a Lean formalisation of the circle theorem (`lee-yang`) | Results that stand independently of RH | machine-checked theorem | 2 | 3 | 21 Nov | Lean 4 proofs of the multivariate Lee-Yang circle theorem and of parts (i) to (iii) of a finite stage theorem for Dirichlet polynomials. |
| 5 | Offline build and independent checker runs of grh-lean (`grh-lean-checker-runs`) | Compressed routes | independent checker run | 2 | 1 | 2 Dec | An offline build of grh-lean (commit 72fead10, readable edition) and runs of the official replay tool and three independent checkers report no type-checking error and exactly the three standard axioms. |
| 6 | Prime-sum remainder as a ramp response, and the two-rail form of the Landau step (`ramp-identity-two-rail`) | Compressed routes | machine-checked theorem | 2 | 3 | 2 Dec | The remainder of the weighted prime sum of grh-lean equals the response of the prime-power ladder to a ramp, and the criterion of Landau’s type is proved in a form with two rails. |
| 7 | Reader’s editions of grh-lean: every declaration in prose, quotations checked by program (`readers-editions`) | Compressed routes | exposition | 2 | 2 | 2 Dec | Two expositions of the readable edition of grh-lean: a 386-page account of the argument with 541 numbered statements, and twelve volumes (7,593 pages) with an entry for each of the 23,841 declarations. |
| 8 | Two-rail system and one-channel resonance theory: the same function class (`nucleus-r-function`) | Applying it | model with exact dictionary | 2 | 3 | 2 Dec | The bridge objects built from ξ are, without change, the objects of one-channel resonance theory: m_a = B_a/A_a is an R-function in Wigner’s sense, S_a a collision function and τ_a = 2 Re ξ′/ξ(1/2 + a + it) a time delay. |
| 9 | Maxima law for the time delay (`time-delay-maxima`) | Understanding the zeta function | numerical observation | 2 | 2 | 2 Dec | With κ = (a/π) log(t/2π), the number of local maxima of τ_a per zero is 1 for κ ≲ 0.3 and c(a)/κ, with c → √5/π = 0.7118 as a → 0, for κ ≳ 2. |
| 10 | Zero channels (`zero-traps`) | Results that stand independently of RH | interval-arithmetic certificate | 1 | 2 | 21 Nov | An Arb interval computation certifies that ζ has exactly 1517 zeros with 0 < Im s < 2000, all simple and on the critical line. |
| 11 | Closed form for c_glob (`c-glob`) | Results that stand independently of RH | theorem proved in text, unrefereed | 1 | 3 | 21 Nov | For points on a line moving by dx_k/ds = −2 Σ 1/(x_k − x_j), the gap ratio ρ of a minimal adjacent pair is decreasing whenever ρ < 0.8980208880762338. |
| 12 | Limiting temperature: the expansion of V(a), and a = 1/2 as β = 1 (`limiting-temperature`) | Understanding the zeta function | theorem proved in text, unrefereed | 1 | 2 | 2 Dec | V(a) = ½ Σ Λ(n)² n^(−1−2a) = 1/(8a²) − 0.786575535662… + 6.02404097… a + … for /a/ < 1/4, and 4V(a) is the infinite-height variance of τ_a; a = 1/2 is the limiting inverse temperature β = 1 of the gas whose states are the integers with energy log n. |
| 13 | Vacuum-energy balance: false at one point, an identity at two points (`vacuum-balance`) | Understanding the zeta function | theorem proved in text, unrefereed | 1 | 3 | 2 Dec | For a rail, the balance of vacuum energy against the counting fluctuation is false when the energy is measured from the origin, and is an identity for any point set when it is measured from the rungs. |
| 14 | Single-prime sub-ladders: the archimedean size as a centred ramp response (`sub-ladder`) | Compressed routes | theorem proved in text, unrefereed | 1 | 3 | 2 Dec | Two exact statements relate the jet height in grh-lean’s divisibility argument to the ladder; three stronger readings are refuted. |
| 15 | Rank-one dictionary: exact at bridge thickness 1/2 (`rank-one-thickness-half`) | Understanding the zeta function | model with exact dictionary | 1 | 2 | 2 Dec | At a = 1/2 the two-rail S-matrix equals, up to a sign, one Blaschke factor and the convention k → −k, the scattering coefficient of the Laplacian on the modular surface. |
| 16 | Level statistics: nuclei orthogonal, zeros unitary; Porter-Thomas widths against near-uniform widths (`level-statistics`) | Applying it | numerical observation | 1 | 3 | 2 Dec | The neutron resonances of U-238 are compatible with the orthogonal class (spacing ratio 0.509 ± 0.029) and the zeros of ζ follow the unitary class (0.6000 ± 0.0029 near the 10^12-th zero); nuclear reduced widths are compatible with the Porter-Thomas law, and those of the two-rail system are nearly constant. |
| 17 | From one nucleus to a horizon: the path in mass, with computed neutron-star sequences (`path-in-mass`) | Applying it | model with exact dictionary | 1 | 4 | 2 Dec | The path in baryon number from a nucleus to a horizon has seven stages; the two-rail system has one path parameter, κ, with one smooth crossover and no counterpart of the gap, the maximum mass or the collapse. |
| 18 | Predictions and dictionary rows of the model that failed (`model-negative-results`) | Applying it | negative result | 1 | 4 | 2 Dec | Of the 49 tests added to the nucleus/horizon paper, 3 record a false statement and 9 a refuted one; of nine candidate rows between the prime gas and a gravitating nuclear fluid, three are kept as analogies and none of the three uses the zeros. |
| 19 | Observatory workbenches: twin ladder, uranium-238, horizon (`observatory-workbenches`) | Understanding the zeta function | visualisation | 1 | 4 | 2 Dec | Three interactive workbenches draw the finite ladders, the rails and bridge, the limiting temperature, the vacuum energy, level statistics of heavy nuclides and a horizon model; each states on screen what it is. |
| 20 | Route I: one step of the archimedean argument is not available past ln 2 (`route-i-ln2`) | Alternative routes | negative result | 2 | 3 | 21 Nov | In the Connes-Consani archimedean argument transcribed to S = {∞, 2}, the sufficient condition E∘Q ≤ c /ĝ(0)/² is not available for support width above ln 2. |
| 21 | Riesz-type truncations of zeta have zeros off the critical line (`pole-riesz`) | Results that stand independently of RH | interval-arithmetic certificate | 2 | 3 | 21 Nov | Symmetrised log-Riesz sections of ζ of order 2 have certified zeros off the critical line at height about 8.55·10^11 for five values of N. |
| 22 | Candidate Λ ≤ 0.1758354 (y-transfer with an excision budget) (`y-transfer-01758`) | Alternative routes | computer-assisted candidate, unrefereed | 2 | 4 | 21 Nov | Λ ≤ 0.1758354 as a computer-assisted candidate obtained without assuming RH; unrefereed and conditional on inherited certificates. |
| 23 | Pick positivity for K ≤ 12 and the anchor Hankel-pair rule (`pick-hankel`) | Alternative routes | interval-arithmetic certificate | 2 | 4 | 21 Nov | Real-node Pick matrices of ξ′/ξ(1/2 + x) are positive semidefinite for K ≤ 12, as a consequence of the zero verification to 3·10^12. |
| 24 | Twistor pages (illustration) and a bound for a truncated Hankel operator (`twistor`) | Understanding the zeta function | interval-arithmetic certificate | 2 | 4 | 21 Nov | ‖H_{1/4,L}‖ ≤ 49999/50000 for every 1 < L ≤ 3/2 for Suzuki’s truncated Hankel operator; the twistor pages of the site are illustrations by analogy. |
| 25 | Obstruction map (`obstruction-map`) | Alternative routes | negative result | 2 | 4 | 21 Nov | A table of 234 attempted routes to RH, each with the step where it stops and, where one exists, a function with zeros off the line that satisfies the hypotheses the route uses. |
| 26 | Λ ≤ 0.116091, conditional (`lambda-0116`) | Alternative routes | conditional | 1 | 4 | 21 Nov | Λ ≤ 0.116091488672439 holds if three inputs that are not established hold. |
| 27 | Twin-ladder T3 is a zero-free strip statement (`t3-zero-free-strip`) | Alternative routes | theorem proved in text, unrefereed | 1 | 2 | 21 Nov | The twin-ladder condition T3(a) is the de Branges kernel condition for Ξ(z + ia); it holds if ζ has no zero with Re s > 1/2 + a. |
| 28 | Gaussian convolution of H_0 is the de Bruijn flow at negative time (`gaussian-proxy`) | Understanding the zeta function | numerical observation | 1 | 2 | 21 Nov | Gaussian convolution of H_0 with variance 2τ equals the de Bruijn function H_{−τ}. |
| 29 | Flow-blindness no-go (`flow-blindness`) | Alternative routes | theorem proved in text, unrefereed | 1 | 3 | 21 Nov | Conditions on the profile that are preserved under multiplication by exp(−εu²) cannot imply that all zeros of the cosine transform are real. |
| 30 | The PR-48 residual quantity is the Weil explicit-formula form on one-sided tests (`pr48-weil`) | Alternative routes | theorem proved in text, unrefereed | 1 | 3 | 21 Nov | The PR-48 residual quantity equals the zero side of the Weil explicit formula on one-sided exponential tests. |
| 31 | Anti-bridge reflection and the bridge energy as a square (`anti-bridge-square`) | Alternative routes | negative result | 1 | 3 | 21 Nov | The cutoff bridge energy is a sum of squares exactly when RH holds; the Hankel matrices H0, H1 of ξ are positive definite through order 100. |
| 32 | Bridge shear and bridge energy (`bridge-shear`) | Alternative routes | theorem proved in text, unrefereed | 1 | 3 | 21 Nov | Four identities and one finite certificate for the de Branges kernel K_a of Ξ(z + ia); none concerns the location of zeros. |
| 33 | What binds Λ ≤ 0.2 (`pt-floor`) | Alternative routes | numerical observation | 1 | 4 | 21 Nov | In the Polymath15 criterion the admissible Λ is a function of the verified zero height: 0.20 at X = 5·10^12 and 0.19 at X = 2·10^13. |
| 34 | Zeta on the torus, the sphere and the Klein surface (`observatory-surfaces`) | Understanding the zeta function | visualisation | 1 | 4 | 21 Nov | An interactive display of ζ, ξ and the de Bruijn-Newman heat family on the plane, sphere, torus and Klein surface, with three interval-arithmetic checks. |
| 35 | The last step as relative scattering of two spinor pairs, and an obstruction (`intertwiner-last-step`) — in preparation | Compressed routes | theorem proved in text, unrefereed | 2 | 3 | 2 Dec | The weights of the last step are those of the relative Knapp-Stein coefficient ϱ(s) = Q(2s−1)/Q(2s) of the pair of fields (Q, K), and Q itself is proved not to be a product of intertwiner coefficients. |
| 36 | One open channel in the SYK model against the two-rail system (`syk-open-channel`) — in preparation | Applying it | numerical observation | 1 | 3 | 2 Dec | Within the family "chaotic levels plus M equivalent channels", the two-rail system matches the limit of infinitely many weak channels at fixed total strength, not one channel at any coupling. |
| 37 | Catalan signed ladder: two integral identities (`catalan-ladder`) | Results that stand independently of RH | does not hold | 1 | 4 | 21 Nov | Two integral identities over the unit square are correct; the claimed obstruction to proving Catalan’s constant irrational does not hold. |
| 38 | Hidden-square program and the statement ‖V‖ ≤ 1 (`hidden-square`) | Alternative routes | does not hold | 1 | 5 | 21 Nov | Not established: ‖V_{a,Φ}‖ ≤ 1 for every a > 0 is false (it fails for a ≥ 31.6214), and it is not equivalent to positivity of the shifted kernel. |

## Changes from the list of 21 November

- Added (16): `twin-ladder-lean`, `grh-lean-checker-runs`, `ramp-identity-two-rail`, `readers-editions`, `nucleus-r-function`, `time-delay-maxima`, `limiting-temperature`, `vacuum-balance`, `sub-ladder`, `rank-one-thickness-half`, `level-statistics`, `path-in-mass`, `model-negative-results`, `observatory-workbenches`, `intertwiner-last-step`, `syk-open-channel`.
- Raised: none.
- Lowered (1): `lambda-0116`, importance 2 to 1. Its input H1 (no zero with Re s > 7/8) is a consequence of
  RH, and so is Λ = 0; read beside the formal proof certified on 21 November 2026 the value adds nothing to
  Λ = 0, and without that proof it stays conditional on three inputs that are not established.
- Removed: none. The two items that do not hold stay listed as such.
- Wording: in `bridge-shear`, "equivalent to RH and open" now reads "equivalent to RH". Items that restate a
  condition equivalent to RH carry a note on how they read beside the formal proof.
- Grouping: the items are grouped by the five directions of the README instead of the earlier five headings.

## Not done

- No added item was re-run, and none had an independent referee pass of the kind the 22 earlier items had.
- No literature search was made for the added numerical observations; the items say so.
- Not assessed and not listed: the arithmetic theta geometry package of 20 November 2026, and the Weil
  positivity certificates for support widths 1.3 to 2 of September and October 2026.

## 3 December 2026

Made by one AI agent (Claude) from the documents released on that day (`papers/RELEASE_NOTES_V3.md`); nothing
was re-run and there was no second reviewer. The table above is the list as assessed on 2 December; the current
ranks are in `src/data/key-results.js`.

- `intertwiner-last-step`: its text is released (`papers/intertwiner-form/`, 27 pages). Tier "in preparation"
  to "holds, limited consequence"; rank 35 to 11. Scores unchanged (importance 2, arbitrariness 3). The note now
  says that ten statements are cited from an unpublished working note.
- `syk-open-channel`: the study is Section 18 of version 3 of the nucleus paper (`papers/nucleus-horizon/`).
  Tier "in preparation" to "holds, mainly internal"; rank 36 to 22. Scores unchanged (importance 1,
  arbitrariness 3).
- Added: `geometric-form-argument` (`papers/geometric-form/`, 31 pages, with the report of an AI referee pass),
  rank 10, tier "holds, limited consequence", importance 2, arbitrariness 3. Reason for importance 2 and not 1,
  by the written tests: it is an exposition with proofs in standard language (hermitian lattices and degrees,
  not the project's vocabulary) that an outside reader can check against named Lean declarations, of modest
  content; it shortens no proof (measured reach 0.98 per cent proved by hand, 1.24 with restatements, 0.41
  inside the three blocks). Not 3: its evidence is a text and an AI pass, not a machine check.
- Ranks: items formerly ranked 10 to 34 moved down by two or three places as a consequence; no score of any
  other item changed. The tier "in preparation" is now empty.
- Wording: the two reader's editions are named "Reader's edition of grh-lean: the argument" and "Reader's
  edition of grh-lean: declaration by declaration" in `readers-editions`; three items of the nucleus paper refer
  to sections of version 3 where they said "in preparation".

## 7 December 2026

Made by one AI agent (Claude) with version 4 of the nucleus paper (`papers/RELEASE_NOTES_V4.md`); nothing was
re-run and there was no second reviewer.

- `time-delay-maxima`: importance 2 to 1; tier "holds, limited consequence" to "holds, mainly internal"; rank 9
  to 11; novelty label "no literature search is recorded" to "the constant is a corollary of published results;
  the counts on zeros are the project's". Reason, by the written tests: a literature search of 6 December 2026
  (checked on 7 December) shows that the limit √5/π of the constant is Rice's formula applied to the published
  autocorrelation function of the time delay (Shushin and Wardlaw 1992; Lehmann, Savin, Sokolov and Sommers
  1995; Vallejos, Ozorio de Almeida and Lewenkopf 1998), and that the same number is published as a density of
  maxima for the conductance of quantum dots (Barbosa, Hussein and Ramos 2013). The main content of the item is
  therefore a recomputation of a known constant in the project's vocabulary, which is the test for score 1 ("a
  restatement of known mathematics in the project's vocabulary ... a recomputation of known facts"), and the
  tier whose meaning is "the consequence is inside the project, or the content is known". What remains the
  project's own (the counts on zeros and on L-functions, the deviations at finite overlap) is a numerical
  observation of modest content and does not carry score 2 by itself, because its headline number is the known
  one. The item was placed first in its new tier. Arbitrariness unchanged (2).
- Ranks: `geometric-form-argument` 10 to 9 and `intertwiner-last-step` 11 to 10, as a consequence. No score of
  any other item changed.
- `limiting-temperature`: scores unchanged (importance 1). Its evidence line now gives the finite-height form of
  the variance for a < 1/2 as the conjectural formula of the literature with coefficient
  C(a) = −2ζ(1−2a)ζ(1+2a)A(2a) (version 4 of the paper). The item never quoted the coefficient 1/(2a²) that
  version 3 of the paper used; its statement (the expansion of V(a), the infinite-height variance 4V(a)) is not
  affected.
- `nucleus-r-function`: scores unchanged (importance 2). Page, script and file counts are those of version 4; the
  note names the result of Section 19 (no prediction specific to the model for experimental data) and no longer
  says "in preparation" of the open-channel SYK comparison, which has been in the paper since version 3.
- Labels: the links to the paper and to the standalone Section 14 give the page counts of version 4 (164 and 28).
- The sentence "No literature search was made for the added numerical observations" under "Not done" above
  still holds for the other added numerical observations.

## 11 December 2026

Made by one AI agent (Claude) with version 5 of the nucleus paper (`papers/RELEASE_NOTES_V5.md`); there was no
second reviewer. Two candidates from the two new sections of the paper were scored by the written tests.

- Added: `thickness-heat-time` ("Bridge thickness as a heat time: t = 2a², with an exact formula joining the
  two-rail model to the de Bruijn-Newman flow"), importance 1, arbitrariness 2, tier "holds, mainly internal",
  rank 23 (last in its tier). Reason for the score: the formula is the classical Gaussian representation of H_t
  written with the even rail of the model, which is the test for score 1 ("a restatement of known mathematics
  in the project's vocabulary"); the measured a⁴ agreement of the levels concerns an object of the project. It
  is listed because it is a proved, checkable statement that joins two parts of the project (the two-rail model
  and the heat-flow pages). Its script (`t08_thickness.py`) was not re-run for the release.
- Not added: "echoes at the delays log n within the absorbing model; speculation for gravitational waves".
  Reason: the verified part is the Dirichlet series of a quotient of zeta values read as delays (score 1 as a
  restatement, and the same prime comb that Section 19 of the paper tested in another observable, already named
  in `nucleus-r-function`); the part that would make it a separate item is labelled SPECULATION in the paper (no
  unit of time, no derivation, published searches null), and the page lists what holds.
- Ranks: the 17 items from `route-i-ln2` on moved down by one (23 to 39 became 24 to 40), as a consequence. No
  score of any other item changed.
- `nucleus-r-function`: scores unchanged (importance 2). Page and script counts are those of version 5 (186
  pages, 292 scripts); the evidence names the scripts run again on 11 December 2026; the note states the
  verdict on absorption as version 5 of the paper has it (every one-channel reading of the model absorbs, by a
  law that differs from a horizon's) and that the thickness is not a distance to a horizon. The item did not
  quote the verdict of versions 3 and 4 ("the model is lossless where a horizon absorbs").
- `gaussian-proxy`: not changed; it already gives the collision time of the first pair as −1.877909 and records
  the difference from the stored value −1.8837.
- Labels: the links to the paper and to the standalone Section 14 give the page counts of version 5 (186 and 30).
- Not changed, because outside the files of this release: the page `src/pages/KeyResultsPage.jsx`, whose text
  dates the later items "24 November to 2 December 2026" and the summary "2 December 2026".

