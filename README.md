# zetaexplorer — exploring the map of the Riemann zeta function

*This project began as an open research program to reach the Riemann Hypothesis. A Lean 4 proof of the Riemann Hypothesis (L. Alpöge, with Claude) was certified as a formal statement and proof by the Lean FRO and the Mathlib Initiative on 21 November 2026; no human referee report on the mathematics has been published. The project now works on what comes after: other routes to the same theorem, shorter and more readable forms of the proof, the structure of the zeta function itself, and its applications.*

*Status note (22 December 2026): a second claimed route, separate from the proof named above.* The preprint ["The extended Riemann hypothesis for Dedekind zeta functions"](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) (OpenAI; edition of 11 December 2026; 145 pages; public repository openai/math) claims that for every number field every zero of the Dedekind zeta function in the strip 0 < Re s < 1 has real part 1/2; the case of the rational numbers is the Riemann Hypothesis. Status: claimed in a model-produced preprint (OpenAI, December 2026); Lean Comparator statements exist ([lean/docs/384.md](https://github.com/openai/math/blob/main/lean/docs/384.md); statement files read; the Lean proofs were not built by us); unrefereed; not checked by us. The same repository added, on the same date, preprints claiming that π, ζ(3), ζ(5), ... are algebraically independent over the algebraic numbers and that π and the logarithms of all primes are algebraically independent ([lean/docs/382.md](https://github.com/openai/math/blob/main/lean/docs/382.md)), with the same status. These entries record claims; the site's open-problem tables keep their rows, with a dated note beside each (record: [`src/data/openai-math-integration-2026-10-08.js`](src/data/openai-math-integration-2026-10-08.js), field `december2026`).

[![status](https://img.shields.io/badge/status-active-brightgreen)]() [![commits](https://img.shields.io/badge/commits-10%2C700%2B-blue)]() [![routes](https://img.shields.io/badge/app-570%20routes-blue)]() [![tickets](https://img.shields.io/badge/queue-5%2C737%20tickets-blue)]() [![lean](https://img.shields.io/badge/Lean%204-20%20kernel--verified%20projects-6d55b8)]() [![License](https://img.shields.io/badge/license-MIT-green)]()

**Site:** [exploreriemann.com](https://exploreriemann.com) · **Observatory:** [exploreriemann.com/observatory](https://exploreriemann.com/observatory/) · **Papers:** [`papers/`](papers/)

## What the project does now

- **Alternative routes.** The program mapped 190+ routes toward RH before the formal proof, each with the exact point where it stops and why. With the theorem formally certified, those routes become questions of their own: which of them can now be completed, which obstructions were real, and whether a route through the de Bruijn–Newman constant, Weil positivity or the twin-ladder model gives an independent proof. The [obstruction map](research-checkpoints/rh-push-2026-11-16/fleet-lanes/OBSTRUCTION_MAP.md) and the route pages on the site are the starting record.
- **Compressed routes.** Shorter and more readable forms of the existing proof. Under [`papers/`](papers/): two reader's editions of `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge), one of the argument (386 pages) and one declaration by declaration (twelve volumes, sample-checked), a geometric reduction in the twin-ladder language whose own steps are formalised in Lean 4 and accepted by the kernel and three independent checkers, and a geometric form of the argument itself. Measured result: the twin-ladder geometry carries the final step of the argument (about 0.4 percent of it by lines); with the geometric form of Theorems B and C and of their combination, 0.98 percent of the lines are proved by hand (1.24 percent with restatements); the rest is imported, and nothing is shortened.
- **Understanding the zeta function.** The [Observatory](https://exploreriemann.com/observatory/) draws ζ on the plane, sphere, torus and Klein surface, with twistor, spinor and dual views, the twin-ladder workbench (finite ladders, rails and bridge, limiting temperature, vacuum energy), and a ground-up guide to RH.
- **Applying it.** Physical models built on the same functions: a heavy nucleus (uranium-238 and heavier nuclides) as a resonance system, the path in mass from one nucleus to a horizon, a prime gas with its limiting temperature, and a black-hole horizon workbench. Each states what is theorem, identity, numerical observation or analogy, and where an analogy breaks. Paper: [`papers/nucleus-horizon/`](papers/nucleus-horizon/README.md).
- **Interesting results.** Results obtained along the way that stand independently of RH: no-go theorems, exact identities, Lean-verified lemmas, certified computations. The ranked list is at [exploreriemann.com/#/key-results](https://exploreriemann.com/#/key-results).

## Before the formal proof: the Λ program

Until 20 November 2026 the goal was RH itself, and the sharpest measurable axis was the de Bruijn–Newman constant Λ (RH ⇔ Λ ≤ 0; with Rodgers–Tao Λ ≥ 0, RH ⇔ Λ = 0). The Λ upper bound was the program's main quantitative frontier, alongside 44 mapped routes across six areas, a two-tier no-go landscape, a Lean formalization pipeline, and the web explorer documenting every calculation. Λ = 0 follows from the formal proof; the values below are bounds obtained without assuming RH and are kept as the record of that program.

> **Record as of 2026-11-20, before the formal proof was announced.** This project did not prove RH, and none of its bounds is refereed. Each line names the file that supports it.
> - `Λ ≤ 0.116091488672439`: conditional. It holds if three inputs that are not established hold: the zero-free half-plane `Re s > 7/8` (openai/math family 003; Lean proof rebuilt locally, standard axioms only; unrefereed), D. J. Raymond's decreasing-barrier chain (Zenodo 10.5281/zenodo.22867547; unrefereed), and this project's own floor and kernel tables, which are internal and partly uncertified. It also uses the Platt–Trudgian verified height. With the two external results and Platt–Trudgian only, the value is `0.118505710922701`. Draft of 9 October 2026; not submitted. Not an established bound. [`papers/lambda-qrh-0.116091/`](papers/lambda-qrh-0.116091/README.md)
> - `Λ ≤ 0.1758354`: computer-assisted candidate for an unconditional bound (revised mollifier + extended finite lane; four gates Arb-checked; the y-transfer reduction and Lemma B3 Lean-checked). **Unrefereed; not established.**
> - `Λ ≤ 0.1787854`: earlier computer-assisted candidate for an unconditional bound (compact slab + final-time half-strip + 3,149,013-row interval replay + exact Polymath weld), superseded as the smaller candidate by 0.1758354. Reviewed by Dan Romik; publicly posted (judegomila.com/posts/riemann-lambda-0.1787854); **unrefereed; not established.** Package: [`dbn-lambda-01787854-candidate-audit`](https://github.com/judegomila/dbn-lambda-01787854-candidate-audit), tag `review-01787854-v3`.
> - Route P value `0.144997328111268` (conditional on Raymond's chain and the internal ledger): **unconfirmed below 0.145**. An independent re-certification confirmed 0 of the 36 floors on incomplete covers; without them the value is `0.145135157752420`. [`OBSTRUCTION_MAP.md`](research-checkpoints/rh-push-2026-11-16/fleet-lanes/OBSTRUCTION_MAP.md)
> - `Λ ≤ 0.14` is a **conditional completion contract, not a bound** (one open family, `|C_E,17| < 0.2797` on `690988 ≤ N ≤ 54799999`); `0.17759432` is a package value with open obligations, not a bound.
> - Third-party claims: D. J. Raymond, `Λ ≤ 0.107964910079` (depends on the unrefereed `7/8` half-plane), replayed and partially refereed here, **not verified** ([report](research-checkpoints/rh-push-2026-11-16/fleet-lanes/verify-0107965/VERIFICATION_REPORT.md)); the `Λ ≤ 0.1875` certificate package (Mosaic Intelligence, Zenodo), unrefereed, locally repaired and reproducible.
> - Zero-free half-plane: `Re s > 7/8` is Lean-checked (openai/math release of 2026-10-06, rebuilt locally; not peer reviewed). Preprints claim abscissae down to `0.874886647`; these are not in Lean and not checked here.
> - Direct attempts at RH (fifteen on 2026-11-01, and 196 lanes on 2026-11-16/17) all failed under internal referees. The failures are collected in one [obstruction map](research-checkpoints/rh-push-2026-11-16/fleet-lanes/OBSTRUCTION_MAP.md) with seven control functions that any valid argument must fail on.
> - Lean files added in November 2026: the multivariate Lee–Yang circle theorem (2 theorems, 407 lines) and the stage theorem (6 theorems, 292 lines), in an eight-file batch of 44 theorems and 2576 lines whose other six files are on other topics, and the Pick/Schur equivalence for the PR-48 residual target (29 theorems). None bears on whether RH is true.
> - The accepted bounds are unchanged by this project: `0 ≤ Λ ≤ 0.2` (Rodgers–Tao; Platt–Trudgian).
>
> The site is [exploreriemann.com](https://exploreriemann.com): the Observatory at `/observatory/` and the research pages at `/#/…`; the current status page is `/#/state-of-program`. This repository was created on 2026-11-20 from an earlier private repository; see [`docs/old-repository-map/`](docs/old-repository-map/README.md).

## Papers · release of 3 December 2026

Six documents, a companion note and a concordance under [`papers/`](papers/), by Jude Gomila, each with a README that states what it is, how it was produced and checked, and its limits. None of them states in its own voice that the Riemann Hypothesis is proved; none is refereed. The two reader's editions were prepared by the author by machine reading, with Claude, from the Lean development `grh-lean`, which is the work of L. Sernau and colleagues at Anthropic, with Claude, after L. Alpöge. Version 1 (30 November 2026) remains available, unchanged, at the tag [`papers-2026-11-30`](https://github.com/judegomila/zeta-explorer/releases/tag/papers-2026-11-30); the changes of version 2 (1 December 2026) are listed in [`papers/RELEASE_NOTES_V2.md`](papers/RELEASE_NOTES_V2.md), those made for the first release in [`papers/RELEASE_NOTES.md`](papers/RELEASE_NOTES.md). Released on 3 December 2026 ([`papers/RELEASE_NOTES_V3.md`](papers/RELEASE_NOTES_V3.md)): version 3 of the nucleus paper, the intertwiner form and the geometric form of the argument; on the same day the two reader's editions received the names used below. They were called the short edition and the long edition; "the short Lean proof" is `grh-lean`, which is not the author's work, and the PDFs of version 2 still carry the earlier wording on their title pages.

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

- [A heavy nucleus, a horizon, and the twin ladder](papers/nucleus-horizon/README.md) ([PDF](papers/nucleus-horizon/nucleus-horizon-twin-ladder.pdf), 186 pages, version 5 of 11 December 2026, which **corrects version 4** in three places: the verdict that the model is lossless where a horizon absorbs (every one-channel reading of the model absorbs, by a law that differs from a horizon's); statements that read the bridge thickness as a distance to a horizon (a consistency test fails); and the heat-flow collision time of the zeros 9 and 10 (−1.877909073; the site recorded −1.8837); see [`papers/RELEASE_NOTES_V5.md`](papers/RELEASE_NOTES_V5.md)): a physical analogy model with exact dictionaries and numerical comparisons; scripts and result files included. New in version 5: the horizon as an absorber (Kirchhoff's law, greybody factors, echoes at the delays log n within the model; as a statement about gravitational waves, speculation); motion (the heat flow of the zeros; the thickness as a heat time; no counterpart of free fall, rotation or superradiance). Version 4 (7 December 2026) corrected version 3 in two places, the finite-height variance formula of the time delay and the description of the maxima constant √5/π as new ([`papers/RELEASE_NOTES_V4.md`](papers/RELEASE_NOTES_V4.md)), and added a search for predictions testable in experimental data (none specific to the model; a prime-comb template on cosmological spectra is null). New in version 3: forces and strings; surface tension; Hawking radiation and black-hole statistics; an open-channel SYK study; the reading of the bridge thickness corrected to uniform absorption in 67 passages. Sections 15 to 17 refereed by a second AI pass, not by a person.
- [The twin ladder: a geometric reduction to stated theorems of grh-lean](papers/geometric-v2/README.md) ([PDF](papers/geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf), 43 pages): a reduction that imports eight named, Lean-checked statements of `grh-lean`; the passage from them to the conclusion is formalised in Lean 4 (package `TwinLadder`). Companion note: [the deduction of the zero-free half-plane from Theorems A, B, C of grh-lean, in standard notation](papers/geometric-v2/Deduction_From_ABC_Standard_Notation.pdf) (11 pages), each statement with its `TwinLadder` declaration.
- [The twin ladder as a spinor pair with intertwiner](papers/intertwiner-form/README.md) ([PDF](papers/intertwiner-form/Twin_Ladder_Intertwiner_Form.pdf), 27 pages): a geometric form of the last step of the reduction, in the language of induced representations and intertwining operators, with a proved obstruction (the function Q is not a product of intertwiner coefficients) and a section on GL(4) and twistor space. Text and numerical checks; not formalised; read by a second AI run, not by a person. Ten statements are cited from an unpublished working note of the author.
- [A geometric form of the argument of grh-lean: degrees, frames and the theta chain (after Alpöge)](papers/geometric-form/README.md) ([PDF](papers/geometric-form/Geometric_Form_Of_The_Argument.pdf), 31 pages; [summary](papers/geometric-form/SUMMARY.md); [referee report](papers/geometric-form/REFEREE.md)): a geometric restatement of Theorems A, B, C and of the inequality that combines them, with hand proofs from named lower declarations. It shortens no proof. Measured reach: 0.98 percent of the lines proved by hand, 1.24 percent with restatements, 0.41 percent inside the three blocks that prove the theorems. Refereed by a second AI pass, not by a person.
- [Reader's edition of grh-lean: the argument](papers/short-proof/README.md) (the argument edition; [PDF](papers/short-proof/Short_Proof_Readers_Edition.pdf), 386 pages): an exposition in prose of the argument of `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge), following its readable edition. Formerly called the short edition.
- [Reader's edition of grh-lean: declaration by declaration](papers/long-edition/README.md) (the declaration-by-declaration edition, formerly called the long edition; twelve volumes, 7,593 pages; [volume 0](papers/long-edition/Long_Edition_Vol00_Front.pdf) here, all volumes of version 2 as assets of the release [`papers-2026-12-01-v2`](https://github.com/judegomila/zeta-explorer/releases/tag/papers-2026-12-01-v2); version 1 remains available at its tag `papers-2026-11-30`): every declaration with its Lean statement and a statement in prose. Sample-checked: independent checkers compared 3,911 of the 23,841 statements with the Lean text (3,866 faithful, 38 imprecise, 0 false, 7 uncertain); the rest were not individually checked. Quotations program-checked: the quoted Lean statement and the reference of all 23,841 entries were compared with the source by program (23,124 exact, 553 exact after normalisation, 164 truncated with a mark, 0 otherwise, after 37 corrections); this checks quotations, not prose.
- [Concordance: B. Liu's written proof, grh-lean, and the reader's edition of grh-lean: the argument](papers/concordance-liu/README.md) ([PDF](papers/concordance-liu/Concordance_Liu_Lean_Readers_Edition.pdf), 9 pages; [table](papers/concordance-liu/concordance.tsv)): a table of 66 correspondences between the statements of B. Liu, *On a complete written proof of the Riemann Hypothesis* (arXiv:2611.38136v1, 27 November 2026; an unrefereed preprint), the declarations of `grh-lean` and the statements of the argument edition, with the differences of statement written out. A reading aid produced by machine comparison and checked row by row; it is not a review and certifies nothing about any of the three texts.

Other expositions of the Lean proofs exist, several of them earlier than these documents; each document lists them with the date on which each first appeared ("Related expositions"). Relative to them, the reader's editions are statement-level texts on the readable edition of `grh-lean`, produced by machine reading with the stated checks, without motivation, examples or figures, and with no human check. Correction (2 December 2026): the lists named Baiying Liu among the texts that came to our attention after the first release, under the address of the companion text; the entry now stands among the texts available before the first release: Baiying Liu, *On a complete written proof of the Riemann Hypothesis*, 603 pages, arXiv:2611.38136v1 (27 November 2026), which follows the readable edition of `grh-lean` and treats the zeta function; its companion on Dirichlet L-functions (698 pages) was first posted at `hexagonmath.org/2611.01218` and has been version 2 of the same arXiv identifier since 1 December 2026 (details: [`papers/RELEASE_NOTES.md`](papers/RELEASE_NOTES.md), section "Corrections").

## Arithmetic theta geometry · 20 November 2026

The [research module](https://exploreriemann.com/#/rh-arithmetic-theta-geometry) presents version 0.2 of the geometric compression. It proves the finite frame and singular Schur identities, integral CM-minor separation, a packing bound without the source's extra support factor, and exact lattice cost accounting. The unrestricted lattice target is proved equivalent to the full-ray prime-ramp criterion; a specified arithmetic family still needs an independent cost estimate.

The [revised manuscript and full package](research-checkpoints/rh-arithmetic-theta-2026-11-20/geometric-compression/README.md) include source, proofs, four exact checkers, a 47-declaration source map, a static inventory of the 175,187-file Main import closure, and an explicit proof-obligation register. The generic S76 supplier, the selected Main construction, the family constructor and the character-window endpoint are located at source-body level. **This is a conditional research compression, not an RH proof, external peer review, or a completed Lean replay.** The [earlier analytic manuscript and ladder refinement](research-checkpoints/rh-arithmetic-theta-2026-11-20/README.md) remain public dependencies.

**Research direction audit (2026-09-30):** prioritize the exact arithmetic positivity branch of the twin-ladder / Weil / Toeplitz–Krein program for direct RH work; retain freezing permutations as the quantitative Λ program. The audit corrects the pole-free criterion, pole sign, flow-blindness scope, and continuum-diagonal/Volterra claims. It supplies independent interval replays of the 0.90 and 0.96 payloads. A follow-up [two-prime certificate](formalization/paper/weil-two-prime-certificate-2026-09-30.md) covers support width 1.3 using interval finite sections and analytic bounds on the full complement. This is a local computer-assisted result, not RH or a refereed novelty claim.

Read the [audit and two-prime extension contract](formalization/paper/rh-direction-audit-2026-09-30.md).

The [all-support follow-up](formalization/paper/weil-all-support-attempt-2026-09-30.md) extends the local certificate to width **1.6**, with every contributing prime power (`2,3,4`). It derives an exact signed remainder identity at arbitrary width, but does **not** prove the inequality needed for RH. It also records why adding prime powers is not a positive update and why the current constant tail bound becomes too expensive to scale directly.


The [prime-5 extension](formalization/paper/prime5-extension-2026-09-30.md) certifies width **1.65** with gap **10⁻¹⁴**, retaining the new edge coupling exactly. Both 184-dimensional parity blocks pass at 512 bits with full complement bounds. A separately certified test shows that replacing the coupling by a crude collar penalty fails, although the full Weil form is positive on that test.

The [prime-7 extension](formalization/paper/prime7-extension-2026-10-01.md) now certifies width **2** with gap **10⁻²⁴** for smooth pole-free tests supported in (-1,1). It retains the exact four-node interactions of primes 5 and 7 and includes all contributing prime powers (`2,3,4,5,7`). Both 288-dimensional blocks pass a 768-bit interval congruence check with full complement bounds. Direct interval LDL was initially inconclusive; the successful check preserves all input uncertainty. The next prime-power-8 step has an eight-node decomposition and a verified baseline, but its full positivity remains uncertified. These are local results requiring independent review, not RH or formally verified theorems.

The [unbounded-support follow-up](formalization/paper/unbounded-support-translation-2026-10-01.md) derives an RH-equivalent growth criterion for **one fixed pole-free test and its two signed translates**. A subexponential bound on their interaction would suffice; that bound is **not proved**. The note gives the exact prime-power formula, its Laplace-transform proof, and a limitation of the current scalar-baseline method. Interval checks cover seven two-dimensional test spaces with separations 2 through 14; they do not enlarge the full-space width-2 certificate. Independent review of the reduction remains necessary.

The [energy and refinement attempt](formalization/paper/unbounded-support-energy-2026-10-01.md) isolates a one-sided bound on signed pairs of distinct prime powers; the diagonal already has an unconditional cubic bound. It derives a global weighted energy bound for **almost every multiplicative prime-sign twist**, but does **not** transfer that result to ordinary zeta's all-plus assignment. Exact refinement preserves the large-separation problem, and a sharp prime cutoff creates an exponential boundary artifact. Twelve rational/512-bit check groups cover these identities and continuous finite energy integrals through separation 6. The deterministic global bound and RH remain unproved; independent review is required.

The [all-plus completion attempt](formalization/paper/all-plus-recovery-attempt-2026-10-01.md) proves that the **raw uniform conditioning bound is false**, because its moving edge has exponentially growing energy even under RH. It constructs a centered recovery with an exact, checked endpoint identity, but does not prove its uniform bound. Any fixed positive sign bias retains the original deterministic mean; termwise absolute prime-pair bounds also grow exponentially. Nine rational/512-bit audit groups pass. These findings reject proposed shortcuts and correct the recovery target; they do not complete the proof or improve the unconditional growth exponent.

Reproduce:

```sh
npm run audit:rh
python -m pip install -r scripts/requirements-rh-audit.txt
python scripts/audit-route-i-certificate.py --self-test
python scripts/audit-route-i-certificate.py --certificate 090
python scripts/audit-route-i-certificate.py --certificate 096
python scripts/certify-weil-two-prime.py
python scripts/audit-weil-continuation.py
python scripts/certify-weil-window.py
python scripts/audit-prime5-blocks.py
python scripts/audit-prime5-collar.py
python scripts/certify-prime5-extension.py
python scripts/audit-prime7-blocks.py
python scripts/audit-prime7-acceptance.py
python scripts/certify-prime7-extension.py
python scripts/audit-unbounded-translation.py
python scripts/audit-unbounded-energy.py
python scripts/audit-all-plus-recovery.py
```

**Author:** Jude Gomila, with an AI fleet (Claude, Codex, ChatGPT) under human direction · **Live app:** `npm run dev` · **Papers:** `research-inputs/` (the consolidated twin-ladder paper, the permutation-architecture paper, the twistor framework note)

---

## What the program established before the formal proof

| Result | Grade |
|---|---|
| Flow-blindness: an explicitly flow-stable class containing the Riemann profile cannot force all-real zeros | Conditional-class theorem (Rodgers–Tao input); application hypotheses must be checked |
| Frozen-rung ⟺ Platt–Trudgian: freezing the ladder rungs *is* the PT mechanism, capped at verified zero height | Theorem, Lean-verified components |
| The permutation atlas: every rearrangement family classified; isometries provably no-gain; the one possible-gain family merged (verified) with the weld ladder | Theorem + classification |
| Route map: distinguish exact reformulations, local certificates, numerical evidence, and open obligations | Research assessment; no universal impossibility theorem |
| Θ-trap flow invariants, heat-discriminant t_c, Route-B lim-sup (PCC/GUE-free), isolation-onset closed forms incl. `c* = √(2+√3)−1`, `c_glob = c_half` | Theorems, most Lean-verified |
| Ramanujan-reversal identity + row sum `R_n(1) = n^{n−1}` proved from scratch (Abel's binomial theorem + tree-function ODE built en route — theory mathlib lacks) | **Kernel-verified**, upgraded two open conjectures to theorems |
| The `[B_v,Π_p]` weld bracket driven 41× → the class sandwich `[0.2320723, 0.24502]`, now one copositivity certificate from its floor | Rigorous chain (refereed through continuation 19; newest stretch pending referee) |
| PT-floor audit: verified zero height is what binds `Λ ≤ 0.2`; the barrier-tightening class refuted as an approach | Audit, confirmed three ways |

**Machine verification:** 20 kernel-verified Lean 4 projects under `formalization/lean-aristotle/` (Harmonic Aristotle pipeline; every theorem on the three standard axioms; independent statement-faithfulness reviews). The verified general argument principle on rectangles, Abel's binomial theorem, tree-function ODE theory, and an IVT interlacing induction are PR-ready theory mathlib currently lacks.

**The discipline is the differentiator:** a corrections ledger of caught overclaims, paper-wins drafting passes that have caught 14+ spec errors before anything was quoted (including an essential hypothesis the paper's prose omitted, and a provenance gap in its numerical anchor), evidence grades on every claim, and `DEAD-END-FORNOW` rather than silent deletion. No false QED.

## The autonomous research fleet

A 24/7 multi-engine loop works a live improvement queue (5,737 tickets to date):

- **API pool** (parallel workers) + **Fable-5 frontier engine** (deep single-target runs; produced the 40+-theorem weld ladder) + **frontier scout** (ticket generation from sub-gaps)
- **Aristotle formalization pipeline** — 31+ jobs across 5 waves; drafting passes re-read the source before every submission; deliveries are files-only with provenance
- Independent referee panels on every engine-produced "rigorous" chain; partial-result and BLOCKED verdicts are first-class outcomes, reported as such
- Crash-checkpointing, orphan-commit salvage, worktree-isolated fanout, interval-arithmetic (Arb/FLINT, Rust `inari`) compute lanes

## The web explorer

```bash
npm install
npm run dev        # local
npm run build      # → dist/ (regenerates the live fleet-status snapshot)
```

570 routes in a warm editorial theme. The main pages:

| Route | What it is |
|---|---|
| `/atlas` | The approach map, fully broken out — all 44 routes inline across six areas |
| `/route-map` | The dense wall map: status + exact split point of every route |
| `/what-we-know` | The consolidated state + the two-tier **no-go landscape** (ours + the field's) |
| `/permutation-architecture` | The typed freeze calculus, the Λ ≤ 0.14 contract, the permutation + route atlases, the Lean verification record |
| `/state-of-field` | How the wider community approaches RH (2023–2026), cited, with engagement points |
| `/lambda-bounds`, `/lambda-timeline` | The evidence-graded Λ ledger and its history |
| `/critical-line-proportion` | The κ record (peer-reviewed 5/12; the external Claude/Anthropic ≥ 2/3 result, qualified) |
| `/viz-twistor-dual-intertwiner` | Flagship 3D: the Robinson congruence, its dual, the intertwiner, ζ on the fibers, fiber freezing |
| `/sign-switching` | Linked exact collision half-disk / modal diameter and full-kernel even-minus-odd energy identity; finite Ξ benchmarks, global inequality open |
| `/visualizations`, `/animations`, `/simulators` | 120+ visualization pages, 53 rendered films, 12 interactive simulators |
| `/engine-room`, `/improvement-queue` | Live fleet ops + the ticket queue |

The home page leads with **ζ itself, live** — domain coloring of the critical strip with the zeros as phase vortices and the twin-ladder interferometer across the σ ↔ 1−σ mirror. Even the 404 is a zeta plot.

## Repository layout

```
src/pages/            570 route pages (editorial theme)
src/data/             evidence-graded result modules with self-executing assertion tripwires
src/math/             evaluators (Riemann–Siegel, Borwein η, Euler–Maclaurin, model flows)
formalization/        Lean 4: lean-aristotle/ (20 verified projects), lean-mathlib-probe/, targets ledger
native/gate2-lane-a/  the C_E,17 native scanner (anchor-gated; see its README)
research-inputs/      the papers + delivered evaluator conventions (provenance-pinned)
rust/interval-rk4/    interval-arithmetic compute lane
scripts/              fleet engines, health gate, assertion sweeps, deploy publisher
```

Build-time discipline: `npm run build` runs a nav-link audit, bundle-size tripwires, and the site ships only through a browser-based health gate (all routes must render clean in real Chromium).

## Honest framing rules (enforced app-wide)

Functional language only; candidates are candidates until refereed; contracts are not bounds; internal drafts that didn't survive are "corrected/superseded," never implied publications; every numeric claim carries a grade and a tripwire; the status of RH is stated as an attributed fact (formally certified on 21 November 2026; no human referee report published), never in the project's own voice.

**License:** MIT
