# The twin ladder: a geometric reduction to stated theorems of grh-lean

> **Status (1 December 2026, release version 2).** Draft, not refereed. A reduction: it imports eight named, Lean-checked
> statements of the Lean 4 development `grh-lean` and proves the passage from them to the statement that no
> Dirichlet L-function vanishes in Re s > 1/2. That passage is formalised in Lean 4 (package `TwinLadder`) and
> compiled against `grh-lean`. The manuscript is not a proof independent of `grh-lean`, examines none of the
> imported proofs, and does not state in its own voice that the Riemann Hypothesis is proved. Prepared by an AI
> system under the author's direction. No human referee has read `grh-lean`, the package or the manuscript.

Author: Jude Gomila. Title of the paper: "The twin ladder: a geometric reduction of the Riemann Hypothesis for
Dirichlet L-functions to stated theorems of grh-lean (after Alpöge)", version 2 of the reduction (26 November
2026, revised 30 November 2026); release version 2, 1 December 2026. The Lean development `grh-lean` is the
work of L. Sernau and colleagues at Anthropic, with Claude, after L. Alpöge; the author of this paper is not an
author of it.

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

## Release version 2 (1 December 2026): changes since the first release

The first release (30 November 2026) remains available, unchanged, at the tag `papers-2026-11-30`. "Version 2"
in the title of the paper counts versions of the reduction; "release version 2" counts public releases.

- Paper (43 pages; 39 in the first release): new Appendix C with the changes, the verification record above
  (it replaces the incomplete status wording of the first release and cites the third-party Comparator and
  lean4lean runs on `grh-lean`), an edition note (the constants of the readable and compact editions of
  `grh-lean` differ; the paper follows the readable edition) and a list of related expositions with the date
  each first appeared; pointers to the record in the abstract, Sections 1, 7 and 11; the attribution of
  `grh-lean` in the abstract now includes "with Claude"; two references added. No statement, proof, formula or
  number of Sections 2 to 11 was changed, and no file of the Lean package was changed.
- New companion note `Deduction_From_ABC_Standard_Notation.pdf` (11 pages; source `deduction/main.tex`): the
  same deduction in standard notation, without the twin-ladder vocabulary. Its 14 numbered statements with
  proofs each name their `TwinLadder` declaration; 12 are machine-checked as printed and 2 in a narrower form
  (stated there).
- `lean/CHECKERS.md`: the verification record added at the head; the record of our own runs is unchanged.

## Related expositions

M. O. Rubinstein's outline (An outline of the shortened proof of the Riemann hypothesis, version 1.5.7,
29 November 2026, <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf>) proves the same
deduction from Theorems A, B, C by hand in a few pages, in standard notation (its Sections 9, 10 and 3); so do
D. Wei's exposition (for the compact edition), J. Adriazola's "canonical" manuscript and, for the Riemann zeta
function, B. Liu's text (arXiv:2611.38136v1, 27 November 2026; Proposition 5.3, Proposition 47.1, Lemma 46.1
with Proposition 46.2). This paper does not differ from them in the mathematics of the deduction; it differs in
being written in Lean and compiled against the readable edition of `grh-lean`, and in its vocabulary. Appendix C of the paper lists the related
expositions known to us in two groups, those available before the first release of 30 November 2026 (with the
date each first appeared) and those that came to our attention after, without evaluation and without any claim
of priority.

Correction (2 December 2026), in `sections/v2-related.tex`, `sections/v2-related-ours.tex`,
`sections/v2-related-short.tex` and both PDFs: the list of Appendix C named Baiying Liu in group (b), without a
title and under the address of the companion text. The entry is now in group (a): Baiying Liu, *On a complete
written proof of the Riemann Hypothesis*, 603 pages, arXiv:2611.38136v1 (27 November 2026); it follows the
readable edition of `grh-lean` and treats the zeta function; its companion on Dirichlet L-functions (698 pages)
was first posted at `hexagonmath.org/2611.01218` and has been version 2 of the same arXiv identifier since
1 December 2026. The paragraphs that name the texts proving the same deduction by hand (Appendix C of the paper,
introduction of the companion note) now name this text as well. Both PDFs were rebuilt (43 and 11 pages, as
before); no other text was changed.

## What is here

| path | what |
|---|---|
| `Twin_Ladder_Geometric_Reduction_v2.pdf` | the paper, 43 pages |
| `Deduction_From_ABC_Standard_Notation.pdf`, `deduction/` | companion note in standard notation, 11 pages, and its LaTeX source |
| `main.tex`, `preamble.tex`, `sections/`, `figures/` | LaTeX sources |
| `checks/` | numerical consistency checks of formulas and constants (`check_v2.py`, its log, the ledger scripts) |
| `notes/` | scoping study of the single-prime sub-ladders (Section 8 of the paper), a two-page standalone note, its check scripts |
| `CHANGES.md` | changes between the forms of this version |
| `MAPPING.md` | the author's constructions set against `grh-lean`, pairing by pairing, with the place where each analogy stops |
| `lean/` | the Lean 4 package `TwinLadder` (2,226 lines and 103 declarations by the count in `lean/README.md`), `README.md`, `FINDINGS.md`, `PLAN.md`, `LOG.md`, `CHECKERS.md`, `checker-logs/`, build and check scripts, `third-party/grh-lean/` (licence files of `grh-lean`) |

Size: 2.1 MB.

## What was checked, and how

- The Lean kernel accepts the final statements of `TwinLadder` from the Imports, with no `sorry`, no new axiom
  and the axioms `propext`, `Classical.choice`, `Quot.sound` only (`lean/README.md`, with the output of the
  final clean build).
- A dependency check finds no reference from the formal proofs to the modules of `grh-lean` that they replace;
  a negative test shows that the check detects such a reference.
- Independent checkers run offline on 30 November 2026 on `grh-lean` and on `TwinLadder`: the official replay
  tool (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both;
  `lean4lean` gave no verdict; Comparator was not run (`lean/CHECKERS.md`, `lean/checker-logs/`). Third-party
  Comparator and `lean4lean` runs exist for `grh-lean` (verification record above), not for `TwinLadder`.
- Section 8 (sub-ladders) is proved in the text and checked numerically only; it is not formalised.

## Limits

- The eight Imports are theorems of `grh-lean` (commit `72fead10`); their proofs were compiled but not read.
  The steps proved here replace 26 of the 9,190 declarations of `src/New` of `grh-lean` (0.28 per cent).
- Items N1 to N10 of Section 11 of the paper list what was not checked.
- The Lean package needs `grh-lean` at `../grh-lean/grh` relative to `lean/` (it is not included; see
  `lean/lakefile.toml`). The launch scripts `run.sh`, `lockrun.sh`, `mg.sh` and the drivers in `checker-logs/`
  are those of the original runs on a build machine with a job launcher and a container image that are not part
  of this release; they take the build host from the environment variable `BOX`. `build.sh`, `check.sh`,
  `cleancheck.sh` are the steps run inside the container.
- The paper cites an earlier draft of the reduction and the author's catalogue of his constructions; neither is
  part of this release.

## Build of the paper

`latexmk -pdf -outdir=build -jobname=Twin_Ladder_Geometric_Reduction_v2 main.tex` (pdfLaTeX). The note: from
`deduction/`, `latexmk -pdf -outdir=build -jobname=Deduction_From_ABC_Standard_Notation main.tex`.

## Licence

- Text of the paper, notes and figures: CC BY 4.0, as for `papers/` in `LICENSES.md` at the root of this
  repository. Scripts (`*.py`, `*.sh`): MIT.
- `grh-lean` is Copyright 2026 Anthropic, PBC, under the Apache License, Version 2.0; it is a rewriting of
  Levent Alpöge's Lean proof. No file of `grh-lean` is copied here. Appendix A of the paper quotes the
  statements of 38 of its declarations, and some intermediate Lean statements of `TwinLadder` were transcribed
  from statements of `grh-lean`; `lean/third-party/grh-lean/` holds its `LICENSE`, `NOTICE` and
  `ATTRIBUTION.md`. Changes: the package re-proves the last steps of the development (the files named in
  `lean/README.md`, "Size comparison") by a different argument and imports the rest unchanged.
- The Lean files of `TwinLadder` and the build scripts: MIT, by the same policy (Lean sources and scripts). The
  package depends on `grh-lean` (Apache License 2.0), which is not included.
