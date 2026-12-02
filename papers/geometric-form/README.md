# A geometric form of the argument of grh-lean: degrees, frames and the theta chain (after Alpöge)

> **Status (3 December 2026, first release).** Working manuscript. A geometric restatement of the top layers of
> the argument of `grh-lean`, with hand proofs of the restated steps from named lower declarations. It shortens
> no proof and adds no evidence for the conclusion of `grh-lean`. Prepared by an AI system (Claude) under the
> author's direction; refereed by a second AI pass (`REFEREE.md`), not by a person. Not formalised.

Author: Jude Gomila. `grh-lean` is by L. Sernau and colleagues (Anthropic, with Claude; after L. Alpöge); it is
not the author's work.

On the title: an earlier draft had "slopes, frames and the theta chain". The internal check withdrew the
identification with Bost's slope inequality, and the word "slopes" was removed from the title (`REFEREE.md`,
item S2; Section "Referee changes" of the manuscript, item R2).

## What is here

| path | what |
|---|---|
| `Geometric_Form_Of_The_Argument.pdf` | the manuscript, 31 pages (27 pages of 2 December 2026; the verification record in Section 1 and the section "Related expositions" were added for the release) |
| `tex/main.tex`, `tex/verification.tex`, `tex/related.tex` | LaTeX sources (the two small files are the paragraphs printed in the other papers) |
| `SUMMARY.md` | summary: what the geometric form means, what was achieved, what was not, measured reach, referee changes |
| `REFEREE.md` | report of the internal adversarial check of 2 December 2026 (a second AI pass): no fatal error, six serious and twelve minor points, all applied to the manuscript |
| `01-slopes.md`, `02-theorem-A.md`, `03-theorem-B.md`, `04-theorem-C.md` | the four working notes that precede the manuscript, each with a dated correction block at its head (see below) |
| `scripts/` | eight Python scripts with their outputs (`*.log.txt`, `*.out`): toy lattices, degree of the divisor, formal-group and period checks, frame models, the two reach counts |
| `checks/` | four Python scripts: the rung identity, Katz's rate in a model, and the two checks added by the referee |

Size: 1.1 MB.

## What the manuscript is (its own summary)

The argument of `grh-lean` rests on three theorems and one inequality that combines them. In the manuscript they
read as follows, in the language of lattices with a hermitian norm.

- One quantity, the certified degree of a space of target forms; under a descent hypothesis (D), which
  `grh-lean` does not state and which is open, it is at most the normalised Arakelov degree.
- Theorem A as a statement on sections: equivalent to the Lean statement by a change of normalisation; it carries
  no further content.
- Theorem B, proved in full from four inputs of `grh-lean` on the Poincaré map. The near-tight-frame statement is
  a consequence of the inputs and does not by itself imply Theorem B.
- Theorem C, proved in full from six statements of `grh-lean` (product formula for one Gram determinant).
- The main inequality as a comparison of two bounds for one certified degree. It is not an instance of Bost's
  slope inequality; the relation is an analogy.

End-to-end statement: "Imports ⇒ no Dirichlet L-function vanishes for Re s > 1/2", with 19 named declarations of
`grh-lean` (about 9 more used implicitly), four Imports and three textbook facts of `papers/geometric-v2/` for the
last step. Whoever trusts `grh-lean` has the conclusion without this manuscript.

**Measured reach** (script `scripts/reach_final.py`, on 191,998 lines and 9,220 declarations of `src/New`;
counts reproduced by the referee): 0.98 percent of the lines are proved by hand (100 declarations, 1,873 lines;
0.45 percent before this manuscript); 1.24 percent with the restatements; inside the three blocks that prove
Theorems A, B, C (180,801 lines, 94.2 percent) the part proved by hand is 0.41 percent, all of it in the files
that state or assemble the theorems. The reach into the analytic and arithmetic proofs is 0 lines. Nothing is
shortened: "replaced" means that a proof is on the pages, and in Lean nothing is saved.

Not achieved (from `SUMMARY.md`): no proof of an input of A, B or C is shortened; the Arakelov form of the upper
bound for a proper sub-lattice is not proved; the descent hypothesis is open; six open problems are stated.

**Status of the Lean proofs (the sentence used across `papers/`).** The joint statement of the Lean FRO and the
Mathlib Initiative of 21 November 2026 certifies the statement and the proof of the Riemann Hypothesis in
L. Alpöge's Lean release (a formal certification: reproduced compilation, comparison of the statement, kernel and
checker runs). `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge) has passed machine
checks, and independent checker runs of it are recorded by A. V. Sutherland and M. O. Rubinstein. No human referee
report on the mathematics has been published, for either artefact. The full verification record, with sources, is
printed in the PDF and stands in `papers/geometric-v2/README.md`. This document does not state in its own voice
that the Riemann Hypothesis is proved.

## The four notes

The notes are the working record from which the manuscript was written. The internal check did not read or
correct them. Each now has a correction block dated 3 December 2026 at its head, which names the claims of that
note that the check withdrew and points to the manuscript: the sign of the prime-sum identity (note 01, also 02);
"it is the equal-rank case of Bost's slope inequality" (note 01, also 04); the frame form read as equivalent to
Theorem B and "a method that loses a constant cannot work" (note 03); Arakelov degrees of sub-lattices (notes 02,
04). Where a note and the manuscript differ, the manuscript holds. The notes were not otherwise rewritten.

## How it was produced and checked

Lean files of `grh-lean` (commit `72fead10`) were read as text; nothing of it was built or run. Text, proofs and
scripts by an AI system under the author's direction. A second AI pass, which did not write the manuscript,
rederived every statement labelled THEOREM, compared every Import with the Lean file, reran the scripts under an
8 GB memory cap and checked the statement of Bost's inequality against two sources (`REFEREE.md`). It is an
internal check, not an external referee report.

## Limits

- No person has read the manuscript, the notes or the report.
- The proofs of the Imports (the three blocks, 94.2 percent of the lines) were not read.
- Hypothesis (D) is open; statements that depend on it say so.
- The content of the cited papers of Bannai and Kobayashi, Katz and Colmez was not read; some bibliographic data
  are from memory and are marked.
- The verification record and the list of related expositions are the paragraphs of 1 and 2 December 2026 and
  were not re-read for this manuscript.
- `scripts/count_reach.py` and `scripts/reach_final.py` need the source tree of `grh-lean` (path as argument);
  it is not included.

## Changes made for the release

Paths of the working folder were replaced by the paths of this folder; the PDF was renamed; six log files were
renamed to `*.log.txt`; ten references to unpublished working notes of the author were reworded; the date
line, the verification record, the section "Related expositions" and the PDF fields Title and Author were added;
the bibliography names the reader's edition by its present name. No statement, proof, formula or number was
changed. Every edit is listed in `papers/RELEASE_NOTES_V3.md`.

## Build

`cd tex && latexmk -pdf main.tex` (pdfLaTeX).

## Licence

As for the rest of this repository (`LICENSES.md` at the root): text and PDF under CC BY 4.0; scripts (`*.py`)
under MIT. Lean names and statements quoted from `grh-lean` (Copyright 2026 Anthropic, PBC) are under Apache 2.0;
its `LICENSE`, `NOTICE` and a statement of changes are in `papers/short-proof/third-party/grh-lean/`.
