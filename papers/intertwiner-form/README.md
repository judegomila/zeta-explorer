# The twin ladder as a spinor pair with intertwiner

> **Status (3 December 2026, first release).** Draft. A geometric form of the last step of the reduction in
> `papers/geometric-v2/`, with a proved obstruction. Text and numerical checks only: nothing here is formalised
> in Lean, and it is not a step of the machine-checked chain. Prepared by an AI system (Claude) under the author's
> direction; read once more by a second AI run (`REFEREE_SELF.md`), not by a person. Not refereed.

Author: Jude Gomila. `grh-lean` is by L. Sernau and colleagues (Anthropic, with Claude; after L. Alpöge); it is
not the author's work.

Full title: "The twin ladder as a spinor pair with intertwiner: a geometric form of the last step of the proof of
the Riemann Hypothesis for Dirichlet L-functions (after Alpöge and grh-lean)". The title names the proof
formalised in `grh-lean`; the paper is a description of one step of a reduction to named statements of it.

## What is here

| path | what |
|---|---|
| `Twin_Ladder_Intertwiner_Form.pdf` | the paper, 27 pages (25 pages of 1 and 2 December 2026, and Appendix B, "Related expositions", added for the release) |
| `main.tex`, `checks-summary.tex`, `related.tex` | LaTeX sources (`checks-summary.tex` is written by `checks/make_summary.py`; `related.tex` is the list printed in the other papers) |
| `checks/` | three Python scripts (mpmath, 34 to 40 digits) with their logs (`*.log.txt`), and the script that writes the tables of Appendix A |
| `REFEREE_SELF.md` | the author-side hostile reading by a second AI run: errors found and fixed, objections that remain |

Size: 1.1 MB.

## What the paper is

The last step of `grh-lean` passes from three theorems (A, B, C) to a one-sided bound for the remainder of a
prime sum with the weights Λ(n)(1 − χ_K(n)), and from there, by a criterion of Landau's type, to the absence of
zeros of Dirichlet L-functions in Re s > 1/2. That passage is machine-checked in the package `TwinLadder`
(`papers/geometric-v2/lean/`). The weights are those of the logarithmic derivative of Q = Λ_Q/Λ(·, χ_K). The
paper decides in what sense Q belongs to a pair of induced representations joined by a Knapp-Stein intertwiner:

- the relative intertwiner coefficient is the coboundary Q(2s − 1)/Q(2s) of Q with shift 1, not Q;
- **obstruction (proved in the text):** Q itself is not a product of intertwiner coefficients (its divisor has
  signed density −(T/π) log d; that of every coefficient is 0);
- Q(s) is, up to a constant, the ratio of the split-torus period to the CM period of the completed Eisenstein
  series (Hecke); for class number 3 (d = 23) the value at one Heegner point has zeros off the line, so the
  statement is not a property of the geometry alone;
- theorem: for fixed (d, q) the one-sided bound, with a sign condition, is equivalent to the relative coefficient
  having neither zeros nor poles in a half-plane apart from s = 1; the forward direction is an instance of two
  machine-checked declarations, the converse and the intertwiner vocabulary are text only;
- Section 8 (added 2 December 2026): GL(4), projective twistor space and its dual. The spherical coefficient is
  Λ(4s − 3)/Λ(4s), at bridge thickness 3/2; **no spherical coefficient of GL(4) reaches a thickness strictly
  between 0 and 1/2** (Theorem 8.6; its proof uses a proposition of an unpublished note, see "Limits"). The
  section gives no statement on zeros.

Measured reach into `grh-lean`: 0 declarations and 0 lines beyond those already replaced in `geometric-v2`. The
paper removes no Import and adds no Lean code.

**Status of the Lean proofs (the sentence used across `papers/`).** The joint statement of the Lean FRO and the
Mathlib Initiative of 21 November 2026 certifies the statement and the proof of the Riemann Hypothesis in
L. Alpöge's Lean release (a formal certification: reproduced compilation, comparison of the statement, kernel and
checker runs). `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge) has passed machine
checks, and independent checker runs of it are recorded by A. V. Sutherland and M. O. Rubinstein. No human referee
report on the mathematics has been published, for either artefact. The full verification record, with sources, is
printed in the PDF and stands in `papers/geometric-v2/README.md`. This document does not state in its own voice
that the Riemann Hypothesis is proved.

## How it was produced and checked

Sources read, text, numerical checks and typesetting by an AI system under the author's direction, without
network access for Sections 1 to 7 (classical theorems marked [M] are quoted from memory; those marked [V] were
confirmed as bibliographic entries only). Numerical checks: `checks/check_intertwiner.py`, `checks/epstein_d23.py`,
`checks/check_twistor.py` (52 checks passed), for d = 7 and d = 23, which are not parameters of the reduction;
the checks test identities, and none tests a statement about zeros. A second AI run read the draft as a hostile
referee (`REFEREE_SELF.md`); it is not independent of the first and is not a person.

## Limits

- No person has read the paper.
- Ten statements and two sections are cited from an earlier working note of the author that is not published
  (item N2 of "What was not verified" in the paper lists them). Their proofs are not available to a reader.
  Theorem 8.6 (no thickness strictly between 0 and 1/2 for GL(4)) is proved from Proposition 4.5(b) of that
  note, and Proposition 8.9 (annihilator duality) cites its Proposition 5.3; the obstruction for Q itself
  (signed density of the divisor) is proved in the text.
- Sections 4 to 8 are not formalised. The Lean package was not rebuilt for this paper.
- The verification record printed in Section 1 is the paragraph of 1 December 2026 and was not re-read against its
  sources; the list of related expositions is the list of 2 December 2026 and was not taken again.

## Changes made for the release

The reference to the unpublished working note was reworded (no title, no path); three log files were renamed to
`*.log.txt`; Appendix B and the date line were added. No statement, proof, formula or number was changed. Every
edit is listed in `papers/RELEASE_NOTES_V3.md`.

## Build

`latexmk -pdf main.tex` (pdfLaTeX). `python checks/make_summary.py` (run inside `checks/`) rewrites
`checks-summary.tex` from the logs.

## Licence

As for the rest of this repository (`LICENSES.md` at the root): text and PDF under CC BY 4.0; scripts (`*.py`)
under MIT. Lean names quoted from `grh-lean` (Copyright 2026 Anthropic, PBC; Apache 2.0) are quoted as names
only; the notice of `grh-lean` is in `papers/geometric-v2/lean/third-party/grh-lean/`.
