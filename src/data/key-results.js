// Content of the /key-results page. Static and import-free: this module must
// stay light (no data bundles, no zeros table).
//
// The page lists what the project has found as of 11 December 2026, grouped by
// the five directions of the README (KEY_RESULT_GROUPS) and ranked 1..n.
//
// Two sets of items, told apart by `assessed`:
//   'stress-test'  the 22 items of the two-stage stress test of 2026-11-21
//                  (research-checkpoints/key-results-stress-test-2026-11-21/):
//                  each was re-run and attacked by a first reviewer and then by
//                  an independent referee. `verification`, `novelty`,
//                  `arbitrariness`, `importance`, `statusNote` and `detail` are
//                  the referee's final values and wording; `review` holds the
//                  paths of the item's VERDICT.md and REFEREE.md. One score was
//                  changed on 2026-12-02 (lambda-0116, importance 2 to 1; the
//                  reason is in its `afterProof`).
//   'december'     items for work released or written between 2026-11-24 and
//                  2026-12-01, assessed on 2026-12-02 from the documents named
//                  in `repo` by the criteria of KEY_RESULT_CRITERIA. They were
//                  not re-run and had no second referee
//                  (research-checkpoints/key-results-assessment-2026-12-02/).
//                  On 2026-12-03 two of them (intertwiner-last-step,
//                  syk-open-channel) left the tier 'in preparation' because their
//                  texts were released under papers/, and one item was added
//                  (geometric-form-argument, for the manuscript of 2 December
//                  2026); the ranks after rank 9 moved, no score of another
//                  item changed (same record, section "3 December 2026").
//                  On 2026-12-07, with version 4 of the nucleus paper, one of
//                  them was lowered (time-delay-maxima, importance 2 to 1 and
//                  tier "holds, mainly internal", rank 9 to 11: its constant is
//                  a corollary of published results); ranks 10 and 11 moved up
//                  by one (same record, section "7 December 2026").
//                  On 2026-12-11, with version 5 of the nucleus paper, one item
//                  was added (thickness-heat-time, importance 1, rank 23, last
//                  in the tier "holds, mainly internal"); the ranks after it
//                  moved down by one, no score of another item changed (same
//                  record, section "11 December 2026").
//
// Fields per item:
//   statement   one sentence: what holds
//   status      the kind of result, a key of KEY_RESULT_STATUSES
//   evidence    what supports it
//   statusNote  its limits
//   detail      (stress-test items) the full statement as checked on 2026-11-21
//   afterProof  how the item reads beside the formal proof certified on 2026-11-21
//   why         the reason for an importance score of 3 or more
//   tier        a tier of KEY_RESULT_TIERS; 'in preparation' marks items whose
//               source documents are not yet in the repository
//   links:    [{ to, label }]    routes of this app (checked against src/App.jsx
//                                by scripts/verify-key-results.mjs)
//   external: [{ href, label }]  links outside the hash router (the Observatory)
//   repo:     [{ path, label }]  files in this repository, relative to its root

export const REPO_BLOB_BASE = 'https://github.com/judegomila/zeta-explorer/blob/main/';

// The kinds of result. `grade` selects the chip colour of the shared editorial
// GradeChip component.
export const KEY_RESULT_STATUSES = Object.freeze({
  lean: {
    label: 'machine-checked theorem',
    grade: 'FORMAL',
    meaning: 'The stated part is proved in Lean 4 with Mathlib, with no sorry and only the standard axioms. The item says which part, and what is imported.',
  },
  replication: {
    label: 'independent checker run',
    grade: 'VERIFIED',
    meaning: 'A record of what named programs accepted when run on a named input. It adds no mathematics.',
  },
  interval: {
    label: 'interval-arithmetic certificate',
    grade: 'CERTIFIED',
    meaning: 'A finite computation in ball or exact rational arithmetic whose output is the stated inequality. Not externally refereed.',
  },
  notes: {
    label: 'theorem proved in text, unrefereed',
    grade: 'THEOREM',
    meaning: 'A written proof exists in the repository, or in a text in preparation where the item says so. It has had at most internal review.',
  },
  numerical: {
    label: 'numerical observation',
    grade: 'MEASURED',
    meaning: 'Floating-point or high-precision computation without a certificate.',
  },
  model: {
    label: 'model with exact dictionary',
    grade: 'MAP',
    meaning: 'A comparison of two systems in which each correspondence is labelled theorem, identity, numerical observation or analogy. It is not evidence about zeros.',
  },
  exposition: {
    label: 'exposition',
    grade: 'AUDIT',
    meaning: 'A text that restates existing mathematics. The item says how it was compared with its source.',
  },
  conditional: {
    label: 'conditional',
    grade: 'CONDITIONAL',
    meaning: 'Holds if the named inputs hold. The item names them.',
  },
  candidate: {
    label: 'computer-assisted candidate, unrefereed',
    grade: 'CANDIDATE',
    meaning: 'A computer-assisted package whose composition has not been externally refereed.',
  },
  obstruction: {
    label: 'negative result',
    grade: 'NO-GO',
    meaning: 'A statement that a route stops at a named point, or that a proposed statement or prediction failed.',
  },
  visualisation: {
    label: 'visualisation',
    grade: 'MAP',
    meaning: 'A display. Any certified statement attached to it is named in the item.',
  },
  withdrawn: {
    label: 'does not hold',
    grade: 'REFUTED',
    meaning: 'The headline statement does not hold. The item says what fails and what holds.',
  },
});

// Stress test of 2026-11-21 and assessment of 2026-12-02: where their files are.
export const STRESS_TEST_DATE = '2026-11-21';
export const STRESS_TEST_DIR = 'research-checkpoints/key-results-stress-test-2026-11-21/';
export const STRESS_TEST_REPORT = `${STRESS_TEST_DIR}RANKING.md`;
export const ASSESSMENT_DATE = '2026-12-02';
export const ASSESSMENT_REPORT = 'research-checkpoints/key-results-assessment-2026-12-02/README.md';

export const KEY_RESULT_TIERS = Object.freeze([
  { tier: 'holds and matters', meaning: 'Verified, and scored 3 or more for importance.' },
  { tier: 'holds, limited consequence', meaning: 'Verified as a correct statement or artefact of modest content.' },
  { tier: 'holds, mainly internal', meaning: 'Verified; the consequence is inside the project, or the content is known.' },
  { tier: 'weakened', meaning: 'The item holds in a narrower form than its first headline. Each item states that form.' },
  { tier: 'in preparation', meaning: 'The source text is not yet in the repository, so a reader cannot check it. Described without files.' },
  { tier: 'not established', meaning: 'The headline statement does not hold. Each item says what fails and what holds.' },
]);

export const KEY_RESULT_SCALES = Object.freeze({
  arbitrariness: '1 = canonical, no choices; 5 = an artefact of the project’s own choices',
  importance: '1 = project-internal; 5 = of interest to specialists',
});

// The importance scale as applied on 2026-12-02. Levels 1 and 2 are those the
// stress test used; 3 to 5 are written out so that a higher score has a test.
export const KEY_RESULT_CRITERIA = Object.freeze([
  { score: 1, test: 'Consequence inside the project only: a restatement of known mathematics in the project’s vocabulary, a display, a recomputation of known facts, or a refutation of the project’s own proposal.' },
  { score: 2, test: 'A correct statement or artefact that a reader outside the project could use or check, of modest content: known in another form, a formalisation or certificate of a known fact, a replication, an exposition, a conditional or unrefereed value, or a numerical observation.' },
  { score: 3, test: 'All of: evidence at the level of a machine check or certificate accepted by independent tools; usable by an outside reader as it stands; not available elsewhere in the same form.' },
  { score: 4, test: 'A new theorem of interest to specialists, with a proof checked outside the project (by machine or by a referee).' },
  { score: 5, test: 'A result that settles an open question or changes a refereed bound, verified outside the project.' },
]);

// The five directions of the README, in its order.
export const KEY_RESULT_GROUPS = Object.freeze([
  { id: 'alternative', heading: 'Alternative routes', blurb: 'Routes toward the theorem other than the formal proof: where each one stops, the certificates obtained on the way, and the bounds on Λ obtained without assuming RH.' },
  { id: 'compressed', heading: 'Compressed routes', blurb: 'Shorter and more readable forms of the existing Lean proof: a formalised reduction of its last step, reader’s editions, and checker runs.' },
  { id: 'understanding', heading: 'Understanding the zeta function', blurb: 'Identities, numerical laws and displays for ζ, ξ and the two-rail system built from them.' },
  { id: 'applying', heading: 'Applying it', blurb: 'Physical models built on the same functions, with what is theorem, identity, numerical observation or analogy, and the predictions that failed.' },
  { id: 'independent', heading: 'Results that stand independently of RH', blurb: 'Lean-verified lemmas, certified computations and exact identities whose statements do not involve RH.' },
]);

const RAW = [
  {
    id: 'twin-ladder-lean',
    group: 'compressed',
    title: 'Lean 4 reduction of the last step of grh-lean (package TwinLadder)',
    rank: 1,
    tier: 'holds and matters',
    status: 'lean',
    assessed: 'december',
    verification: 'machine-checked; build and checker logs in the repository',
    novelty: 'formalisation, by a different argument, of a deduction that is known',
    arbitrariness: 2,
    importance: 2,
    statement: 'From eight imported statements of grh-lean, among them its Theorems A, B and C, a separately written Lean 4 development proves that no Dirichlet L-function vanishes in Re s > 1/2.',
    evidence: '2,226 lines and 103 declarations, with no sorry, no new axiom and no native_decide (axioms propext, Classical.choice, Quot.sound only). Accepted on 30 November 2026 by the Lean kernel (leanchecker, also in its paranoid, fresh and from-export modes) and by nanoda, con-leche and con-ron. The five final theorems are closed and have the types of grh-lean’s Statements; the first is Mathlib’s RiemannHypothesis. A dependency check finds no reference to the modules of grh-lean that the package replaces, and a negative test shows that the check detects one.',
    statusNote: 'A reduction, not a proof independent of grh-lean: the imports are used as theorems, and their proofs were compiled, not read. The steps proved here replace 26 of the 9,190 declarations and 816 of the 191,998 lines of the argument of grh-lean (0.28 and 0.42 per cent); the rest is imported. The same deduction is proved by hand in standard notation in M. O. Rubinstein’s outline and in the expositions of D. Wei and J. Adriazola; the mathematics does not differ, the Lean form compiled against the readable edition does. Comparator was not run on TwinLadder and lean4lean gave no verdict (stopped at 60 GiB of memory). No third party has run the package and no human referee has read it.',
    why: 'Scored 2 on the strict reading: the deduction it proves is classical, is proved by hand in other expositions, and is already contained in grh-lean, and it is 0.42 per cent of the argument. What it adds is that this version is machine-checked to closed theorems of the standard statement types, accepted by four checkers, and compiled against the readable edition of grh-lean. No party outside the project has reviewed it.',
    links: [
      { to: '/twin-ladder', label: 'Twin-ladder explorer' },
    ],
    repo: [
      { path: 'papers/geometric-v2/README.md', label: 'Paper: status, checks, limits' },
      { path: 'papers/geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf', label: 'Paper (43 pages)' },
      { path: 'papers/geometric-v2/lean/README.md', label: 'Lean package: what is proved and imported' },
      { path: 'papers/geometric-v2/lean/TwinLadder/Final.lean', label: 'Final theorems' },
      { path: 'papers/geometric-v2/lean/CHECKERS.md', label: 'Checker runs' },
    ],
  },
  {
    id: 'toeplitz-krein',
    group: 'alternative',
    title: 'Interval certificate for pole-free Weil positivity, support width up to ln 3',
    rank: 2,
    tier: 'holds, limited consequence',
    status: 'interval',
    assessed: 'stress-test',
    verification: 'confirmed',
    novelty: 'certificate of a known fact',
    arbitrariness: 2,
    importance: 2,
    statement: 'For h in L²(−a, a) with 2a ≤ ln 3 and ĥ(±i/2) = 0, Weil’s quadratic form with the archimedean term and the prime 2 satisfies W(h) ≥ 8.2045e-4 ‖h‖².',
    evidence: 'Arb ball arithmetic at 256 bits (one rigorous implementation), re-run and compared with two independent floating-point computations, which put the infimum near 9.44e-4.',
    statusNote: 'Arb ball arithmetic at 256 bits (the Legendre-Galerkin certificate ARB-LEGE): one rigorous implementation, re-run and compared with two independent floating-point computations. The linear-programming Toeplitz/Krein certificate reaches 2a ≤ 0.96 only. In the literature the full form was observed numerically by Connes-Consani (arXiv:2106.01715), and an unrefereed preprint (Zhu, arXiv:2608.24827) claims it certified at 2a = 1.6. That the range is implied by the verified zeros rests on an internal theorem that was not rechecked.',
    detail: 'For every h in L²(−a, a) with 2a ≤ ln 3 and ĥ(±i/2) = 0, Weil’s quadratic form with the archimedean term and the prime 2 satisfies W(h) ≥ 8.2045e-4 ‖h‖² (9.0435e-4 from a second run with a longer truncation; two non-rigorous computations put the infimum near 9.44e-4). This is the form on the pole-free subspace. The full form on the same window, whose smallest eigenvalue is about 5.5e-8, is not covered. The pole-free form is also positive with the prime term removed (margin 0.0825), so the statement is a bound on the size of the p = 2 term.',
    links: [
      { to: '/viz-imp96646-krein-certificate-margin', label: 'Krein certificate margin' },
      { to: '/routes-roadmap', label: 'Fifty research routes' },
    ],
    repo: [
      { path: 'src/data/tlb-arb-lege-2026-09-28.js', label: 'Certificate record' },
    ],
  },
  {
    id: 'semilocal-sonine',
    group: 'alternative',
    title: 'Semilocal Sonine trace identity for S = {∞, 2}',
    rank: 3,
    tier: 'holds, limited consequence',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed',
    novelty: 'known in a different form',
    arbitrariness: 2,
    importance: 2,
    statement: 'For S = {∞, 2}: Tr(ϑ(f) P P̂_S P) = W_∞(f) + W_2(f) + D_S(f), with an explicit remainder kernel that has logarithmic singularities at ρ = 2^k.',
    evidence: 'Derivation in notes, with the trace-class input taken from the literature; checked numerically end to end for two test functions (relative agreement 1e-7 and 1e-6).',
    statusNote: 'Derivation in notes, with the trace-class input taken from the literature; checked numerically end to end for two test functions (relative agreement 1e-7 and 1e-6). No interval certificate and no Lean. The identity needs P̂_S = F_S⁻¹ P F_S; with the band-limiting form F_S P_1 F_S the trace diverges. The figures 96.7% and 99.71% and the sentence "Weil positivity below ln 3 is D_S ≤ L_S" restate W = L_S − D_S and are not separate results. The third digit of 0.0650 is not established.',
    detail: 'For S = {∞, 2} and cutoff scale 1, Tr(ϑ(f) P P̂_S P) = W_∞(f) + W_2(f) + D_S(f), with P̂_S = F_S⁻¹ P F_S. This is the published semilocal trace formula (Connes-Marcolli, Theorem 2.36; restated in arXiv:2611.13129, Theorem 8.1) with the Connes-Consani split into a positive compressed trace and a remainder. The part specific to this project is the explicit remainder kernel δ_S, which has logarithmic singularities at ρ = 2^k with slope 2^(k/2)/2 per log₂(1/ε). The left side is a positive functional; its multiplier is about 0.065 at t = 0. The identity gives no positivity beyond support width ln 2.',
    links: [
      { to: '/viz-imp96103-route-i-remainder-resonance', label: 'Route I remainder resonance' },
      { to: '/rh-novel-routes-roadmap', label: 'Routes A-G roadmap (Route I)' },
    ],
  },
  {
    id: 'lee-yang',
    group: 'independent',
    title: 'Finite Lee-Yang stage theorem and a Lean formalisation of the circle theorem',
    rank: 4,
    tier: 'holds, limited consequence',
    status: 'lean',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'formalisation of a known fact',
    arbitrariness: 3,
    importance: 2,
    statement: 'Lean 4 proofs of the multivariate Lee-Yang circle theorem and of parts (i) to (iii) of a finite stage theorem for Dirichlet polynomials.',
    evidence: 'Both files compile with the standard axioms and no sorry (2 theorems, 407 lines; 6 theorems, 292 lines). No other formalisation of the circle theorem was found in a short search.',
    statusNote: 'Both files compile with the standard axioms and no sorry. In the repository file the stage theorems take the circle theorem as a hypothesis; the reviewers compiled joined files in which it is discharged, and those are not in this repository. Parts (iv) to (vi) of the stage theorem are in notes with one internal referee pass. The two files belong to an eight-file batch of 44 theorems and 2576 lines; the other six files (36 theorems, 1877 lines) are on other topics.',
    detail: 'Lean 4 proofs of two statements. (1) The multivariate Lee-Yang circle theorem for pair models in occupation form with symmetric couplings K ≥ 0: 2 theorems, 407 lines, by Asano contraction. (2) Parts (i) to (iii) of the stage theorem, 6 theorems, 292 lines: for couplings K_pq ≥ 0 on the primes dividing a squarefree M with Σ_q K_pq = log p, the Dirichlet polynomial Z_K(s) = Σ_{n|M} w_K(n) n^(−s) satisfies Z_K(1−s) = M^(s−1/2) Z_K(s) and has all its zeros on Re s = 1/2. The circle theorem is classical; no other formalisation was found in a short search. The stage theorem uses only the moduli of the activities and K ≥ 0: it holds equally for unimodular twists and non-prime energies, the line Re s = 1/2 is placed by the n linear conditions on K, and for distinct primes admissible K need n ≥ 3 and P_max² ≤ M. It gives no information about zeros of ζ.',
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/res-sparse-ferromagnet/RESULT.md', label: 'Stage theorem' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/lean-harmonic-rh-push/01-leeyang-circle/LeeYangCircleProved.lean', label: 'Lean file (circle theorem)' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/lean-harmonic-rh-push/02-stage-selfdual/StageSelfdualProved.lean', label: 'Lean file (stage theorem)' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/lean-harmonic-rh-push/LOCAL_PROOFS.md', label: 'Report on the local Lean proofs' },
    ],
  },
  {
    id: 'grh-lean-checker-runs',
    group: 'compressed',
    title: 'Offline build and independent checker runs of grh-lean',
    rank: 5,
    tier: 'holds, limited consequence',
    status: 'replication',
    assessed: 'december',
    verification: 'run logs in the repository',
    novelty: 'replication of checks that others report with more tools',
    arbitrariness: 1,
    importance: 2,
    statement: 'An offline build of grh-lean (commit 72fead10, readable edition) and runs of the official replay tool and three independent checkers report no type-checking error and exactly the three standard axioms.',
    evidence: 'Build of 26 November 2026 with the axioms propext, Classical.choice, Quot.sound only. Runs of 30 November 2026 with the network off: leanchecker on 803 of 803 modules (also paranoid, --fresh and --from-export); nanoda 222,117 declarations; con-leche and con-ron 216,567 declarations each. Scripts and outputs are in the repository.',
    statusNote: 'A replication. A. V. Sutherland and M. O. Rubinstein report checks of grh-lean with more tools, among them lake comparator --paranoid and, for the readable edition, lean4lean to a verdict with 332 GB of memory. Here lean4lean gave no verdict (stopped at 60 GiB) and Comparator was not run; the statement comparison in the record is a stand-in script, not Comparator. Each line of the record says what a named program accepted; none says that the statements formalise the intended mathematics.',
    repo: [
      { path: 'papers/geometric-v2/lean/CHECKERS.md', label: 'Record of the runs' },
      { path: 'papers/geometric-v2/lean/checker-logs/driver.sh', label: 'Driver script' },
      { path: 'papers/RELEASE_NOTES_V2.md', label: 'Release notes, version 2' },
    ],
  },
  {
    id: 'ramp-identity-two-rail',
    group: 'compressed',
    title: 'Prime-sum remainder as a ramp response, and the two-rail form of the Landau step',
    rank: 6,
    tier: 'holds, limited consequence',
    status: 'lean',
    assessed: 'december',
    verification: 'machine-checked',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 2,
    statement: 'The remainder of the weighted prime sum of grh-lean equals the response of the prime-power ladder to a ramp, and the criterion of Landau’s type is proved in a form with two rails.',
    evidence: 'Lean declarations ramp_identity, totalRemainder_eq′, two_rail, two_rail_function and IsPolar.two_rail (the last has the type of grh-lean’s IsPolar.landau), standard axioms only. A companion note of 11 pages gives the deduction in standard notation: 14 numbered statements with proofs, each naming its declaration, 12 machine-checked as printed and 2 in a narrower form.',
    statusNote: 'The identities are partial summation on the prime-sum side, and the criterion is Landau’s lemma: "ladder", "ramp" and "rails" name the weighted prime sum, its smoothing and the two vectors of that lemma. The Lean proof of the two-rail theorem is organised differently from the proof in the paper, and formula (5.1) is formalised for Re s > 2 where the paper has Re s > 1.',
    repo: [
      { path: 'papers/geometric-v2/Deduction_From_ABC_Standard_Notation.pdf', label: 'Companion note in standard notation' },
      { path: 'papers/geometric-v2/lean/TwinLadder/Ladder.lean', label: 'Lean file (ramp identity)' },
      { path: 'papers/geometric-v2/lean/TwinLadder/TwoRail.lean', label: 'Lean file (two-rail theorem)' },
      { path: 'papers/geometric-v2/MAPPING.md', label: 'Constructions set against grh-lean' },
    ],
  },
  {
    id: 'readers-editions',
    group: 'compressed',
    title: 'Reader’s editions of grh-lean: the argument, and declaration by declaration with quotations checked by program',
    rank: 7,
    tier: 'holds, limited consequence',
    status: 'exposition',
    assessed: 'december',
    verification: 'quotations checked by program; prose sample-checked by AI passes',
    novelty: 'exposition; other expositions exist, several of them earlier',
    arbitrariness: 2,
    importance: 2,
    statement: 'Two expositions of the readable edition of grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge): the argument edition, 386 pages with 541 numbered statements, and the declaration-by-declaration edition, twelve volumes (7,593 pages) with an entry for each of the 23,841 declarations.',
    evidence: 'Declaration-by-declaration edition: a program compared the quoted Lean statement and the reference of all 23,841 entries with the source at commit 72fead10 (23,124 exact, 553 exact after normalisation, 164 truncated with a mark, 0 otherwise, after 37 fixes); independent checkers compared 3,911 prose statements with the Lean text (3,866 faithful, 38 imprecise, 0 false, 7 uncertain). Argument edition: all 541 statements compared one by one with Lean (525 faithful, 14 imprecise, 2 false as first written; all 16 defects and 20 proof-outline defects fixed); a second check of 292 items, with a control sample of 135 statements that all agree; 797 of 798 Lean name tags resolve by program.',
    statusNote: 'Expositions: they add no mathematics and no verification beyond comparison with the Lean text, and do not assess the argument. Produced by machine reading; every check is an AI pass or a program, none by a person. The program check covers quotations and references, not prose: 19,930 prose entries of the declaration-by-declaration edition were compared with Lean only by their reader, and 390 statements of the argument edition were compared once. Mathlib was not opened. Each document lists the other expositions known to its author with the date each first appeared; several of them give motivation, proofs in conventional language or literature references, which these texts do not. The two editions were called the short edition and the long edition until 3 December 2026, and the PDFs of version 2 carry those words on their title pages. A concordance of 66 rows sets B. Liu’s written text (arXiv:2611.38136v1), the Lean declarations and the argument edition side by side.',
    repo: [
      { path: 'papers/short-proof/README.md', label: 'Reader’s edition of grh-lean: the argument (checks and limits)' },
      { path: 'papers/short-proof/Short_Proof_Readers_Edition.pdf', label: 'Argument edition (386 pages)' },
      { path: 'papers/long-edition/README.md', label: 'Reader’s edition of grh-lean: declaration by declaration (numbers and limits)' },
      { path: 'papers/concordance-liu/README.md', label: 'Concordance with B. Liu’s text' },
      { path: 'papers/long-edition/quotecheck/QUOTECHECK.md', label: 'Quotation check report' },
      { path: 'papers/long-edition/INVENTORY.md', label: 'Inventory per unit' },
    ],
  },
  {
    id: 'nucleus-r-function',
    group: 'applying',
    title: 'Two-rail system and one-channel resonance theory: the same function class',
    rank: 8,
    tier: 'holds, limited consequence',
    status: 'model',
    assessed: 'december',
    verification: 'identities checked numerically; scripts in the repository',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 2,
    statement: 'The bridge objects built from ξ are, without change, the objects of one-channel resonance theory: m_a = B_a/A_a is an R-function in Wigner’s sense, S_a a collision function and τ_a = 2 Re ξ′/ξ(1/2 + a + it) a time delay.',
    evidence: 'A 186-page paper (version 5) in which every connection is labelled theorem, identity, equivalent to RH, numerical observation, analogy or speculation, with 292 scripts and 339 result files; 44 scripts were rerun on 30 November 2026 with byte-identical output, and 11 scripts of Sections 20 and 21 on 11 December 2026, reproducing the numbers compared. Passivity in each of its forms is a theorem for a ≥ 1/2. For control functions with an off-line zero of displacement δ the construction is positive at a = δ + 10^(−5) and not at δ − 10^(−5).',
    statusNote: 'A model with an exact dictionary; it is not evidence about RH. Passivity for every a > 0 is equivalent to RH by classical theorems (Hermite-Biehler, de Branges), so the dictionary restates it. A nucleus shares the function class only in the elastic one-channel idealisation: radiative capture carries 94 per cent of the width of the 6.674 eV resonance of U-238. A Schwarzschild horizon supplies only the archimedean factor, in which the nontrivial zeros cancel. Against a horizon: |S_a| = 1 on the real axis is the unitarity of a determinant, and in every one-channel reading with coupling b and absorption c the system absorbs, A = 1 − |ξ(1/2+c−b+it)|²/|ξ(1/2+c+b+it)|², by a law that differs from a horizon’s (a power of t in the mean, lines at the zeros, A(0) > 0); the thickness a is not a distance to a horizon (Sections 20 and 21 of the paper). No person has checked the paper. A comparison with an open SYK model, listed below, finds that statistically the system matches many weak channels and not one. A search for predictions testable in experimental data (Section 19 of the paper) found none that is specific to the model: its prime-specific numbers are in its own variable, with no map to physical units; a prime-comb template tested on Planck, ACT and SPT spectra is null, and the constants it shares with absorbing wave systems belong to a universality class.',
    links: [
      { to: '/hamiltonian', label: 'Hamiltonian' },
      { to: '/twin-ladder', label: 'Twin-ladder explorer' },
    ],
    external: [
      { href: './observatory/?view=twinLadder', label: 'Observatory: twin-ladder workbench' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/README.md', label: 'Paper: status, checks, limits' },
      { path: 'papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf', label: 'Paper, version 5 (186 pages)' },
      { path: 'papers/nucleus-horizon/scripts/README.md', label: 'Scripts and their outputs' },
    ],
  },
  {
    id: 'time-delay-maxima',
    group: 'understanding',
    title: 'Maxima law for the time delay',
    rank: 11,
    tier: 'holds, mainly internal',
    status: 'numerical',
    assessed: 'december',
    verification: 'numerical; scripts in the repository',
    novelty: 'the constant is a corollary of published results; the counts on zeros are the project’s',
    arbitrariness: 2,
    importance: 1,
    statement: 'With κ = (a/π) log(t/2π), the number of local maxima of τ_a per zero is 1 for κ ≲ 0.3 and c(a)/κ, with c → √5/π = 0.7118 as a → 0, for κ ≳ 2.',
    evidence: 'Counts in windows inside the verified range of zeros: agreement with c(a)/κ within 6 per cent in the nine windows with κ > 2 and within 2 per cent in six of them (74 to 1396 maxima per window); also in 8 further windows up to height 2.9·10^12 and for Dirichlet L-functions of conductor up to 1009 (0.988 to 1.007 maxima per zero in 13 windows with κ ≤ 0.31). The constant is the rate of maxima of a stationary Gaussian process with the spectrum of the fluctuation (Rice’s formula). Its limit √5/π is the value of the unitary class with equal widths: Rice’s formula applied to the published autocorrelation function of the time delay (Shushin and Wardlaw 1992; Lehmann, Savin, Sokolov and Sommers 1995; Vallejos, Ozorio de Almeida and Lewenkopf 1998), and the same number is published as a density of maxima for the conductance of quantum dots (Barbosa, Hussein and Ramos 2013). Simulations of the class give it within 0.5 per cent for κ ≥ 3.5, with deviations of −2.6 to +14 per cent for κ between 1.25 and 3. Counts registered in advance on public room and reverberation-chamber data test two neighbouring constants of the class (0.561 for one cross section, 0.869 for one group delay): 9 of 15 usable bands consistent.',
    statusNote: 'A numerical observation with a stated falsifier, not a theorem. The limit √5/π is an immediate corollary of published results and is not new; what the item adds is the count on zeros and L-functions and the deviations at finite overlap. Importance 1 by the written criteria: the main content is a recomputation of a known constant in the project’s vocabulary. The tests on public data concern a universality class and not the zeta model, and no public data exist for the constant itself. For products of L-functions the count at small κ is 0.85 to 0.95 per zero, so the degree does not replace the height there. It gives no information on the location of zeros.',
    external: [
      { href: './observatory/?view=twinLadder', label: 'Observatory: rails and bridge' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/From_Nucleus_To_Horizon.pdf', label: 'Section 14 of the paper (30 pages)' },
      { path: 'papers/nucleus-horizon/sec_p_real_data.tex', label: 'Section 19: constants, literature, tests on data' },
      { path: 'papers/nucleus-horizon/sec_k_path.tex', label: 'Source of the section' },
    ],
  },
  {
    id: 'geometric-form-argument',
    group: 'compressed',
    title: 'A geometric form of the argument of grh-lean: degrees, frames and the theta chain',
    rank: 9,
    tier: 'holds, limited consequence',
    status: 'notes',
    assessed: 'december',
    verification: 'text with proofs; counts by script; AI referee pass, not a person',
    novelty: 'restatement; the proofs given are the Lean proofs retold',
    arbitrariness: 3,
    importance: 2,
    statement: 'Theorems A, B, C of grh-lean and the inequality that combines them are restated in the language of hermitian lattices and their degrees, and Theorems B and C and the combination are proved by hand from named lower declarations; no proof is shortened.',
    evidence: 'A 31-page manuscript with a summary, four working notes and twelve scripts. Measured reach on the 191,998 lines of the argument, by script and reproduced by the referee: 0.98 per cent proved by hand (100 declarations, 1,873 lines), 1.24 per cent with restatements, and 0.41 per cent inside the three blocks that prove the theorems, all of it in the files that state or assemble them. An AI referee pass rederived every statement labelled theorem and compared every Import with the Lean file: no fatal error, six serious and twelve minor points, all applied.',
    statusNote: 'Nothing is shortened: a proof on the page saves nothing in Lean, and the reach into the analytic and arithmetic proofs is 0 lines. The combination is not an instance of Bost’s slope inequality; under a descent hypothesis that is open it is a degree identity. The near-tight-frame statement follows from the inputs of Theorem B and does not imply it. The Arakelov form of the upper bound for a proper sub-lattice is not proved. The referee is a second AI pass, not a person; the proofs of the Imports (94.2 per cent of the lines) were not read. Importance 2 by the written test: an exposition with proofs in standard language that an outside reader can check against named declarations, of modest content.',
    repo: [
      { path: 'papers/geometric-form/README.md', label: 'Manuscript: status, checks, limits' },
      { path: 'papers/geometric-form/Geometric_Form_Of_The_Argument.pdf', label: 'Manuscript (31 pages)' },
      { path: 'papers/geometric-form/SUMMARY.md', label: 'Summary' },
      { path: 'papers/geometric-form/REFEREE.md', label: 'Referee report (AI pass)' },
    ],
  },
  {
    id: 'intertwiner-last-step',
    group: 'compressed',
    title: 'The last step as relative scattering of two spinor pairs, and an obstruction',
    rank: 10,
    tier: 'holds, limited consequence',
    status: 'notes',
    assessed: 'december',
    verification: 'text with proofs; numerical checks; AI self-referee only',
    novelty: 'no literature search is recorded for the obstruction',
    arbitrariness: 3,
    importance: 2,
    statement: 'The weights of the last step are those of the relative Knapp-Stein coefficient ϱ(s) = Q(2s−1)/Q(2s) of the pair of fields (Q, K), and Q itself is proved not to be a product of intertwiner coefficients.',
    evidence: 'A 27-page paper with its check scripts and logs. The obstruction: the divisor of Q has signed density −(T/π) log d, and that of every coefficient is 0. All identities were checked numerically for d = 7 and d = 23 to more than 20 digits, and the 52 checks of the section on GL(4) passed. One direction of its main equivalence is an application of two machine-checked TwinLadder declarations; the converse and the intertwiner vocabulary are text only.',
    statusNote: 'Reviewed only by an AI self-referee pass, which found and fixed errors in the first draft; its report is in the repository. Ten statements are cited from a working note of the author that is not published, among them the proposition from which the paper proves that no spherical coefficient of GL(4) reaches a bridge thickness strictly between 0 and 1/2. The reformulation reaches no declaration of grh-lean and does not touch the three imported theorems. The main equivalence is the classical one between a remainder bound and the absence of singularities of a Mellin transform, with Landau’s one-sided refinement; only the identification of the function is specific. The region concerned is off the unitary axis in every reading. For class number 3 (d = 23) the period value at one Heegner point has zeros off the line (lowest found 0.95326… + 16.29021… i), so the statement is not a property of the geometry alone.',
    repo: [
      { path: 'papers/intertwiner-form/README.md', label: 'Paper: status, checks, limits' },
      { path: 'papers/intertwiner-form/Twin_Ladder_Intertwiner_Form.pdf', label: 'Paper (27 pages)' },
      { path: 'papers/intertwiner-form/REFEREE_SELF.md', label: 'Self-referee report (AI)' },
      { path: 'papers/geometric-v2/README.md', label: 'The reduction it starts from' },
    ],
  },
  {
    id: 'zero-traps',
    group: 'independent',
    title: 'Zero channels',
    rank: 12,
    tier: 'holds, mainly internal',
    status: 'interval',
    assessed: 'stress-test',
    verification: 'confirmed',
    novelty: 'certificate of a known fact',
    arbitrariness: 2,
    importance: 1,
    statement: 'An Arb interval computation certifies that ζ has exactly 1517 zeros with 0 < Im s < 2000, all simple and on the critical line.',
    evidence: 'Confirmed by four routes; every rigorous one uses Arb’s enclosure of ζ.',
    statusNote: 'Confirmed by four routes; every rigorous one relies on Arb’s enclosure of ζ, so the result is conditional on Arb. The radius rule in the draft does not give the recorded radius of disc 1517 (recorded 0.3555, the rule gives 0.5067); this does not affect the result.',
    detail: 'An Arb interval computation certifies that ζ has exactly 1517 zeros with 0 < Im s < 2000, all simple and on the critical line (3034 counting conjugates in the box [−1, 2] × [−2000, 2000]). N(2000) = 1517 is a known count; the certificate re-derives it with one symmetric disc per zero and one rectangle. The same result follows from two of Arb’s own library routines in about 3 seconds, and the height is nine orders of magnitude below the Platt-Trudgian verification. The moving-disc channels are separate statements: four discs of radius 1/100 for a quartic model polynomial on −13/100 ≤ τ ≤ 0 (not ζ), and one fixed disc of radius 7/20 about the first zero for the theta heat family on −1/20 ≤ τ ≤ 1/20. The lane report of 100 moving disc chains for −0.1 ≤ τ ≤ 0.5 was not part of the review.',
    external: [
      { href: './observatory/', label: 'Observatory (Channels workspace)' },
    ],
    repo: [
      { path: 'research/rh/zero-channels/README.md', label: 'Zero channels, coupling and Newton guidance' },
      { path: 'research-checkpoints/rh-push-2026-11-16/geometric-lanes/g-zero-channels/RESULT.md', label: 'Lane report: 100 channels (not reviewed)' },
    ],
  },
  {
    id: 'c-glob',
    group: 'independent',
    title: 'Closed form for c_glob',
    rank: 13,
    tier: 'holds, mainly internal',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed',
    novelty: 'not found in the literature',
    arbitrariness: 3,
    importance: 1,
    statement: 'For points on a line moving by dx_k/ds = −2 Σ 1/(x_k − x_j), the gap ratio ρ of a minimal adjacent pair is decreasing whenever ρ < 0.8980208880762338.',
    evidence: 'Written proof (an exact digamma telescope); confirmed by three code paths, one without the digamma formula (agreement 1.9e-12).',
    statusNote: 'Confirmed by three code paths, one without the digamma formula (agreement 1.9e-12). Persistence along the flow needs the pair to remain the smallest gap and is open (the R1 transfer). "Closed form" means the root of an explicit digamma equation. Transcendence of the constant is not proved.',
    detail: 'For points on a line moving by dx_k/ds = −2 Σ_{j≠k} 1/(x_k − x_j), take an adjacent pair with gap g and assume that every adjacent gap of the configuration is at least g (the minimal-gap hypothesis). With d₁ the distance from the pair to the nearest other point and ρ = g/d₁, the ratio ρ is decreasing at that instant whenever ρ < c_half = 0.8980208880762338, the unique root in (0, 1) of 4 + 4ρ − 4/ρ − 4/(ρ+1) − 2[ψ(1 + 2/ρ) − ψ(1 + 1/ρ)], where ψ is the digamma function. For each ρ in (c_half, 1) some finite configuration satisfying the hypothesis has ρ increasing. Without the minimal-gap hypothesis the infimum is 0; with the hypothesis "other gaps ≥ κg" the threshold moves from 0.748 (κ = 0.25) to 0.932 (κ → ∞). The statement is a sign law at one instant, has no arithmetic input and changes no bound on Λ.',
    links: [
      { to: '/theta-basin-closure', label: 'R1-T4: basin closure' },
      { to: '/onset-bracket-ledger', label: 'sg1c onset bracket ledger' },
    ],
    repo: [
      { path: 'src/data/sg1c-cglo-closure-2026-08-28.js', label: 'Closure record' },
    ],
  },
  {
    id: 'limiting-temperature',
    group: 'understanding',
    title: 'Limiting temperature: the expansion of V(a), and a = 1/2 as β = 1',
    rank: 14,
    tier: 'holds, mainly internal',
    status: 'notes',
    assessed: 'december',
    verification: 'proved in the paper; constants at 30 digits',
    novelty: 'known in a different form',
    arbitrariness: 2,
    importance: 1,
    statement: 'V(a) = ½ Σ Λ(n)² n^(−1−2a) = 1/(8a²) − 0.786575535662… + 6.02404097… a + … for |a| < 1/4, and 4V(a) is the infinite-height variance of τ_a; a = 1/2 is the limiting inverse temperature β = 1 of the gas whose states are the integers with energy log n.',
    evidence: 'Variance = 4V(a) is a theorem for a ≥ 1/2 and, for 0 < a < 1/2, a theorem under a zero-free condition that RH implies; in finite windows it is a numerical observation. At finite height t and a < 1/2 the variance is lower than 4V(a) by C(a)(t/2π)^(−2a), with C(a) = −2ζ(1−2a)ζ(1+2a)A(2a) and A an Euler product: a conjectural formula of the literature (Conrey and Snaith, from the ratios conjecture), not a result of the paper; 1/(2a²) is its leading term at small a, and on the zeros numbered 1,000,001 to 2,000,000 the formula agrees with the measured variance to 6 parts in 10^5, where the leading term alone is low by up to 0.6 per cent. The constant term is computed to 30 digits. The statements on the limiting temperature (no finite energy reaches β = 1; the two ensembles are inequivalent) are proved in the paper.',
    statusNote: 'The gas and the divergence of its energy at β = 1 are standard. "RH holds if and only if the two-rail system is passive at every thickness in (0, 1/2)" is a restatement, and the same abscissae hold for the Davenport-Heilbronn function. "Temperature" below β = 1 is a label.',
    external: [
      { href: './observatory/?view=twinLadder', label: 'Observatory: limiting temperature' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/sec_j_limiting.tex', label: 'Source of the section' },
      { path: 'observatory/docs/TWIN-LADDER-NUCLEUS.md', label: 'Workbench documentation' },
    ],
  },
  {
    id: 'vacuum-balance',
    group: 'understanding',
    title: 'Vacuum-energy balance: false at one point, an identity at two points',
    rank: 15,
    tier: 'holds, mainly internal',
    status: 'notes',
    assessed: 'december',
    verification: 'proved in the paper; numerical for the large-height limit',
    novelty: 'no literature search is recorded',
    arbitrariness: 3,
    importance: 1,
    statement: 'For a rail, the balance of vacuum energy against the counting fluctuation is false when the energy is measured from the origin, and is an identity for any point set when it is measured from the rungs.',
    evidence: 'For the integer ladder, ζ(−1) = −1/12 and the mean square of the counting fluctuation, +1/12, cancel (theorem). One-point balance: discrepancies of 38 to 87 times σ_a² at a = 2 and 3, with changes of sign. Two-point balance: a proposition of the paper; the prime sums are v_1 = 0.0090819039, v_2 = 0.0018241297, v_3 = 0.0004204422.',
    statusNote: 'The two-point identity holds for any point set, so it carries no information on zeros. That the jitter energy of a rail tends to 1/12 + σ_a² at large height is a numerical observation. Seven candidate equalities between the energy of one rail and a vacuum energy are false.',
    external: [
      { href: './observatory/?view=twinLadder', label: 'Observatory: vacuum energy' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/sec_f_balance.tex', label: 'Source of the section' },
      { path: 'papers/nucleus-horizon/sec_e_vacuum.tex', label: 'Single-rail energies' },
    ],
  },
  {
    id: 'sub-ladder',
    group: 'compressed',
    title: 'Single-prime sub-ladders: the archimedean size as a centred ramp response',
    rank: 16,
    tier: 'holds, mainly internal',
    status: 'notes',
    assessed: 'december',
    verification: 'proved in the text; 14 numerical checks',
    novelty: 'reformulation',
    arbitrariness: 3,
    importance: 1,
    statement: 'Two exact statements relate the jet height in grh-lean’s divisibility argument to the ladder; three stronger readings are refuted.',
    evidence: 'Section 8 of the paper, proved in the text from the ramp identity and imported Lean statements; 14 numerical checks at 40 digits, none failed (agreement 1.2e-35 and 7.5e-37 for the two identities).',
    statusNote: 'Not formalised. A reformulation of two pages: no theorem in the ladder’s language replaces a divisibility theorem, and it reaches 5 further declarations (114 lines) of exponent arithmetic. Refuted: that the ramp is produced by Legendre-type floors; that the height splits into local terms along the rungs (a regrouped local term is −604.2 for d = 7, y = 3000, κ = 30); that the ladder carries the divisibility argument.',
    repo: [
      { path: 'papers/geometric-v2/notes/SUB_LADDER_SCOPE.md', label: 'Scoping study' },
      { path: 'papers/geometric-v2/notes/sub_ladder_standalone.pdf', label: 'Two-page note' },
    ],
  },
  {
    id: 'rank-one-thickness-half',
    group: 'understanding',
    title: 'Rank-one dictionary: exact at bridge thickness 1/2',
    rank: 17,
    tier: 'holds, mainly internal',
    status: 'model',
    assessed: 'december',
    verification: 'identity checked numerically',
    novelty: 'known',
    arbitrariness: 2,
    importance: 1,
    statement: 'At a = 1/2 the two-rail S-matrix equals, up to a sign, one Blaschke factor and the convention k → −k, the scattering coefficient of the Laplacian on the modular surface.',
    evidence: 'Identity in the nucleus/horizon paper (section on the horizon). In preparation: a 24-page text reading the two arms as the induced representations I(s) and I(1−s) of GL(2) joined by the Knapp-Stein operator (identities verified to 34 digits; 104 numerical checks, none failed), with a proof that for 2a not an integer the ladder’s scattering function is not a product of intertwiner coefficients of this kind.',
    statusNote: 'The dictionary is textbook material (Tate, Langlands, Maass-Selberg, Lax-Phillips). The intertwiner joins arms at distance exactly 1, which is a = 1/2; RH concerns every 0 < a < 1/2. The Epstein zeta function of m² + 5n² has the same induced pair, intertwiner and functional equation and has zeros off the line (ten computed); what it lacks is the Euler product. The reading reaches no declaration of grh-lean. "Twistor" for the real projective line is an analogy. The longer text is not released and was reviewed by an AI pass only.',
    links: [
      { to: '/twistor', label: 'Twistor duality (illustration)' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf', label: 'Paper (section on the horizon)' },
      { path: 'observatory/docs/SPINORS-TWISTORS.md', label: 'Observatory: spinor and twistor views' },
    ],
  },
  {
    id: 'level-statistics',
    group: 'applying',
    title: 'Level statistics: nuclei orthogonal, zeros unitary; Porter-Thomas widths against near-uniform widths',
    rank: 18,
    tier: 'holds, mainly internal',
    status: 'numerical',
    assessed: 'december',
    verification: 'numerical; evaluated nuclear data files',
    novelty: 'known',
    arbitrariness: 3,
    importance: 1,
    statement: 'The neutron resonances of U-238 are compatible with the orthogonal class (spacing ratio 0.509 ± 0.029) and the zeros of ζ follow the unitary class (0.6000 ± 0.0029 near the 10^12-th zero); nuclear reduced widths are compatible with the Porter-Thomas law, and those of the two-rail system are nearly constant.',
    evidence: 'ENDF/B-VIII.0, 114 s-wave rows in 0 to 2.5 keV. Relative variance of the reduced widths: about 2 for the nucleus, 2·10^(−4) to 2·10^(−2) for m_a. For nuclides beyond uranium (Pu, Cm, Cf pooled; Section 17 of the paper): spacing ratio 0.530 ± 0.012 on the lower halves of the evaluated files and 0.555 ± 0.012 on the full ranges.',
    statusNote: 'Both class assignments are in the literature. The U-238 file is compatible with its class and is not independent evidence for it: the evaluators state that weak levels were added or assigned so that the set conforms to the Wigner and Porter-Thomas laws. About a hundred levels do not separate the two classes by spacings. The comparison is not evidence about RH, and the nucleus is not a model of ζ.',
    links: [
      { to: '/gue-comparison', label: 'GUE comparison' },
    ],
    external: [
      { href: './observatory/?view=uranium238', label: 'Observatory: uranium-238 workbench' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/sec_d.tex', label: 'Source of the section (data and dictionary)' },
      { path: 'observatory/docs/TWIN-LADDER-NUCLEUS.md', label: 'Workbench documentation' },
    ],
  },
  {
    id: 'path-in-mass',
    group: 'applying',
    title: 'From one nucleus to a horizon: the path in mass, with computed neutron-star sequences',
    rank: 19,
    tier: 'holds, mainly internal',
    status: 'model',
    assessed: 'december',
    verification: 'numerical; within 1.2 per cent of literature values',
    novelty: 'established physics recomputed; the comparison is an analogy',
    arbitrariness: 4,
    importance: 1,
    statement: 'The path in baryon number from a nucleus to a horizon has seven stages; the two-rail system has one path parameter, κ, with one smooth crossover and no counterpart of the gap, the maximum mass or the collapse.',
    evidence: 'Static neutron-star sequences integrated for eight equations of state: maximum mass 0.710 solar masses for the free neutron gas and 2.05 for a fit of SLy; compactness at most 0.354 when sound is not faster than light; a radial mode whose squared frequency passes through zero at the maximum mass.',
    statusNote: 'The physics is established and recomputed here; none of it is new. The correspondence of the isolated and overlapping regimes with the nucleus is an analogy. The gap between about 300 and 1.1·10^56 baryons, the onset of gravity, the maximum mass, the collapse and the entropy jump have no counterpart in the two-rail system.',
    external: [
      { href: './observatory/?view=blackHole', label: 'Observatory: horizon workbench' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/From_Nucleus_To_Horizon.pdf', label: 'Section 14 of the paper (30 pages)' },
    ],
  },
  {
    id: 'model-negative-results',
    group: 'applying',
    title: 'Predictions and dictionary rows of the model that failed',
    rank: 20,
    tier: 'holds, mainly internal',
    status: 'obstruction',
    assessed: 'december',
    verification: 'recorded with each test in the paper',
    novelty: 'refutations of proposals made in the project',
    arbitrariness: 4,
    importance: 1,
    statement: 'Of the 49 tests added to the nucleus/horizon paper, 3 record a false statement and 9 a refuted one; of nine candidate rows between the prime gas and a gravitating nuclear fluid, three are kept as analogies and none of the three uses the zeros.',
    evidence: 'A table of 61 tests in the paper, each with its outcome. Tests of 29 November 2026: "degree as mass" holds in degree 1 and fails for products of L-functions in the isolated regime; a largest passive height for a prime-rail weight λ ≠ 1 is not supported up to 10^6. The horizon workbench lists ten candidate correspondences: three adopted as analogies, seven refuted, not adopted or without relation. In the sections on nuclear forces, surface tension and Hawking radiation (version 3 of the paper): five further predictions were tested and none survived; five numbers or claims of the project’s earlier surface-tension work are false as stated or not reproduced; nucleon pairing has no counterpart among primes or zeros.',
    statusNote: 'These results refute proposals made inside the project. 4 of the 49 tests were stated and not run. An AI referee pass on the later sections found no fatal error and nine serious ones, which were fixed; its report is in the repository.',
    external: [
      { href: './observatory/?view=blackHole', label: 'Observatory: horizon workbench (dictionary)' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/sec_c.tex', label: 'Table of tests and outcomes' },
      { path: 'papers/nucleus-horizon/REVISION_NOTES.md', label: 'Revision notes' },
    ],
  },
  {
    id: 'observatory-workbenches',
    group: 'understanding',
    title: 'Observatory workbenches: twin ladder, uranium-238, horizon',
    rank: 21,
    tier: 'holds, mainly internal',
    status: 'visualisation',
    assessed: 'december',
    verification: 'model code with tests',
    novelty: 'display',
    arbitrariness: 4,
    importance: 1,
    statement: 'Three interactive workbenches draw the finite ladders, the rails and bridge, the limiting temperature, the vacuum energy, level statistics of heavy nuclides and a horizon model; each states on screen what it is.',
    evidence: 'Six test files for the model code: table entries are recomputed in JavaScript by direct summation over prime powers, and the packet formula is compared with the main view to rounding. Data tables are built with mpmath at 40 digits. Measured data are shown with their sources (ENSDF, ENDF/B-VIII.0, RIPL-3, AME2020).',
    statusNote: 'Displays in double precision. None evaluates anything about RH. The coupling, the width and the pluck of the liquid-drop model are display parameters; β and P of the finite ladder are model parameters, not a temperature or pressure of ζ.',
    external: [
      { href: './observatory/?view=twinLadder', label: 'Twin-ladder workbench' },
      { href: './observatory/?view=uranium238', label: 'Uranium-238 workbench' },
      { href: './observatory/?view=blackHole', label: 'Horizon workbench' },
    ],
    repo: [
      { path: 'observatory/docs/TWIN-LADDER-NUCLEUS.md', label: 'Workbench documentation' },
      { path: 'observatory/tests/rails-model.test.mjs', label: 'Tests (rails)' },
    ],
  },
  {
    id: 'syk-open-channel',
    group: 'applying',
    title: 'One open channel in the SYK model against the two-rail system',
    rank: 22,
    tier: 'holds, mainly internal',
    status: 'numerical',
    assessed: 'december',
    verification: 'numerical; every realisation stored with its seed; no referee',
    novelty: 'no literature search is recorded',
    arbitrariness: 3,
    importance: 1,
    statement: 'Within the family "chaotic levels plus M equivalent channels", the two-rail system matches the limit of infinitely many weak channels at fixed total strength, not one channel at any coupling.',
    evidence: 'Exact diagonalisation of the SYK model for N = 16 to 32. One random channel gives chi-square reduced widths (relative variance 1.990 ± 0.019, 0.9985 ± 0.0064, 0.4996 ± 0.0028 in the orthogonal, unitary and symplectic classes) and resonance widths that follow the Fyodorov-Sommers one-channel law. With all widths equal, the variance of the time delay, the number of its maxima per level and its autocorrelation agree with the two-rail system within 0.4 to 3 per cent for κ ≤ 0.34.',
    statusNote: 'Produced by an AI system with no referee pass. The store files of the runs and the intermediate arrays behind two tables are not in the repository. For κ ≥ 0.6 the delay variance of the two-rail system is below the limit by the factors 0.93, 0.89, 0.79, 0.61 at κ = 0.6, 1, 2, 4: the zeros are more rigid at long range than a spectrum of the unitary class. The comparison bears on the analogy, not on RH, and makes no statement about real black holes.',
    repo: [
      { path: 'papers/nucleus-horizon/sec_o_syk_open.tex', label: 'Section 18 of the paper (source)' },
      { path: 'papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf', label: 'Paper, version 5 (186 pages)' },
      { path: 'papers/nucleus-horizon/scripts/README.md', label: 'Scripts, seeds and what is stored' },
      { path: 'papers/nucleus-horizon/data/sec_o_syk_open/tables.md', label: 'Full tables of the study' },
    ],
  },
  {
    id: 'thickness-heat-time',
    group: 'understanding',
    title: 'Bridge thickness as a heat time: t = 2a², with an exact formula joining the two-rail model to the de Bruijn-Newman flow',
    rank: 23,
    tier: 'holds, mainly internal',
    status: 'notes',
    assessed: 'december',
    verification: 'proved in the paper; checked numerically at five points; the script was not re-run',
    novelty: 'known in a different form',
    arbitrariness: 2,
    importance: 1,
    statement: 'For heat time t > 0, H_t(2T) = (4√(πt))^(−1) ∫_0^∞ A_a(T) e^(−a²/t) da, where A_a(T) = Re ξ(1/2 + a + iT) is the even rail at thickness a; the levels of the model at thickness a follow the zeros under the flow at t = 2a² up to a remainder of order a⁴.',
    evidence: 'Proposition 21.1 of the nucleus paper, with a short proof: the kernel of A_a is cosh(2au)Φ(u), that of H_t is e^(tu²)Φ(u), and the Gaussian integral of cosh gives the formula. Checked at five points to 2·10^(−14). For the first 640 levels the root-mean-square difference between t_n(a) and the heat-flow position at t = 2a² is 2.1·10^(−7) at a = 0.02 and 4.5·10^(−3) at a = 1/4. The displacement bounds of the two families coincide at t = 2a².',
    statusNote: 'The formula is the classical Gaussian representation of H_t (de Bruijn; Polymath15) written with the rail of the model, so the content is a restatement in the project’s vocabulary. The a⁴ remainder is measured, not bounded, and is not uniform in height (coefficient 0.70 for levels 20 to 150, 1.60 for levels 400 to 640). The thickness is a parameter and not a time: nothing moves in the model, and the relation gives no information on the zeros. The same section finds that the thickness is not a distance to a horizon: three temperature-like quantities demand three different distances.',
    links: [
      { to: '/debruijn-departure', label: 'De Bruijn departure' },
    ],
    repo: [
      { path: 'papers/nucleus-horizon/sec_r_motion.tex', label: 'Section 21 of the paper (source)' },
      { path: 'papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf', label: 'Paper, version 5 (186 pages)' },
      { path: 'papers/nucleus-horizon/scripts/sec_r_motion/t08_thickness.py', label: 'Script of the check' },
    ],
  },
  {
    id: 'route-i-ln2',
    group: 'alternative',
    title: 'Route I: one step of the archimedean argument is not available past ln 2',
    rank: 24,
    tier: 'weakened',
    status: 'obstruction',
    assessed: 'stress-test',
    verification: 'partly confirmed',
    novelty: 'not found in the literature',
    arbitrariness: 3,
    importance: 2,
    statement: 'In the Connes-Consani archimedean argument transcribed to S = {∞, 2}, the sufficient condition E∘Q ≤ c |ĝ(0)|² is not available for support width above ln 2.',
    evidence: 'The cusp fraction 1 − 2^(−k) is proved in notes and checked to 11 digits; the growth of E_S∘Q along the resonant frequencies is numerical.',
    statusNote: 'The cusp fraction is proved in notes and checked to 11 digits. The growth is numerical, with the corr term truncated below the test frequency. Converged spectral values for the window (0, 1]: λ_S(0) = 0.9999974, 1 − λ² = 5.18e-6, corr(ln 2) = 2.776. The record module stores the values for the window [e^−16, 1] (0.9999731, 5.38e-5, 1.458), and its absolute E_S∘Q values are higher by about 18 to 22. Quantities that depend on 1/(1 − λ²) were not rechecked.',
    detail: 'In the transcription of the Connes-Consani archimedean argument to S = {∞, 2}, the error functional has a logarithmic singularity at ρ = 2^k that carries the fraction 1 − 2^(−k) of the singularity of the trace remainder (proved, elementary; one half at ρ = 2, and 1 − p^(−k) for a prime p). Numerically, for support width 2a > ln 2 the composite E_S∘Q grows linearly along the frequencies 2πj/ln 2 (at a = 0.5, j = 32: about +155 at resonance and −265 at anti-resonance with converged values), so the sufficient condition E∘Q ≤ c |ĝ(0)|² used in the archimedean case is not available. This concerns that one step of that argument. Along the tested directions the excess is 1e-4 to 5e-3 of the Weil form, and nothing follows about Weil positivity past ln 2.',
    links: [
      { to: '/rh-novel-routes-roadmap', label: 'Routes A-G roadmap (Route I)' },
      { to: '/routes-roadmap', label: 'Fifty research routes' },
    ],
    repo: [
      { path: 'src/data/rh-route-i-sonine-excess-semilocal-port-2026-09-23.js', label: 'Sonine excess record' },
    ],
  },
  {
    id: 'pole-riesz',
    group: 'independent',
    title: 'Riesz-type truncations of zeta have zeros off the critical line',
    rank: 25,
    tier: 'weakened',
    status: 'interval',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'minor variation',
    arbitrariness: 3,
    importance: 2,
    statement: 'Symmetrised log-Riesz sections of ζ of order 2 have certified zeros off the critical line at height about 8.55·10^11 for five values of N.',
    evidence: 'Interval Newton in Arb, reproduced by three implementations; Lean covers the limit function Σ λ(n) n^(−s) = ζ(2s)/ζ(s), its limit at s = 1 and its sign on (1/2, 1).',
    statusNote: 'The listed instances are certified by interval Newton in Arb and reproduced by three implementations. The general statement is unrefereed. Lean covers only Σ λ(n) n^(−s) = ζ(2s)/ζ(s), its limit 0 at s = 1 and its sign on (1/2, 1). The pole-correction term of the sections plays no role: the zeros are unchanged to 15 digits without it. The thresholds shift by ±1 with the cut convention. "N = 284 is the first failing stage" comes from an uncertified search.',
    detail: 'For log-Riesz weights (1 − log n/log(N+1))^k, the functional-equation-symmetrised sections of ζ of order k = 2 have certified zeros off the critical line at height about 8.55·10^11 for N = 630, 1000, 1250, 1500 and 4000 (N = 1250: Re s = 0.541482496857657). The Liouville-twisted sum at s = 1/2 is positive at N = 36, 291, 2183, 16237 and negative at N = 37, 292, 2184, 16238 for k = 1, 2, 3, 4. An argument in the notes extends the failure to every integer k ≥ 1 and all N ≥ N₀(k), with N₀(k) not explicit. The mechanism is classical (Turán, Haselgrove, Montgomery): at the Liouville point of the prime torus the limit function is ζ(2s)/ζ(s), which is negative on (1/2, 1) and vanishes at s = 1. It applies to every unimodular completely multiplicative twist and to sharp, Cesàro and smooth cut-offs, so it is not specific to ζ and says nothing about zeros of ζ.',
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/box-riesz-order2/RESULT.md', label: 'Riesz sections, all orders' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/lean-harmonic-rh-push/07-liouville-limit/LiouvilleLimitProved.lean', label: 'Lean file (limit function)' },
    ],
  },
  {
    id: 'y-transfer-01758',
    group: 'alternative',
    title: 'Candidate Λ ≤ 0.1758354 (y-transfer with an excision budget)',
    rank: 26,
    tier: 'weakened',
    status: 'candidate',
    assessed: 'stress-test',
    verification: 'partly confirmed',
    novelty: 'minor variation',
    arbitrariness: 4,
    importance: 2,
    statement: 'Λ ≤ 0.1758354 as a computer-assisted candidate obtained without assuming RH; unrefereed and conditional on inherited certificates.',
    evidence: 'Binding lane minima (0.001872347 at N = 690988) and the assembled margin 1.622504e-3 reproduced with independent code. The sweep over 5,309,013 windows, the barrier, the tail lemma and the native-binding lemma were not replayed.',
    statusNote: 'Partly confirmed; not refereed. Lean covers three abstract finite-sum inequalities and one calculus lemma; they are not instantiated from the certificate, and the calculus lemma as stated assumes more than the certificate supplies. The budget B exceeds the realised defect by a factor of about 2e7.',
    afterProof: 'Λ = 0 follows from RH (with Rodgers-Tao). This value was obtained without assuming RH and is kept as the record of that method; it changes no refereed bound.',
    detail: 'An unrefereed computer-assisted candidate. Instantiating Polymath15 Theorem 1.2 at t₀ = 1583/10000, y₀² = 87677/2500000, X = 6000000185827 with an optimised 287-term mollifier gives Λ ≤ 879177/5000000 = 0.1758354, conditional on a barrier certificate inherited from the 0.1787854 package, window-freeze and tail lemmas written for another parameter row, a native-binding lemma, the prose y-transfer Theorems B and C, and four Arb verifiers. The review reproduced the binding lane minima with independent code (0.001872347 at N = 690988) and the assembled margin 1.622504e-3. It did not replay the lane sweep over 5,309,013 windows, the full y-Dini run, the barrier, the tail lemma or the native-binding lemma. Termwise monotonicity fails, as the proof note says, with a realised defect of about 1e-11 against the certified budget B ≤ 2.4958e-4. The certificate fails at y₀ → 0.186, t₀ → 0.1580 or N → 680000; 0.1758354 is where this mollifier’s triangle bound reaches zero at x = X.',
    links: [
      { to: '/lambda-01758354-candidate', label: 'Candidate Λ ≤ 0.1758354' },
      { to: '/lambda-bounds', label: 'Λ bounds ledger' },
    ],
  },
  {
    id: 'pick-hankel',
    group: 'alternative',
    title: 'Pick positivity for K ≤ 12 and the anchor Hankel-pair rule',
    rank: 27,
    tier: 'weakened',
    status: 'interval',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 4,
    importance: 2,
    statement: 'Real-node Pick matrices of ξ′/ξ(1/2 + x) are positive semidefinite for K ≤ 12, as a consequence of the zero verification to 3·10^12.',
    evidence: 'Arb certificate, replayed through the project’s own script; the Davenport-Heilbronn pivots confirmed by an independent algorithm; the jet-matrix identity Lean-checked for an arbitrary real sequence.',
    statusNote: 'The Davenport-Heilbronn pivots are confirmed by an independent algorithm. The K-node certificate was replayed only through the project’s own script, and its lemmas have had one internal referee pass. The jet-matrix identity is Lean-checked for an arbitrary real sequence; ξ does not appear in the Lean file. The orders 149, 150, 218, 219 are those of the jet matrix and of node sets near the centre.',
    detail: 'For K ≤ 12, every real-node Pick matrix of ξ′/ξ(1/2 + x) is positive semidefinite (positive definite for K ≤ 7 as written; for K = 8 to 12 only after a fix to the auxiliary function that has not been applied). This follows from zero verification to 3·10^12 (Platt-Trudgian) by an Arb certificate and gives no new information on zeros. The number 12 is where the run stopped: 13 and 14 pass in one replay of the same script, and K = 12 fails if the verified height is lowered to 3·10^10. At the centre x = 0 the Taylor (jet) matrix of the kernel is congruent to 2 H0 ⊕ 2 H1 for the two Hankel matrices of the Grommer and Stieltjes criteria, and the first order at which that jet matrix is not positive definite is min(2 K0 − 1, 2 K1). For Davenport-Heilbronn, H0 has negative pivots at 75 and 110 and H1 at 75 and 109, so the jet matrix first fails at order 149. For Pick matrices the first failing order depends on the node set: 149 for nodes near the centre, 153 to 164 for the other sets tested, and none through 170 for the nodes 1, 2, …, 170. 48 of 48 random 12-node Pick matrices of Davenport-Heilbronn are positive definite.',
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/equivalence-and-pick/pick/NEXT_STAGE.md', label: 'Pick certificate for K ≤ 12' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/stack-antibridge/RESULT.md', label: 'Anchor identity and failure-order rule' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/lean-harmonic-rh-push/03-anchor-hankel/AnchorHankelProved.lean', label: 'Lean file (jet matrix)' },
    ],
  },
  {
    id: 'twistor',
    group: 'understanding',
    title: 'Twistor pages (illustration) and a bound for a truncated Hankel operator',
    rank: 28,
    tier: 'weakened',
    status: 'interval',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'minor variation',
    arbitrariness: 4,
    importance: 2,
    statement: '‖H_{1/4,L}‖ ≤ 49999/50000 for every 1 < L ≤ 3/2 for Suzuki’s truncated Hankel operator; the twistor pages of the site are illustrations by analogy.',
    evidence: 'mpmath interval arithmetic; rebuilt independently in floating point; not redone in Arb.',
    statusNote: 'The certificate uses mpmath interval arithmetic and was rebuilt independently in floating point; it was not redone in Arb. A Lean file contains a diagram chase and was not compiled in the review. The certified window gives no information on zeros. In the /twistor illustration, |χ(s)| = 1 holds on σ = 1/2 and also at points off the line, and χZ is not the dual twistor of the same encoding.',
    detail: 'The twistor pages are illustrations by analogy; no twistor duality for ζ is established. The established content is an interval-arithmetic bound for Suzuki’s truncated Hankel operator built from ξ(z−a)/ξ(z+a): ‖H_{1/4,L}‖ ≤ 49999/50000 for every 1 < L ≤ 3/2, and ‖H_{a,L}‖ ≤ 2^(−a) for 0 < a ≤ 1 and L ≤ 1.02259. For L ≤ 3/2 the operator depends only on the gamma factor and the Euler factor at 2, so the bound cannot depend on any zero. Numerically the Davenport-Heilbronn function satisfies the same inequality at L = 3/2 (norm 0.880) and exceeds 1 only from L about 7 (1.049 at L = 8). The operator built from the absolute value of the kernel at a = 1/4, L = 3/2 has norm greater than 1.049. The wide bridge R_{3/2}(w) = X(w − 3/2)/X(w + 3/2), X(w) = ξ(1/2 + w), with a chosen rational factor is the classical width-3/2 ξ-ratio intertwiner in other language; it is a contraction for Re w > 0.',
    links: [
      { to: '/twistor', label: 'Twistor duality (illustration)' },
      { to: '/viz-twistor-dual-intertwiner', label: 'Twistor dual intertwiner view' },
    ],
    repo: [
      { path: 'research/twistor-bridge-2026-10-03/README.md', label: 'Twistor bridge package and signed certificate' },
    ],
  },
  {
    id: 'obstruction-map',
    group: 'alternative',
    title: 'Obstruction map',
    rank: 29,
    tier: 'weakened',
    status: 'obstruction',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 4,
    importance: 2,
    statement: 'A table of 234 attempted routes to RH, each with the step where it stops and, where one exists, a function with zeros off the line that satisfies the hypotheses the route uses.',
    evidence: '18 numerical facts about the control functions recomputed. No row verdict was replayed.',
    statusNote: 'The numerical facts about the control functions reproduce (18 recomputed). No row verdict was replayed; 132 lanes had one internal referee and 10 none; 21 sub-claims marked proved were later broken by internal passes. The copy in this repository is a shorter version (118 rows by its README, 196 lane records). The panel of controls is not fixed: it grew from 9 to 24 tabulated controls during the campaign. No control has the functional equation, an Euler product and an off-line zero together. One part of the stopping condition depends on the unrefereed zero-free half-plane Re s > 7/8.',
    afterProof: 'The table records where each route stopped before the formal proof. No route in it has since been completed, and the control functions still show which hypotheses are insufficient on their own.',
    detail: 'A table of attempted routes to RH (234 rows and 220 lane records in the copy reviewed), each with the step where it stops and, where one exists, an explicit function with zeros off the line that satisfies the hypotheses the route uses (Davenport-Heilbronn, the backward heat flow of ξ, ζ(s+a)ζ(s−a), sign twists, prime-deletion products and others). No route produced an inequality that locates zeros. All 220 lanes score 0 of 4 on the requirements R1 to R4; by the scoring rule any restatement or control-passing lane scores 0, so the score does not rank lanes. The common stopping condition was written down after the first 123 rows and then used as the filter for the remaining 111. The table is a record of this search. It is not a theorem and not a proof that other routes fail.',
    links: [
      { to: '/rh-research-modules', label: 'RH research modules' },
      { to: '/what-we-know', label: 'What we know' },
      { to: '/no-gos', label: 'No-go theorems (list)' },
    ],
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/OBSTRUCTION_MAP.md', label: 'Obstruction map (shorter copy)' },
      { path: 'research-checkpoints/rh-push-2026-11-16/campaign/METRIC.md', label: 'Requirements R1 to R4' },
      { path: 'research-checkpoints/rh-push-2026-11-16/campaign/SCOREBOARD.md', label: 'Campaign scoreboard' },
    ],
  },
  {
    id: 'lambda-0116',
    group: 'alternative',
    title: 'Λ ≤ 0.116091, conditional',
    rank: 30,
    tier: 'weakened',
    status: 'conditional',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'minor variation',
    arbitrariness: 4,
    importance: 1,
    statement: 'Λ ≤ 0.116091488672439 holds if three inputs that are not established hold.',
    evidence: 'The arithmetic from the tables to the value was re-derived by three code paths. The inputs H1, H2 and H4 were not checked.',
    statusNote: 'Conditional on H1, H2 and H4, and on H3, which is refereed. The Lean theorem takes the head wall, first contact, contact exclusion and the validity of every table entry as hypotheses. If the 89 partly uncertified floors are lowered by the allowance 0.0023, the stored schedule fails (62 admissibility failures) and the value would have to be re-run.',
    afterProof: 'H1 (no zero with Re s > 7/8) is a consequence of RH, and so is Λ = 0 (with Rodgers-Tao). If RH is taken from the formal proof, this value adds nothing to Λ = 0; without it the value stays conditional on H1, H2 and H4. Importance is 1 in this assessment (2 in the review of 21 November).',
    detail: 'Λ ≤ 0.116091488672439 holds if three inputs that are not established hold. (H1) ζ has no zero with Re s > 7/8 (openai/math family 003; a Lean proof exists; not refereed). (H2) The analytic statements of D. J. Raymond’s decreasing-barrier chain (Zenodo 10.5281/zenodo.22867547; not refereed). (H4) This project’s own 468 floor entries and 59 kernel rows, which are internal and partly uncertified: 89 floor entries, used on 11,304 of 59,439 substeps, rest on a measured allowance of 0.0023 and an unreviewed lemma. It also uses (H3), the Platt-Trudgian verification of RH to height 3000175332800, which is refereed. With H1, H2 and H3 only, the value is 0.118505710922701. The arithmetic from the tables to both numbers was re-derived by three code paths; H1, H2 and H4 were not checked. The digits beyond "about 0.116" are an output of tuning. D. J. Raymond has deposited 0.116398 (Zenodo 23272725, 10 October 2026) by the same method and 0.107965 (Zenodo 23752103) by a re-engineered version, under the same half-plane; both are unrefereed.',
    links: [
      { to: '/lambda-0116091', label: 'Λ ≤ 0.116091' },
    ],
    repo: [
      { path: 'papers/lambda-qrh-0.116091/DEPENDENCIES.md', label: 'Dependencies of the draft' },
    ],
  },
  {
    id: 't3-zero-free-strip',
    group: 'alternative',
    title: 'Twin-ladder T3 is a zero-free strip statement',
    rank: 31,
    tier: 'weakened',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known',
    arbitrariness: 2,
    importance: 1,
    statement: 'The twin-ladder condition T3(a) is the de Branges kernel condition for Ξ(z + ia); it holds if ζ has no zero with Re s > 1/2 + a.',
    evidence: 'Sketch in notes, following Lagarias 2005; no Lean and no interval certificate.',
    statusNote: 'A restatement of known theory; sketch in notes; no Lean and no interval certificate. The figure 1e-30 quoted with this item is the rounding error of the angle-addition formula at 40 digits and involves neither Φ nor ζ. The repository’s channel numerics are at shift a/2.',
    afterProof: 'The condition for every a > 0 named here is equivalent to RH by a classical theorem. RH has a Lean 4 proof certified as a formal statement and proof on 21 November 2026 (no human referee report published); the equivalence is not formalised in this project, and this item proves nothing about zeros.',
    detail: 'With the de Bruijn profile Φ, E_a(z) = Ξ(z + ia) = ξ(1/2 + a − iz) by angle addition, and T3(a) is the de Branges kernel condition for E_a. T3(a) holds if ζ has no zero with Re s > 1/2 + a. The converse at a fixed a fails in one configuration, off-strip zeros at one ordinate placed mirror-symmetrically about height a, which is not excluded unconditionally. T3(a) for every a > 0 is equivalent to RH. This is known: the argument is that of Lagarias 2005 (Lemmas 2.1 and 6.1, stated there for a ≥ 1/2 and under RH). The statement holds verbatim for the Davenport-Heilbronn function, whose kernel changes sign between a = 0.3085 and 0.3086, at its off-line zero (b = 0.30852). T3 restates the zero-free strip; it is not a mechanism for proving one.',
    links: [
      { to: '/concept/t3-strip', label: 'Concept: T3 as a zero-free strip' },
      { to: '/project-dag', label: 'Project attempts DAG' },
      { to: '/shift-bridge-positivity', label: 'Shift-bridge positivity' },
    ],
  },
  {
    id: 'gaussian-proxy',
    group: 'understanding',
    title: 'Gaussian convolution of H_0 is the de Bruijn flow at negative time',
    rank: 32,
    tier: 'weakened',
    status: 'numerical',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known',
    arbitrariness: 2,
    importance: 1,
    statement: 'Gaussian convolution of H_0 with variance 2τ equals the de Bruijn function H_{−τ}.',
    evidence: 'Classical identity (the Polymath15 heat-kernel formula at t < 0); the proxy counts and merger times are numerical.',
    statusNote: 'The identity is classical; the proxy counts and merger times are numerical. "Exact" applies to convolution of H_0, not to the implemented Z-based proxy. The merger is a property of the flow, not a numerical artifact. The record module’s headline merger time was −1.8837, from a double-precision run; it was corrected on 11 December 2026 to −1.877909.',
    detail: 'Gaussian convolution of H_0 with variance 2τ equals the de Bruijn function H_{−τ}. This is the Polymath15 heat-kernel formula (section 4) read at t < 0. The proxy implemented on the site averages the Riemann-Siegel Z function, not Ξ; its real zeros correspond one-to-one with those of the exact flow, shifted by about 1.45 τ in γ in the tested range. First pair merger: t = −1.877909 for the exact flow and −1.8766 for the proxy. Window counts of the proxy match the exact flow only when no shifted zero crosses a window edge: on γ in [10, 52] they agree at every τ tested, and on [10, 80] the proxy gives 7, 7, 5 against the exact 6, 6, 4 at τ = 2, 3, 5. Monotonicity of a window count (de Bruijn, Theorem 13, with a jet lemma) needs the hypothesis that no zero crosses the window ends.',
    links: [
      { to: '/viz-imp34825-winding-count-ladder', label: 'Exact de Bruijn winding count ladder' },
      { to: '/debruijn-departure', label: 'De Bruijn departure' },
    ],
  },
  {
    id: 'flow-blindness',
    group: 'alternative',
    title: 'Flow-blindness no-go',
    rank: 33,
    tier: 'weakened',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 1,
    statement: 'Conditions on the profile that are preserved under multiplication by exp(−εu²) cannot imply that all zeros of the cosine transform are real.',
    evidence: 'Written argument: the contrapositive of Λ ≥ 0 (Rodgers-Tao 2020). The Lean file is an abstract skeleton with the analytic facts as hypotheses.',
    statusNote: 'The Lean file is an abstract skeleton: H is an arbitrary family, and Λ ≥ 0, the de Bruijn-Newman characterisation and the flow identity are hypotheses. It was read, not rebuilt, in the review. Not supported: that a proof needs arithmetic input; total positivity as a member of the class (Φ itself has a negative 5×5 Toeplitz minor, −1.847e-9); kernel positivity as flow-invariant; a corollary for T3.',
    detail: 'If a set of conditions on the profile holds for the de Bruijn-Newman profile Φ and is preserved under multiplication by exp(−εu²) for ε > 0, it cannot imply that all zeros of the cosine transform are real. This is the theorem Λ ≥ 0 (Rodgers-Tao 2020) read contrapositively; for classes closed under every ε, Newman’s 1976 result suffices. It does not follow that arithmetic input is required: the non-arithmetic profile exp(−cosh u − 1.5u²) is even, positive, log-concave and rapidly decaying, and its transform has the zero 11.635 + 1.283 i. The properties for which closure is proved (evenness, positivity, log-concavity, decay bounds) were already known to be insufficient, and the hypotheses the project’s own programme uses (kernel positivity, Weil positivity) are not preserved by the damping, so the statement does not apply to them.',
    links: [
      { to: '/flow-blindness-no-go', label: 'Flow-blindness no-go' },
      { to: '/formalization-status', label: 'Formalization status' },
    ],
    repo: [
      { path: 'formalization/lean-aristotle/flow_blindness/RequestProject/Main.lean', label: 'Lean file (abstract skeleton)' },
    ],
  },
  {
    id: 'pr48-weil',
    group: 'alternative',
    title: 'The PR-48 residual quantity is the Weil explicit-formula form on one-sided tests',
    rank: 34,
    tier: 'weakened',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 1,
    statement: 'The PR-48 residual quantity equals the zero side of the Weil explicit formula on one-sided exponential tests.',
    evidence: 'Proof in notes; Arb check (absolute difference 1e-34 to 1e-49); Lean (7 files, recompiled in the review) proves the Pick/Schur equivalence only.',
    statusNote: 'Lean: 7 files, standard axioms, no sorry, recompiled in the review. The identity with the explicit formula and the equivalence with RH are in notes with internal review only; they are not in Lean.',
    detail: 'On finite sums v(t) = Σ b_j e^(−x_j t) with rates x_j > 1/2, the PR-48 residual quantity of eq. (21) equals Σ b_i b̄_j (L(x_i) + L(x_j))/(x_i + x_j) with L(x) = ξ′/ξ(1/2 + x), which is the zero side of the Weil explicit formula for the one-sided test (proved in notes; checked in Arb, absolute difference 1e-34 to 1e-49). Lean proves one statement: for Mathlib’s ξ, non-negativity of every Schur defect is equivalent to positive semidefiniteness of every real-node Pick matrix with nodes above 1/2. The link to RH is in Lean only with two analytic statements as hypotheses. A version with a margin θ < 1 is refuted on the full exponential class only. The identity is the explicit formula and holds equally for L(s, χ₄). With a planted off-line zero at heights 10, 17.5, 23, 31.5, 45, the finite-order test first detects it at orders 7, 12, 18, 29, 43 in one node family; in the other two families tested the zero at height 45 is not detected through order 48.',
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/equivalence-and-pick/eq48/RESULT.md', label: 'Equivalence note' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/b-lean-eq48/RESULT.md', label: 'Lean formalisation report' },
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/b-lean-eq48/Eq48Xi.lean', label: 'Lean file (ξ instance)' },
    ],
  },
  {
    id: 'anti-bridge-square',
    group: 'alternative',
    title: 'Anti-bridge reflection and the bridge energy as a square',
    rank: 35,
    tier: 'weakened',
    status: 'obstruction',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 1,
    statement: 'The cutoff bridge energy is a sum of squares exactly when RH holds; the Hankel matrices H0, H1 of ξ are positive definite through order 100.',
    evidence: 'Proofs in notes; the finite tables are ball-arithmetic computations, reproduced by two independent routes.',
    statusNote: 'Proofs in notes; the finite tables are ball-arithmetic computations, reproduced by two independent routes. The lanes’ own verdict is "precise obstruction". A positive square factorisation exists only under RH; without RH the form has at most one negative direction per off-line pair, and equality with the number of pairs is quoted, not proved.',
    afterProof: 'The condition for every a > 0 named here is equivalent to RH by a classical theorem. RH has a Lean 4 proof certified as a formal statement and proof on 21 November 2026 (no human referee report published); the equivalence is not formalised in this project, and this item proves nothing about zeros.',
    detail: 'For F(x) = ξ(1/2 + x), L = F′/F, P = [(L_i + L_j)/(x_i + x_j)] and B = [−(L_i − L_j)/(x_i − x_j)]: W(v_b ± J v_c) = b′Pb + c′Pc ± 2 b′Bc, so adding the reflected form removes B and leaves P ⊕ P. The bound −P ≤ B ≤ P at all orders holds exactly when M(s) = L(x)/(2x), s = x², is a Stieltjes function, which is equivalent to RH. The cutoff bridge energy is a sum of squares exactly when RH holds; otherwise it is an indefinite form. Both restate classical criteria (Stieltjes and Grommer; de Branges and Lagarias) and hold for any real even entire function of order at most 1; no Euler product is used. Finite checks: the Hankel matrices H0, H1 of ξ are positive definite through order 100, and for Davenport-Heilbronn the first negative pivot is at order 75. Order 100 reflects roughly the first 50 zeros: a planted off-line quartet at height 150 is first detected at order 99, and one at height 300 is not detected.',
    external: [
      { href: './observatory/', label: 'Observatory (anti-bridge markers)' },
    ],
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/geometric-lanes/g-antibridge-cancel/RESULT.md', label: 'Bridge and anti-bridge forms' },
      { path: 'research-checkpoints/rh-push-2026-11-16/geometric-lanes/g-spinor-square-root/RESULT.md', label: 'Square-root (Hankel block) form' },
      { path: 'rigorous/torus-heat-antibridge-2026-11-09/README.md', label: 'Torus heat flow and the opposite bridge' },
    ],
  },
  {
    id: 'bridge-shear',
    group: 'alternative',
    title: 'Bridge shear and bridge energy',
    rank: 36,
    tier: 'weakened',
    status: 'notes',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known in a different form',
    arbitrariness: 3,
    importance: 1,
    statement: 'Four identities and one finite certificate for the de Branges kernel K_a of Ξ(z + ia); none concerns the location of zeros.',
    evidence: 'The identities were replayed numerically at new points with no discrepancy; the norm identity for rank-2 skew kernels is Lean-checked (file read, not rebuilt); one 2×2 Gram matrix certified positive.',
    statusNote: 'The identities were replayed numerically at new points with no discrepancy. Their content is known in other variables (Sondow-Dumitrescu; Hermite-Biehler). The Lean file was read, not rebuilt. By de Branges’ theorem a finite Gram test carries no information beyond the pointwise inequality at its nodes, and the one shipped certificate does not distinguish ζ from a function with zeros off the line. The certifier’s verify step reports "invalid" under a different Python minor version because its hash includes the version.',
    afterProof: 'The condition for every a > 0 named here is equivalent to RH by a classical theorem. RH has a Lean 4 proof certified as a formal statement and proof on 21 November 2026 (no human referee report published); the equivalence is not formalised in this project, and this item proves nothing about zeros.',
    detail: 'Four items, none about the location of zeros. (1) An exact paired-coordinate double-integral formula for the de Branges kernel K_a of E_a(z) = Ξ(z + ia) in r = (u+v)/2, s = (v−u)/2, K_a is not the sum of a positive one-dimensional "diagonal channel" and a remainder: the set u = v has measure zero, and the ratio of that channel to the true kernel ranges from 1.4 to 5·10^7 at the points tested and is unbounded with height. (2) The raw shear Φ(u)Φ(v) sinh(a(v−u)) is a rank-2 skew kernel, so it is not positive by itself; the norm identity for such kernels is Lean-checked. (3) W_h(t)/h is a strip-Poisson average of P_a and splits as E₊ − E₋; the identity uses no arithmetic and holds for the Davenport-Heilbronn function. (4) One 2×2 Gram matrix at a = 1/8, nodes i/4 and 1/2 + i/3, is certified positive (eigenvalues 9.456e-8 and 9.081e-4); the same matrix for Davenport-Heilbronn is also positive (2.337e-5 and 2.013e-2). Positivity of K_a for a ≥ 1/2 is classical; for every a > 0 it is equivalent to RH.',
    links: [
      { to: '/hidden-square-program', label: 'Shear kernel and its repair' },
      { to: '/sign-switching', label: 'Sign-switching contours and boundary-energy explorer' },
      { to: '/shift-bridge-positivity', label: 'Shift-bridge positivity' },
      { to: '/twin-ladder', label: 'Twin-ladder explorer' },
    ],
    repo: [
      { path: 'rigorous/shear_gram/README.md', label: 'Finite shear-Gram certifier' },
      { path: 'formalization/paper/sign_switching_energy_2026-11-07.md', label: 'Sign-switching energy note' },
      { path: 'src/data/shear-kernel-repair-2026-08-28.js', label: 'Shear kernel repair record' },
    ],
  },
  {
    id: 'pt-floor',
    group: 'alternative',
    title: 'What binds Λ ≤ 0.2',
    rank: 37,
    tier: 'weakened',
    status: 'numerical',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'known',
    arbitrariness: 4,
    importance: 1,
    statement: 'In the Polymath15 criterion the admissible Λ is a function of the verified zero height: 0.20 at X = 5·10^12 and 0.19 at X = 2·10^13.',
    evidence: 'The weak form is printed in Polymath15, section 10. The main-term figures are a float64 calculation by two independent implementations (agreement 3e-4).',
    statusNote: 'A float64 main-term calculation by two independent implementations (agreement 3e-4); no proof, certificate or Lean statement. Whether a sum-of-squares, Carleman or Putinar method can move the value depends on where it is applied: to the compact barrier check it cannot, to the lower bound in the asymptotic region it can. The lower-bound column of Table 1 is matched to ±25%, depending on the reading. In the audit module "e_C = 0.955" is the mass of Polymath15 eq. (88), and the "10×" gap is 3.3× in height.',
    detail: 'In the Polymath15 criterion (Theorem 1.2 with the Euler-2 Lemma 10.1 and the target 0.03), the admissible Λ is a function of the verified zero height: Table 1 gives 0.20 at X = 5·10^12 and 0.19 at X = 2·10^13. Re-certifying the barrier, which is a pass/fail check on a compact region, does not change the value. This is printed in Polymath15, section 10. The stronger form, that more verified height is the only lever, does not hold: at the fixed height 3·10^12 a main-term calculation of the corner test passes at 0.197 with the Euler-2 mollifier, 0.183 with primes 2, 3, 5, 0.181 with primes up to 7 and 0.180 with primes up to 11. These figures omit the error terms and the barrier run and are not bounds on Λ. The stronger mollifier is the one used in Polymath15, section 8.5.',
    links: [
      { to: '/pt-floor-audit', label: 'What binds Λ ≤ 0.2 (audit)' },
      { to: '/verified-height-lever', label: 'Verified zero height as a lever' },
    ],
  },
  {
    id: 'observatory-surfaces',
    group: 'understanding',
    title: 'Zeta on the torus, the sphere and the Klein surface',
    rank: 38,
    tier: 'weakened',
    status: 'visualisation',
    assessed: 'stress-test',
    verification: 'confirmed in a weaker form',
    novelty: 'certificate of a known fact',
    arbitrariness: 4,
    importance: 1,
    statement: 'An interactive display of ζ, ξ and the de Bruijn-Newman heat family on the plane, sphere, torus and Klein surface, with three interval-arithmetic checks.',
    evidence: 'The renderer is floating point; the checks M1 to M3 rest on Arb and exact rational arithmetic.',
    statusNote: 'The renderer is floating point; M1 to M3 rest on Arb and exact rational arithmetic. The Laurent-mode decay holds for any holomorphic function and is not a transport law of ζ. The window |τ| ≤ 0.05 in M2 is about 1/24 of the range in which the zero stays in the disc (−1.2022 < τ < 1.2133), and the certificate’s bound 2.897e-4 is 11.5 times the true perturbation 2.52e-5. The README label "Certified quartet channels at τ = −0.13" refers to the model polynomial.',
    detail: 'An interactive display of ζ, the completed ξ and the de Bruijn-Newman heat family on the plane, the sphere, an elliptic torus (a double cover) and its Klein and annulus quotients. Three interval-arithmetic checks accompany it. (M1) The 1517 zeros of ζ with 0 < Im s < 2000 are simple and on the critical line. (M2) For −1/20 ≤ τ ≤ 1/20 the heat family has exactly one zero, simple and on the line, in the disc of radius 7/20 about 1/2 + 14.134725141734693 i. (M3) A quartic model polynomial with closed-form roots has four simple real roots in disjoint discs for 0 ≤ u ≤ 0.13; this is not a statement about ζ. The symmetry identities used (the involutions on the chart, f∘A = conj f, Laurent-mode decay on zero-free annuli) are classical and hold for functions with zeros off the line. The checks give information only about the zeros tested.',
    external: [
      { href: './observatory/', label: 'Observatory' },
    ],
    repo: [
      { path: 'observatory/README.md', label: 'Observatory documentation' },
      { path: 'research-checkpoints/rh-push-2026-11-16/geometric-lanes/g-klein-bottle-seam/RESULT.md', label: 'Klein seam invariants (lane note)' },
      { path: 'rigorous/klein-annulus-coupling-2026-11-14/README.md', label: 'Klein phase transport versus annulus energy' },
      { path: 'research-checkpoints/rh-push-2026-11-16/geometric-lanes/SYNTHESIS_GEOMETRIC.md', label: 'Synthesis of the geometric lanes' },
    ],
  },
  {
    id: 'catalan-ladder',
    group: 'independent',
    title: 'Catalan signed ladder: two integral identities',
    rank: 39,
    tier: 'not established',
    status: 'withdrawn',
    assessed: 'stress-test',
    verification: 'partly confirmed',
    novelty: 'known in a different form',
    arbitrariness: 4,
    importance: 1,
    statement: 'Two integral identities over the unit square are correct; the claimed obstruction to proving Catalan’s constant irrational does not hold.',
    evidence: 'Identities confirmed by 60-digit quadrature and by hand.',
    statusNote: 'The identities were confirmed by 60-digit quadrature and by hand; they are routine. The same device gives five generators for L(2, χ₋₃), not at most 3. An external Lean-formalised claim about G (2026-10-06) is not peer reviewed and is not a result of this project.',
    detail: 'Two identities over the unit square are correct: ∫∫ (2x−1)(2y−1)/(1−xy) dx dy = 5ζ(2) − 8 and ∫∫ (2x−1)(2y−1)/(1+x²y²) dx dy = G − π + 2 ln 2 + π²/12, with G Catalan’s constant. They do not give an obstruction to proving G irrational. The generator count "period dimension 2 against 5" does not separate the cases: 5 is an upper bound on the dimension of a span, the same device on the conductor-3 kernel 1/(1+xy+x²y²) also produces five generators, and L(2, χ₋₃) is proved irrational (Calegari-Dimitrov-Tang). The π term is not forced: with the page’s own kernel and P₀(x)P₂(y) the integral is G − 3 + 3 ln 2, and Zudilin’s 2003 recurrence gives rational forms u_n G − v_n in 1 and G alone. Those known forms do not prove irrationality because they decay at rate 2.406 per step against denominators growing at about 6.77 (proved bound 8.77). Irrationality of G is open in the refereed literature.',
    links: [
      { to: '/catalan-signed-ladder', label: 'Catalan signed ladder' },
      { to: '/irrationality-pipeline', label: 'Irrationality pipeline' },
    ],
  },
  {
    id: 'hidden-square',
    group: 'alternative',
    title: 'Hidden-square program and the statement ‖V‖ ≤ 1',
    rank: 40,
    tier: 'not established',
    status: 'withdrawn',
    assessed: 'stress-test',
    verification: 'refuted',
    novelty: 'known in a different form',
    arbitrariness: 5,
    importance: 1,
    statement: 'Not established: ‖V_{a,Φ}‖ ≤ 1 for every a > 0 is false (it fails for a ≥ 31.6214), and it is not equivalent to positivity of the shifted kernel.',
    evidence: 'The lane’s Arb certificate (not rerun) and two floating-point and mpmath replays.',
    statusNote: 'Refuted as worded. The bracket for a* rests on the lane’s Arb certificate, which was not rerun, and on two floating-point and mpmath replays; "holds for a ≤ a*" uses Φ ≥ 0. Measured norms about 5000 times below 1 reflect the size of Φ² and are not evidence. The normalised replacement ‖R‖ ≤ 1 is a restatement of K_a ≥ 0 by the repository’s own account; the review did not re-derive it.',
    detail: 'Not established. The statement ‖V_{a,Φ}‖ ≤ 1 for every a > 0 is false: in the repository’s normalisation it holds for a ≤ a* and fails for a ≥ 31.6214, with 31.6213 < a* < 31.6214. It is not equivalent to positivity of the shifted kernel K_a in either direction: ‖V‖ scales as c² under Φ → cΦ, and K_a ≥ 0 is scale-invariant. It does not separate ζ from the Davenport-Heilbronn kernel, for which ‖V‖ is 0.012 to 0.074 on the band of a where its K_a is indefinite. The conjectures of sections 15 to 27 of the twin-ladder draft are therefore not reduced to it; at least seven of them (15.1, 16.4, 16.6, 17.3, 18.1, 25.2, 25.3) are separate phrasings of the classical Hermite-Biehler form of RH, K_a ≥ 0 for every a > 0. K_a is not K_diag + shear: the complement of the shear is not positive semidefinite (value −9.04e-8 at z = 26.5 + 5i, a = 0.5).',
    links: [
      { to: '/hidden-square-program', label: 'Hidden-square program' },
      { to: '/collapse-chain', label: 'Collapse chain' },
      { to: '/volterra-bound', label: 'Volterra norm bound' },
    ],
    repo: [
      { path: 'research-checkpoints/rh-push-2026-11-16/fleet-lanes/b-volterra-norm/RESULT.md', label: 'Decision of ‖V‖ ≤ 1' },
    ],
  },
];

export const KEY_RESULTS = Object.freeze(
  RAW.map((r) => Object.freeze({
    links: [],
    external: [],
    repo: [],
    evidence: null,
    detail: null,
    afterProof: null,
    why: null,
    ...r,
    inPreparation: r.tier === 'in preparation',
    review: r.assessed === 'stress-test'
      ? Object.freeze({
        verdict: `${STRESS_TEST_DIR}${r.id}/VERDICT.md`,
        referee: `${STRESS_TEST_DIR}${r.id}/REFEREE.md`,
      })
      : null,
  })),
);

export const KEY_RESULTS_COUNT = KEY_RESULTS.length;

// True when at least one item carries a rank.
export function hasRanking(items = KEY_RESULTS) {
  return items.some((r) => typeof r.rank === 'number' && Number.isFinite(r.rank));
}

// Counts of items per importance score, highest first: [{ score, n }].
export function importanceCounts(items = KEY_RESULTS) {
  return [5, 4, 3, 2, 1].map((score) => ({ score, n: items.filter((r) => r.importance === score).length }));
}

// Items of one direction, in rank order.
export function groupItems(groupId, items = KEY_RESULTS) {
  return items.filter((r) => r.group === groupId).sort((a, b) => a.rank - b.rank);
}

// Ranked view: items sorted by rank (unranked last, in file order), cut into
// consecutive runs that share a tier. With `withEmptyTiers`, every tier of
// KEY_RESULT_TIERS that has no item is added as a section with an empty item
// list and the sections are put in tier order, so the page can say that a tier
// is empty.
export function rankedSections(items = KEY_RESULTS, { withEmptyTiers = false } = {}) {
  const ranked = (r) => typeof r.rank === 'number' && Number.isFinite(r.rank);
  const sorted = items
    .map((r, i) => ({ r, i }))
    .sort((a, b) => {
      const ra = ranked(a.r); const rb = ranked(b.r);
      if (ra && rb) return a.r.rank - b.r.rank || a.i - b.i;
      if (ra !== rb) return ra ? -1 : 1;
      return a.i - b.i;
    })
    .map((x) => x.r);
  const sections = [];
  for (const r of sorted) {
    const tier = ranked(r) ? (r.tier || null) : 'Not yet ranked';
    const last = sections[sections.length - 1];
    if (last && last.tier === tier) last.items.push(r);
    else sections.push({ tier, items: [r] });
  }
  if (!withEmptyTiers) return sections;
  const order = KEY_RESULT_TIERS.map((t) => t.tier);
  const pos = (s) => { const i = order.indexOf(s.tier); return i < 0 ? order.length : i; };
  const present = new Set(sections.map((s) => s.tier));
  const all = [...sections, ...order.filter((t) => !present.has(t)).map((t) => ({ tier: t, items: [] }))];
  return all
    .map((s, i) => ({ s, i }))
    .sort((a, b) => pos(a.s) - pos(b.s) || a.i - b.i)
    .map((x) => x.s);
}
