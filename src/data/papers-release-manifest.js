/**
 * @module data/papers-release-manifest
 * @fileoverview Ordered manifest of releasable papers (and planned future
 * releases). Consumed by src/pages/PapersDownloadPage.jsx for the
 * in-app downloads index. Withdrawn artifacts remain in repository history
 * for provenance but are not offered as current downloads.
 *
 * RELEASE PHILOSOPHY
 * ------------------
 * The mathematical results compose in stages, each defensible standalone:
 *
 *   Entry 1 (WITHDRAWN): its finite-N headline depended on undischarged C_H
 *       and was incorrectly labeled an unconditional theorem.
 *
 *   Entry 2 (PRIVATE REFEREE DRAFT): the immutable review-01787854-v3
 *       standalone package proposes an unconditional computer-assisted proof
 *       of Lambda <= 0.1787854. Its exact replays pass, but the mathematics
 *       remains unreviewed and the bound is not established.
 *
 *   Entry 3 (PLANNED): companion note converting Theorem 2 conditional to
 *       UNCONDITIONAL via either (a) cloud-extended N=10^7 sweep
 *       (imp-1150) + tighter V2 OLS interval that strictly excludes
 *       upper-region of the asymptotic deviation, OR (b) rigorous
 *       ESY linear-statistics bound for the imp-1149 conjecture.
 *
 *   Entry 4 (RESEARCH-GRADE OPEN): Lambda = 0 unconditional (RH-equivalent
 *       via Polymath15 bridge step 4 G6a_shock_lipschitz closure).
 */

// IMPORTANT: import ONLY the lightweight metadata mirror, never the full
// PAPER_PUBLICATION from paper-publication-2026-05.js. That module pulls a
// heavy transitive chain (… → zeros-to-1e6.js, a 16.7 MB blob) which, when
// dragged into this manifest, gets bundled into the lazy PapersDownloadPage
// chunk. The browser then spends so long parsing/executing the 16.7 MB chunk
// that React never mounts before the page-health checker samples it, so the
// page reads as "0 chars" with no error (same failure mode fixed for
// LambdaBoundsPage in 49f8d10f). The meta mirror carries every field this
// page actually renders.
import { PAPER_PUBLICATION_META } from './paper-publication-meta.js';

// sectionsIncluded is NOT mirrored in the meta module; keep it here as a
// static literal (kept in sync with SECTIONS_INCLUDED in
// paper-publication-2026-05.js). This is display-only and load-bearing for
// nothing beyond the collapsible "Sections" list on the page.
const V1_SECTIONS_INCLUDED = Object.freeze([
  'Abstract',
  'Section 1. Introduction',
  'Section 2. Background',
  'Section 3. Main result (Theorem 1 + Corollary 1 + 6-link proof sketch)',
  'Section 4. Conclusion and open problems',
  'Appendix C. Six-link rigor chain',
  'Appendix C-prime. Hybrid factor table (2026-05-19 refresh, imp-1127)',
  'Section 4. Asymptotic bound via Barnes-Hut multipole sweep (imp-1147, NEW 2026-05-20)',
  'Appendix D. Refresh log 2026-05-19 (imp-1123 + imp-1125 + imp-1127 + imp-1128)',
  'Bibliography (8 entries: de Bruijn 1950, Newman 1976, Ingham 1940, ' +
    'Iwaniec-Kowalski 2004, ESY 2011, Polymath15 2018, Rodgers-Tao 2020, ' +
    'Platt-Trudgian 2021)',
]);

// Verification record, version 2 of the papers release (1 December 2026). The same paragraph
// stands in every document of the release, in the READMEs under papers/, in
// papers/geometric-v2/lean/CHECKERS.md and in the papers section of the top-level README.
export const PAPERS_VERIFICATION_RECORD =
  'Verification record (version 2, 1 December 2026). Two Lean artefacts are to be kept apart. ' +
  '(i) Alpöge\'s release (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint ' +
  'statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this ' +
  'release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis ' +
  'are correct"; the statement meant is Mathlib\'s RiemannHypothesis, and the criteria named are ' +
  'reproduced compilation, comparison of the statement by Comparator and by con-leche ' +
  '--compare, and acceptance of the exported proof by Lean\'s kernel, con-leche, con-ron and ' +
  'third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued ' +
  'before grh-lean existed and says nothing about it. The checks of all five final theorems of ' +
  'that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland ' +
  '(MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and ' +
  'nanoda, by M. O. Rubinstein (Waterloo; 21 November 2026). (ii) grh-lean (L. Sernau and ' +
  'colleagues at Anthropic, with Claude; after Alpöge; one commit, 72fead10, 25 November 2026; ' +
  'a readable and a compact edition), the development that the present documents follow in its ' +
  'readable edition. Its README says: "The proof has passed machine checks only ... No ' +
  'mathematician has read it through, and no paper comes with it"; no maintainer has replied to ' +
  'any of the eight issues opened on the repository up to 30 November 2026. Independent checks ' +
  'of grh-lean: Sutherland\'s second page reports, for both editions and the same five theorems, ' +
  'compilation, the axioms propext, Classical.choice, Quot.sound only, kernel replay of every ' +
  'module, and lake comparator --paranoid (Lean v4.35.0) ending with "Your solution is okay!"; ' +
  'for the readable edition that run finished on 26 November 2026 on one machine and includes ' +
  'lean4lean, which accepted the readable export on the same day with 332 GB of memory (on a ' +
  'second machine with 128 GB it was stopped without a verdict). Rubinstein\'s second page (26 ' +
  'November 2026) reports lake comparator --paranoid on the compact edition, run without the ' +
  'sandbox. Our own runs, beside these: an offline build of commit 72fead10 (readable edition) ' +
  'on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official ' +
  'replay tool leanchecker (also in its paranoid, fresh and from-export modes), nanoda, ' +
  'con-leche and con-ron accepted both grh-lean (readable edition) and the package TwinLadder; ' +
  'our lean4lean run gave no verdict (stopped at 60 GiB of memory), and we did not run ' +
  'Comparator, so for TwinLadder neither of these two checks has been done. No human referee ' +
  'report on the mathematics has been published, for either artefact. Each sentence above ' +
  'reports what named programs accepted or what named persons state; the present document does ' +
  'not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 ' +
  'November 2026): https://leanprover-community.github.io/blog/posts/riemann-hypothesis/; ' +
  'https://math.mit.edu/~drew/grh/ and https://math.mit.edu/~drew/shortgrh/; ' +
  'https://mrubinst.github.io/grh-lean-verification/ and ' +
  'https://mrubinst.github.io/grh-lean-compact-check/; https://github.com/lsernau/grh-lean ' +
  '(README and issues); our record: papers/geometric-v2/lean/CHECKERS.md.';

const SEE_VERIFICATION_RECORD =
  ' Verification record (what was certified, for which artefact, by whom and when): see the ' +
  'entry of the twin-ladder reduction on this page and the README of the document.';

export const PAPERS_RELEASE_MANIFEST = Object.freeze([
  Object.freeze({
    id: 'gomila-finite-height-beat-2026-05',
    releaseOrder: 1,
    status: 'withdrawn',
    title: '[SUPERSEDED — never published] May 2026 internal finite-height draft',
    authors: ['Jude Gomila'],
    abstractSummary:
      'An internal draft, never published: the claimed Λ(10⁴) ≤ 0.018 ' +
      'unconditional beat depends on the undischarged many-body constant C_H. It is a ' +
      'model estimate, not a theorem or a state-of-the-art improvement. The binary remains ' +
      'in repository history for provenance only; it was never released or published.',
    pdfPath: null,
    fileSizeBytes: PAPER_PUBLICATION_META.fileSizeBytes,
    pageCount: PAPER_PUBLICATION_META.pageCount,
    builtAt: PAPER_PUBLICATION_META.builtAt,
    latexCompilerUsed: PAPER_PUBLICATION_META.latexCompilerUsed,
    sectionsIncluded: V1_SECTIONS_INCLUDED,
    citationKey: 'gomila2026',
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Discharge C_H with a rigorous N-uniform theorem',
      'Rewrite and independently review every headline claim before any first publication',
    ]),
    releaseChecklist: Object.freeze([
      Object.freeze({ item: 'Build passes', done: true }),
      Object.freeze({ item: '8+ build-time tripwires', done: true }),
      Object.freeze({ item: 'Cross-verified independent integrator', done: true,
        notes: 'imp-1086 DP45 + imp-1140 Verner 8(7); both within tolerance.' }),
      Object.freeze({ item: 'Honest scope flags on conditional results', done: true,
        notes: 'Theorem 2 explicitly flagged conditional on linear 1/N.' }),
      Object.freeze({ item: 'Named open sub-gaps for residual obstructions', done: true,
        notes: '3 obstructions in §4.5; 2 ruled out, 1 (ESY) candidate-live.' }),
      Object.freeze({ item: 'arXiv submission', done: false,
        notes: 'Ready to submit; waiting on user action.' }),
    ]),
    relatedTickets: Object.freeze([
      'imp-440',  'imp-963',  'imp-1082', 'imp-1087', 'imp-1088',
      'imp-1132', 'imp-1136', 'imp-1137', 'imp-1139', 'imp-1145',
      'imp-1147', 'imp-1148', 'imp-1149',
    ]),
  }),

  Object.freeze({
    id: 'dbn-lambda-01787854-candidate-audit-v3',
    releaseOrder: 2,
    status: 'draft',
    title:
      'A Candidate for an Unconditional Computer-Assisted Proof of Lambda <= 0.1787854',
    authors: ['Jude Gomila'],
    abstractSummary:
      'PRIVATE REFEREE DRAFT. The immutable review-01787854-v3 package proposes ' +
      'an unconditional computer-assisted proof of Lambda <= 0.1787854. Both exact-commit ' +
      'replay lanes pass, but the cited-theorem applications, handwritten reductions, ' +
      'proof-to-code maps, and interval computations still require independent validation. ' +
      'The proposed bound is not an established theorem and does not prove RH.',
    pdfPath: '/papers/dbn-lambda-01787854-candidate-audit-v3.pdf',
    provenancePath:
      '/papers/dbn-lambda-01787854-candidate-audit-v3.provenance.txt',
    fileSizeBytes: 73703,
    pageCount: 21,
    builtAt: '2026-07-27',
    pdfSha256: 'b1151d56bc2917d98e3ff4047c0426f44ee88e6cf7edd1a6ca3c47ef324b1172',
    releaseTag: 'review-01787854-v3',
    releaseCommit: '2e9976c4becbf97e31c56fe75fce07cdff5dd4ea',
    releaseUrl:
      'https://github.com/judegomila/dbn-lambda-01787854-candidate-audit/releases/tag/review-01787854-v3',
    sectionsIncluded: Object.freeze([
      'Abstract and review status',
      'Criterion and exact candidate row',
      'Proof architecture and dependency discipline',
      'Verified-height hypothesis',
      'Finite final-time corpus',
      'Native binding, height transfer, and window freeze',
      'Infinite all-N tail theorem',
      'Closed barrier, derivative bounds, prisms, and winding',
      'Final theorem weld',
      'Evidence hierarchy, reproduction protocol, and referee protocol',
      'Risk register, conclusion, references, and exact numerical ledger',
    ]),
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Independent line-by-line review of the published-theorem applications and all new analytic reductions',
      'Independent proof-to-code audit and genuinely separate recomputation',
      'Referee sign-off before any theorem, publication, or public-priority claim',
    ]),
    releaseChecklist: Object.freeze([
      Object.freeze({ item: 'Immutable v3 release and 362-entry seal', done: true }),
      Object.freeze({ item: 'Exact-commit full-review workflow', done: true }),
      Object.freeze({ item: 'Complete 3,149,013-row replay', done: true }),
      Object.freeze({ item: 'Exact-image and offline cold replay', done: true }),
      Object.freeze({ item: 'Independent mathematical referee report', done: false }),
      Object.freeze({ item: 'Independent computational referee report', done: false }),
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'gomila-asymptotic-unconditional-2026-companion',
    releaseOrder: 3,
    status: 'planned',
    title:
      'Unconditional asymptotic improvement of the de Bruijn-Newman ' +
      'bound via [TBD: ESY linear-statistics OR cloud-sweep tightening]',
    authors: ['Jude Gomila'],
    abstractSummary:
      'PLANNED companion paper. Lifts the conditional asymptotic ' +
      'Λ ≤ 8×10⁻⁴ from Theorem 2 of the primary paper to UNCONDITIONAL ' +
      'via one of two routes: (a) cloud-extended N=10⁷ sweep (imp-1150) ' +
      'driving V2 OLS interval bracket below the residual conditional ' +
      'tolerance, OR (b) rigorous bound on the candidate ESY ' +
      'linear-statistics observable identified in §4.5 of the primary paper.',
    pdfPath: null,
    fileSizeBytes: 0,
    pageCount: 0,
    builtAt: null,
    citationKey: 'gomila2026-companion',
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Either imp-1150 cloud sweep at N=10⁷ landing measured rows',
      'OR imp-1149-sub-erdos-schlein-yau-port-residual elevation from ' +
        'empirical positive (conjecture only) to rigorous theorem',
    ]),
    estimatedTime: '2-4 months active research',
    relatedTickets: ['imp-1150', 'imp-1149-sub-erdos-schlein-yau-port-residual'],
  }),

  Object.freeze({
    id: 'gomila-lambda-equals-zero-research-grade-open',
    releaseOrder: 4,
    status: 'research-grade-open',
    title:
      'A rigorous unconditional proof of Λ = 0 (RH-equivalent)',
    authors: ['Jude Gomila'],
    abstractSummary:
      'RESEARCH-GRADE OPEN. Would close the Riemann Hypothesis via ' +
      'the Polymath15 bridge: rigorously close G6a_shock_lipschitz ' +
      '(longstanding open) + an unconditional asymptotic Λ ≤ 0 from ' +
      'the bridge chain. Decades of community work likely required.',
    pdfPath: null,
    fileSizeBytes: 0,
    pageCount: 0,
    builtAt: null,
    citationKey: 'gomila-rh-future',
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'G6a_shock_lipschitz closure — longstanding open Polymath15 sub-gap',
      'Full asymptotic Lambda = 0 unconditional via bridge chain',
    ]),
    estimatedTime: 'Decades of community research',
    relatedTickets: ['imp-345', 'imp-366', 'imp-454', 'imp-470'],
  }),

  // Release of 2026-11-30 (papers/RELEASE_NOTES.md), version 2 of 2026-12-01
  // (papers/RELEASE_NOTES_V2.md; version 1 remains at the tag papers-2026-11-30). The PDFs are
  // in the repository under papers/, not under public/; pdfPath is a raw GitHub URL.
  // Nucleus paper: version 5 of 2026-12-11, which corrects version 4 in three places
  // (papers/RELEASE_NOTES_V5.md). Version 4 of 2026-12-07 corrected version 3 in two places
  // (papers/RELEASE_NOTES_V4.md).
  Object.freeze({
    id: 'nucleus-horizon-twin-ladder-2026-11',
    releaseOrder: 5,
    status: 'draft',
    title: 'A heavy nucleus, a horizon, and the twin ladder',
    authors: ['Jude Gomila'],
    abstractSummary:
      'DRAFT. A physical analogy model with exact dictionaries and numerical comparisons ' +
      '(U-238 resonances, horizons, dense matter). It is not a proof of the Riemann Hypothesis, ' +
      'not evidence for it and not a physical derivation of it. Prepared by an AI system under ' +
      'the author\'s direction; no person has checked it. Version 5, 11 December 2026 (186 pages), ' +
      'corrects version 4 in three places: (1) the verdict that the model is lossless where a ' +
      'horizon absorbs is replaced: |S_a| = 1 on the real axis is the unitarity of a ' +
      'determinant, and every one-channel reading with coupling b and absorption c absorbs, ' +
      'A = 1 − |ξ(1/2+c−b+it)|²/|ξ(1/2+c+b+it)|², an identity; the differences from a horizon ' +
      'are the law of the mean, the lines at the zeros, the fate of the absorbed flux and a ' +
      'non-zero absorption at zero frequency; (2) statements that read the bridge thickness as ' +
      'a distance to a horizon now carry a consistency test that fails (three quantities demand ' +
      'three different distances); (3) the heat-flow collision time of the zeros 9 and 10 is ' +
      '−1.877909073 (the site recorded −1.8837; the paper had not quoted it). Added: a section ' +
      'on the horizon as an absorber (Kirchhoff\'s law, greybody factors, echoes at the delays ' +
      'log n within the model; as a statement about gravitational waves this is speculation) ' +
      'and a section on motion (the heat flow of the zeros; the thickness as a heat time ' +
      't = 2a², with an exact integral formula; no counterpart of free fall, rotation or ' +
      'superradiance). Version 4 (7 December 2026, 164 pages) corrected version 3 in two ' +
      'places (the finite-height variance formula of the time delay; the maxima constant √5/π ' +
      'is a corollary of published results) and added a section on predictions testable in ' +
      'experimental data (null). Version 3 (3 December 2026, 145 pages) added sections on forces ' +
      'and strings, surface tension, Hawking radiation and black-hole statistics, and an ' +
      'open-channel SYK study. No theorem, identity or equivalence was changed. Sections 15 to ' +
      '17 were refereed by a second AI pass, not by a person. Sources, scripts and result ' +
      'files: papers/nucleus-horizon/ in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf',
    fileSizeBytes: 3730383,
    pageCount: 186,
    builtAt: '2026-12-11',
    pdfSha256: 'ea84e58b07bce8187aa87e06f56a1ff9dd3a2bec729bf8ac71c7be829baaba49',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'No person has read the paper or run its scripts',
      'Not refereed',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'twin-ladder-geometric-reduction-v2-2026-11',
    releaseOrder: 6,
    status: 'draft',
    title:
      'The twin ladder: a geometric reduction of the Riemann Hypothesis for Dirichlet ' +
      'L-functions to stated theorems of grh-lean (after Alpöge)',
    authors: ['Jude Gomila'],
    abstractSummary:
      'DRAFT. A reduction: it imports eight named, Lean-checked statements of the Lean 4 ' +
      'development grh-lean and proves the passage from them to the conclusion; that passage ' +
      'is formalised in Lean 4 (package TwinLadder) and compiled against grh-lean. It is not a ' +
      'proof independent of grh-lean and does not state in its own voice that the Riemann ' +
      'Hypothesis is proved. Release version 2, 1 December 2026: Appendix C (verification ' +
      'record, edition note, related expositions) added; M. O. Rubinstein\'s outline proves the ' +
      'same deduction by hand in standard notation, and this paper differs in being compiled ' +
      'against grh-lean. Sources, Lean package and checker logs: papers/geometric-v2/ in the ' +
      'repository. ' + PAPERS_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf',
    fileSizeBytes: 926517,
    pageCount: 43,
    builtAt: '2026-12-02',
    pdfSha256: 'ff0858aea5aef65809e21536d3dc78a9f42de1fb4bf71e4abf11d916305bb364',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'The eight imported statements are theorems of grh-lean; their proofs were compiled, not read',
      'No human referee has read grh-lean, the Lean package or the manuscript',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'grh-lean-readers-edition-short-2026-11',
    releaseOrder: 7,
    status: 'draft',
    // Renamed on 2026-12-03 (papers/RELEASE_NOTES_V3.md). The PDF of version 2 still carries the
    // earlier wording on its title page; the id is kept so that links do not change.
    title: 'Reader\'s edition of grh-lean: the argument',
    authors: ['Jude Gomila'],
    abstractSummary:
      'EXPOSITION, version 2 (1 December 2026). A reader\'s edition prepared by the author, by ' +
      'machine reading with Claude, from the Lean development grh-lean (L. Sernau and ' +
      'colleagues, Anthropic, with Claude; after L. Alpöge). Formerly called the short edition; the PDF of version 2 still ' +
      'carries the earlier wording on its title page. Restates in prose the statements and the proof ' +
      'structure of the folder src/New of the readable edition of grh-lean (commit 72fead10). It adds no verification beyond the comparison of ' +
      'its statements with the Lean text and does not state in its own voice that the Riemann ' +
      'Hypothesis is proved. A derived work of grh-lean (Apache License 2.0, Copyright 2026 ' +
      'Anthropic, PBC); not prepared or reviewed by its authors. Sources and notes: ' +
      'papers/short-proof/ in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/short-proof/Short_Proof_Readers_Edition.pdf',
    fileSizeBytes: 2956407,
    pageCount: 386,
    builtAt: '2026-12-02',
    pdfSha256: 'eda0501042275d0c5eeb05ddfc3d289fdb320ac4da8f86863eb0d2d8c68063d5',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Nothing of the Lean development was compiled or run for this document',
      'Not refereed; the limits are listed in papers/short-proof/README.md',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'grh-lean-readers-edition-long-2026-11',
    releaseOrder: 8,
    status: 'draft',
    // Renamed on 2026-12-03 (papers/RELEASE_NOTES_V3.md); id kept.
    title:
      'Reader\'s edition of grh-lean: declaration by declaration (sample-checked; ' +
      'quotations program-checked): volume 0, front matter',
    authors: ['Jude Gomila'],
    abstractSummary:
      'SAMPLE-CHECKED; QUOTATIONS PROGRAM-CHECKED. Version 2 (1 December 2026). Formerly called ' +
      'the long edition; the PDFs of version 2 still carry the earlier wording. A reader\'s ' +
      'edition prepared by the author, by machine reading with Claude, from the Lean ' +
      'development grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after ' +
      'L. Alpöge). Twelve volumes, 7,593 pages: each of the 23,841 declarations of ' +
      'grh-lean (commit 72fead10) with its Lean statement, a statement in prose and a proof ' +
      'sketch, produced by machine reading. Independent checkers compared 3,911 of the 23,841 ' +
      'statements with the Lean text (3,866 faithful, 38 imprecise, 0 false, 7 uncertain); the ' +
      'rest were not individually checked. A program compared the quoted Lean statement and the ' +
      'reference of all 23,841 entries with the source (23,124 exact, 553 exact after ' +
      'normalisation, 164 truncated with a mark, 0 otherwise, after 37 corrections); this ' +
      'checks quotations, not prose. A derived work of grh-lean (Apache License 2.0, ' +
      'Copyright 2026 Anthropic, PBC); not prepared or reviewed by its authors. This link is ' +
      'volume 0; the other volumes and the unit files of version 2 are assets of the GitHub ' +
      'release papers-2026-12-01-v2 of judegomila/zeta-explorer (version 1 remains available at ' +
      'the tag papers-2026-11-30); inventory, method and quotation check: papers/long-edition/ ' +
      'in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/long-edition/Long_Edition_Vol00_Front.pdf',
    fileSizeBytes: 422056,
    pageCount: 61,
    builtAt: '2026-12-02',
    pdfSha256: '0a7862fa0d3f5ed82d02bbf4b3dfc278922dc2223e00a3510b05c652e85e75f4',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      '19,930 of the 23,841 statements were compared with the Lean text only by their reader',
      'The program check covers quotations and references, not the prose',
      'Not refereed; the limits are listed in papers/long-edition/README.md',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'deduction-from-abc-standard-notation-2026-12',
    releaseOrder: 9,
    status: 'draft',
    title:
      'The deduction of the zero-free half-plane from Theorems A, B, C of grh-lean, in ' +
      'standard notation',
    authors: ['Jude Gomila'],
    abstractSummary:
      'DRAFT. Companion note to the twin-ladder reduction, 1 December 2026: the same deduction ' +
      'in the notation of analytic number theory, without the twin-ladder vocabulary. The ' +
      'three theorems and five further statements of grh-lean (readable edition, commit ' +
      '72fead10) are quoted with their Lean names and not proved; the main inequality, the ' +
      'remainder identity, the one-sided bound, a criterion of Landau\'s type and the passage ' +
      'to zeros are proved. Each of the 14 numbered statements with a proof names its ' +
      'declaration in the Lean package TwinLadder: 12 are machine-checked as printed, 2 in a ' +
      'narrower form stated in the note. It contains no mathematics beyond that of the paper ' +
      'and does not state in its own voice that the Riemann Hypothesis is proved. Prepared by ' +
      'an AI system under the author\'s direction; no person has checked it. Source: ' +
      'papers/geometric-v2/deduction/ in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/geometric-v2/Deduction_From_ABC_Standard_Notation.pdf',
    fileSizeBytes: 606367,
    pageCount: 11,
    builtAt: '2026-12-02',
    pdfSha256: 'd5c9a10d5c234c87ce47cebeeecd2ebed6edb5ef9d20effc4e14beddaa7f72c4',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'The imported statements are theorems of grh-lean; their proofs were compiled, not read',
      'No human referee has read grh-lean, the Lean package or the note',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  // Added 2026-12-02 (papers/RELEASE_NOTES.md, section "Corrections"): a table of
  // correspondences, not a paper of results. The five PDFs above were rebuilt on the same day
  // for the corrected entry of B. Liu in their lists of related expositions.
  Object.freeze({
    id: 'concordance-liu-grh-lean-readers-edition-2026-12',
    releaseOrder: 10,
    status: 'draft',
    title:
      'A concordance between B. Liu\'s "On a complete written proof of the Riemann ' +
      'Hypothesis", the Lean development grh-lean, and the reader\'s edition of grh-lean: ' +
      'the argument',
    authors: ['Jude Gomila'],
    abstractSummary:
      'READING AID, 2 December 2026. A table of 66 correspondences between three texts: ' +
      'B. Liu\'s unrefereed preprint arXiv:2611.38136v1 (27 November 2026, 603 pages), the ' +
      'readable edition of grh-lean (commit 72fead10) and the reader\'s edition of grh-lean: ' +
      'the argument (called the short reader\'s edition in the PDF). Each ' +
      'row gives the statement number and page in the paper, the Lean declaration with file ' +
      'and line, the statement number in the reader\'s edition, and the comparison of the ' +
      'statements (20 agree, 21 agree with a stated difference, 16 agree in content only, ' +
      '7 differ, 2 not compared). It is not a review and certifies nothing about any of the ' +
      'three texts; no proof was verified; none of the three texts is refereed. 190 of the ' +
      '603 pages of the paper were read in full, and 52 of its 77 numbered statements occur ' +
      'in the table. Produced by machine comparison and checked row by row by an AI system ' +
      'under the author\'s direction; no person has checked it. It does not state that the ' +
      'Riemann Hypothesis is proved. Table as TSV and sources: papers/concordance-liu/ in the ' +
      'repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/concordance-liu/Concordance_Liu_Lean_Readers_Edition.pdf',
    fileSizeBytes: 360854,
    pageCount: 9,
    builtAt: '2026-12-02',
    pdfSha256: 'ae26e980bed4dbb86deca2ca73fab6edad91aa9da3e165a5aecd3abba013c176',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Statements were compared, not proofs; 413 of the 603 pages of the paper were not read in full',
      'No person has checked the table; none of the three texts is refereed',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  // Added 2026-12-03 (papers/RELEASE_NOTES_V3.md): two further papers of the author.
  Object.freeze({
    id: 'twin-ladder-intertwiner-form-2026-12',
    releaseOrder: 11,
    status: 'draft',
    title:
      'The twin ladder as a spinor pair with intertwiner: a geometric form of the last step ' +
      'of the proof of the Riemann Hypothesis for Dirichlet L-functions (after Alpöge and ' +
      'grh-lean)',
    authors: ['Jude Gomila'],
    abstractSummary:
      'DRAFT, 3 December 2026. A second description, in the language of induced ' +
      'representations and intertwining operators, of the last step of the twin-ladder ' +
      'reduction, with a proved obstruction: the function Q is not a product of intertwiner ' +
      'coefficients (the relative coefficient is its coboundary), and no spherical coefficient ' +
      'of GL(4), the group of projective twistor space, reaches a bridge thickness strictly ' +
      'between 0 and 1/2. The title names the proof formalised in grh-lean (L. Sernau and ' +
      'colleagues, Anthropic, with Claude; after L. Alpöge); the paper does not state in its ' +
      'own voice that the Riemann Hypothesis is proved. Text and numerical checks only: not ' +
      'formalised, no Lean code added, reach into grh-lean 0 lines. Ten statements are cited ' +
      'from an unpublished working note of the author. Prepared by an AI system under the ' +
      'author\'s direction and read by a second AI run, not by a person. Sources and checks: ' +
      'papers/intertwiner-form/ in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/intertwiner-form/Twin_Ladder_Intertwiner_Form.pdf',
    fileSizeBytes: 847411,
    pageCount: 27,
    builtAt: '2026-12-02',
    pdfSha256: 'd5b063bc4d9ff2ee16c823576d591c2dc6fab1bd3b21a2d0b1676ab9d308255b',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'Statements cited from an unpublished working note cannot be checked by a reader',
      'No person has read the paper; not refereed; not formalised',
    ]),
    relatedTickets: Object.freeze([]),
  }),

  Object.freeze({
    id: 'geometric-form-of-the-argument-2026-12',
    releaseOrder: 12,
    status: 'draft',
    title:
      'A geometric form of the argument of grh-lean: degrees, frames and the theta chain ' +
      '(after Alpöge)',
    authors: ['Jude Gomila'],
    abstractSummary:
      'WORKING MANUSCRIPT, 3 December 2026. A geometric restatement of the argument of ' +
      'grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge): ' +
      'Theorems A, B, C and the inequality that combines them in the language of hermitian ' +
      'lattices and their degrees, with hand proofs of the restated steps from named lower ' +
      'declarations. It shortens no proof. Measured reach on the Lean text: 0.98 percent of ' +
      'the lines proved by hand, 1.24 percent with restatements, 0.41 percent inside the three ' +
      'blocks that prove the theorems. The combination is not an instance of Bost\'s slope ' +
      'inequality; the descent hypothesis it uses for Arakelov degrees is open. It does not ' +
      'state that the Riemann Hypothesis is proved. Refereed by a second AI pass, not by a ' +
      'person; the referee report and the four working notes, with dated corrections, are ' +
      'released with it: papers/geometric-form/ in the repository.' + SEE_VERIFICATION_RECORD,
    pdfPath: 'https://raw.githubusercontent.com/judegomila/zeta-explorer/main/papers/geometric-form/Geometric_Form_Of_The_Argument.pdf',
    fileSizeBytes: 645085,
    pageCount: 31,
    builtAt: '2026-12-02',
    pdfSha256: 'f8bc15a5a49de1a9a72f6a0b69390584d4a7f617deb5c14f280e7758a4a31a0c',
    citationKey: null,
    bibtexSuggestion: null,
    blockers: Object.freeze([
      'The proofs of the imported statements (94.2 percent of the lines) were not read',
      'No person has read the manuscript; the referee report is an AI pass',
    ]),
    relatedTickets: Object.freeze([]),
  }),
]);

export const PAPERS_RELEASE_MANIFEST_ASSERTIONS = [
  {
    id: 'papers-manifest-has-no-promoted-withdrawn-paper',
    holds: () => PAPERS_RELEASE_MANIFEST.every(
      (p) => p.id !== 'gomila-finite-height-beat-2026-05' || p.status === 'withdrawn',
    ),
    why:
      'The May 2026 internal draft must remain unpublished/superseded (status "withdrawn") — it was never released — until its undischarged C_H dependency is replaced by a theorem.',
  },
  {
    id: 'papers-manifest-v3-candidate-paper-is-pinned-and-not-promoted',
    holds: () => {
      const paper = PAPERS_RELEASE_MANIFEST.find(
        (p) => p.id === 'dbn-lambda-01787854-candidate-audit-v3',
      );
      return (
        paper?.status === 'draft' &&
        paper?.pdfPath === '/papers/dbn-lambda-01787854-candidate-audit-v3.pdf' &&
        paper?.provenancePath ===
          '/papers/dbn-lambda-01787854-candidate-audit-v3.provenance.txt' &&
        paper?.pageCount === 21 &&
        paper?.fileSizeBytes === 73703 &&
        paper?.pdfSha256 ===
          'b1151d56bc2917d98e3ff4047c0426f44ee88e6cf7edd1a6ca3c47ef324b1172' &&
        paper?.releaseTag === 'review-01787854-v3' &&
        paper?.releaseCommit === '2e9976c4becbf97e31c56fe75fce07cdff5dd4ea' &&
        paper?.releaseChecklist?.some(
          (item) => item.item === 'Independent mathematical referee report' && item.done === false,
        )
      );
    },
    why:
      'The referee manuscript must remain downloadable as a pinned private-review draft without being promoted to an established or publication-ready theorem.',
  },
  {
    id: 'papers-manifest-release-order-strictly-increasing',
    holds: () => {
      for (let i = 1; i < PAPERS_RELEASE_MANIFEST.length; i++) {
        if (
          PAPERS_RELEASE_MANIFEST[i].releaseOrder <=
          PAPERS_RELEASE_MANIFEST[i - 1].releaseOrder
        )
          return false;
      }
      return true;
    },
    why:
      'releaseOrder must be strictly increasing so the UI shows papers ' +
      'in the intended release sequence.',
  },
  {
    id: 'papers-manifest-ready-papers-have-pdf-path',
    holds: () =>
      PAPERS_RELEASE_MANIFEST.filter((p) => p.status === 'ready').every(
        (p) => p.pdfPath && p.pdfPath.startsWith('/papers/') && p.pageCount > 0,
      ),
    why:
      'Any paper marked ready must point at an actual served PDF (pdfPath ' +
      'starting /papers/) with a non-zero page count.',
  },
  {
    id: 'papers-manifest-authors-contains-gomila',
    holds: () =>
      PAPERS_RELEASE_MANIFEST.every(
        (p) => Array.isArray(p.authors) && p.authors.some((a) => a.includes('Gomila')),
      ),
    why:
      'Every paper in this manifest credits Jude Gomila as an author. ' +
      'Catches accidental author removal in a future edit.',
  },
  {
    id: 'papers-manifest-statuses-pinned',
    holds: () =>
      PAPERS_RELEASE_MANIFEST.every((p) =>
        ['ready', 'draft', 'withdrawn', 'planned', 'research-grade-open'].includes(p.status),
      ),
    why:
      'Status field must be one of the pinned values so the UI can ' +
      'render the correct badge color.',
  },
];
