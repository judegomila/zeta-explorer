# The twin ladder: a geometric reduction to stated theorems of grh-lean

> **Status (30 November 2026).** Draft, not refereed. A reduction: it imports eight named, Lean-checked
> statements of the Lean 4 development `grh-lean` and proves the passage from them to the statement that no
> Dirichlet L-function vanishes in Re s > 1/2. That passage is formalised in Lean 4 (package `TwinLadder`) and
> compiled against `grh-lean`. The manuscript is not a proof independent of `grh-lean`, examines none of the
> imported proofs, and does not state in its own voice that the Riemann Hypothesis is proved. Prepared by an AI
> system under the author's direction. No human referee has read `grh-lean`, the package or the manuscript.

Author: Jude Gomila. Title of the paper: "The twin ladder: a geometric reduction of the Riemann Hypothesis for
Dirichlet L-functions to stated theorems of grh-lean (after Alpöge)", version 2, 26 November 2026, revised
30 November 2026.

Status sentence used on the site: a Lean 4 proof (L. Alpöge, with Claude) was certified as a formal statement
and proof by the Lean FRO and the Mathlib Initiative on 21 November 2026; no human referee report on the
mathematics has been published. That certification concerns Alpöge's release; `grh-lean` is a later, shorter
development after it, and its authors state that it has passed machine checks only.

## What is here

| path | what |
|---|---|
| `Twin_Ladder_Geometric_Reduction_v2.pdf` | the paper, 39 pages |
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
  `lean4lean` gave no verdict; Comparator was not run (`lean/CHECKERS.md`, `lean/checker-logs/`).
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

`latexmk -pdf -outdir=build -jobname=Twin_Ladder_Geometric_Reduction_v2 main.tex` (pdfLaTeX).

## Licence

- Text of the paper, notes and figures: CC BY 4.0, as for `papers/` in `LICENSES.md` at the root of this
  repository. Scripts (`*.py`, `*.sh`): MIT.
- `grh-lean` is Copyright 2026 Anthropic, PBC, under the Apache License, Version 2.0; it is a rewriting of
  Levent Alpöge's Lean proof. No file of `grh-lean` is copied here. Appendix A of the paper quotes the
  statements of 38 of its declarations, and some intermediate Lean statements of `TwinLadder` were transcribed
  from statements of `grh-lean`; `lean/third-party/grh-lean/` holds its `LICENSE`, `NOTICE` and
  `ATTRIBUTION.md`. Changes: the package re-proves the last steps of the development (the files named in
  `lean/README.md`, "Size comparison") by a different argument and imports the rest unchanged.
- The Lean files of `TwinLadder` carry no licence header. Which licence applies to them (MIT, as for Lean
  sources elsewhere in this repository, or Apache 2.0, as for `grh-lean`) has not been decided; see
  `../RELEASE_NOTES.md`, "Open points".
