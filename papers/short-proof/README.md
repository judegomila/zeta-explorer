# Short proof, reader's edition

> **Status (30 November 2026).** An exposition. It restates in prose the statements and the proof structure of
> part of the Lean 4 development `grh-lean`; it adds no verification beyond the comparison of its statements
> with the Lean text, and it does not state in its own voice that the Riemann Hypothesis, or any statement on
> zeros of L-functions, is proved. Produced by machine reading under written instructions, with independent
> checking passes described below. Not prepared, reviewed or endorsed by the authors of `grh-lean`. Not refereed.

Status sentence used on the site: a Lean 4 proof (L. Alpöge, with Claude) was certified as a formal statement
and proof by the Lean FRO and the Mathlib Initiative on 21 November 2026; no human referee report on the
mathematics has been published. `grh-lean` is a later, shorter rewriting of that proof; its authors state that
it has passed machine checks only.

`Short_Proof_Readers_Edition.pdf` (381 pages): "A reader's edition of grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions, after Alpöge", dated 26 November 2026. The earlier title, "The short Lean proof of the Riemann Hypothesis for Dirichlet L-functions", was changed after the second check because it named the object as a proof in the document's own voice.

## What the document is

An exposition, written as a mathematics paper for a number theorist, of the folder `src/New` (with `Statements.lean`, `Main.lean`, `New/Main.lean`) of the readable edition of the Lean 4 development `lsernau/grh-lean`, folder `grh/`, at commit `72fead102f663d5c7a407964a13dc0cf9d977207` (308 files, 192,036 lines, 9,190 declarations by a text count; `src/New` alone has 306 files and 191,998 lines, the other two files are `Statements.lean` and `Main.lean`).

- Every numbered statement carries the Lean name and file of the declaration it states and reproduces its hypotheses, quantifier order, constants and exponents. "Theorem (Lean: name; file)" means that the Lean kernel accepted a declaration with that statement.
- Proofs are outlines that follow the Lean proofs: main steps with the lemmas used; routine verifications are named and left out; steps closed by automation are not reproduced.
- Text between two small circles (macro `\notread`) is stated from a head note, a docstring, `GUIDE.md`, `INDEX.md` or from the content of a Mathlib declaration, and not from a Lean statement that was read.
- The mark [LOG] after an inequality means that Lean closes it by the size mechanism `Data.le_of_hasLogBound`; the exponents found by instance search are not reproduced.

The document does not state in its own voice that the Riemann Hypothesis, or any statement on zeros of L-functions, is proved. The authors of the Lean development state that it has passed machine checks only and that no mathematician has read it through.

## Contents and page counts

| part | file | pages |
|---|---|---:|
| title, abstract, contents, introduction, leitfaden, status, licence notice | `tex/front.tex` | 14 |
| 0. Inputs from the library | `tex/inputs.tex` | 15 |
| 1. Statements, the criterion and the reduction | `tex/p01.tex` | 34 |
| 2. Derivatives of theta functions | `tex/p02.tex` | 28 |
| 3. Upper bound I: kernels, objects and the tools of the seesaw | `tex/p03.tex` | 38 |
| 4. Upper bound II: the seesaw identity, divisibility, size, elementary divisors | `tex/p04.tex` | 36 |
| 5. Spanning I: the second moment and its unfolding | `tex/p05.tex` | 34 |
| 6. Spanning II: the remaining terms, the main term, two frames at one place | `tex/p06.tex` | 38 |
| 7. Lower bound: the determinant | `tex/p07.tex` | 41 |
| 8. Lower bound: one lift | `tex/p08.tex` | 26 |
| 9. Lower bound: congruences | `tex/p09.tex` | 51 |
| 10. Supplement: discrete series with a large gap | `tex/p10.tex` | 13 |
| Index of Lean names (798 entries) | generated | 13 |
| total | | 381 |

The outline (`OUTLINE.md`) budgeted about 250 pages; the parts exceed their budgets because no hypothesis or required statement was dropped to save space. The notes of each part report its excess.

## How it was produced and checked

1. Reading. The 308 files were divided into 57 reading units. Each unit was read declaration by declaration into prose beside the Lean statement, and each reading was compared with the Lean text by an independent checker; the corrections of the checker reports were applied when the parts were written.
2. Writing. The ten parts were written from the readings, the checker reports, a glossary and the Lean files, following `OUTLINE.md` (what each part states, takes and exports) and `STYLE.md` (conventions). Notes: `notes/pNN.md`.
3. Verification of the parts. Each part was compared with the Lean source, statement by statement and proof by proof, by an independent pass. Reports: `notes/pNN.verify.md`. Totals over the ten parts, as first written:

| part | statements checked | faithful | imprecise | false | proof steps missing or incorrect |
|---|---:|---:|---:|---:|---:|
| 1 | 55 | 54 | 1 | 0 | 0 |
| 2 | 51 | 50 | 1 | 0 | 3 |
| 3 | 54 | 52 | 2 | 0 | 4 |
| 4 | 55 | 54 | 1 | 0 | 5 |
| 5 | 73 | 69 | 3 | 1 | 2 |
| 6 | 58 | 57 | 0 | 1 | 3 |
| 7 | 69 | 69 | 0 | 0 | 0 |
| 8 | 42 | 40 | 2 | 0 | 2 |
| 9 | 65 | 61 | 4 | 0 | 1 |
| 10 | 19 | 19 | 0 | 0 | 0 |
| total | 541 | 525 | 14 | 2 | 20 |

   The 541 numbered statements carry 759 Lean declarations (tags `\lean`, `\leanalso`). All 16 statement defects and all 20 proof defects were corrected after the Lean declarations concerned were reopened, and the same kinds of error were searched for in the rest of each part (last section of each `notes/pNN.md`; for part 7 the two imprecisions in unnumbered text and one proof remark of the report were corrected during assembly).
4. Assembly. `tex/front.tex` and `tex/inputs.tex` were written; two cross-part label keys were corrected; an index of Lean names was added; the document was built with no undefined reference and no multiply defined label.
5. Second check (26 November 2026). Four further independent passes compared the text with the Lean source. Reports: `notes/recheck-a.md` (parts 1 to 5), `notes/recheck-b.md` (parts 6 to 10), `notes/recheck-inputs.md`, `notes/recheck-front.md`.

| pass | items | agree | imprecise | false or hypothesis missing |
|---|---:|---:|---:|---:|
| parts 1 to 5: 27 corrected passages | 27 | 26 | 1 | 0 |
| parts 1 to 5: control sample of statements found faithful in the first check | 74 | 74 | 0 | 0 |
| parts 6 to 10: 28 corrected passages | 28 | 28 | 0 | 0 |
| parts 6 to 10: control sample | 61 | 61 | 0 | 0 |
| part 0 (inputs): all 29 numbered statements, first independent check | 29 | 22 | 6 | 1 |
| front matter (title to licence notice), first independent check | 73 | 63 | 9 | 1 |
| total | 292 | 274 | 16 | 2 |

   - The 55 corrected passages are the 36 defects of the first check and the other changes recorded with them in the notes. The one found imprecise is the column "used in" of one row of Table 1.1; no statement is affected. Both statements found false in the first check (5.38 and the position set in part 6) now agree with Lean.
   - Control sample: 135 of the 525 statements found faithful in the first check (17, 14, 15, 14, 14, 13, 12, 12, 12, 12 in parts 1 to 10). All 135 agree. Only statements were compared in the sample, not proof outlines.
   - Inputs: the statement with a missing hypothesis is `CMLattice.chowla_selberg` (`d` prime with `d % 8 = 7`). Outside the statements, 7 names of the table of folders stood under a folder that does not define them, 2 table entries misquoted their source, and 3 further table entries and 2 remarks were reworded.
   - Front matter: the false item is a cancellation attributed to Theorem C that belongs to the size bound of Theorem A(a) (also in the caption of the table of cancellations in part 1). 8 further points were reported as unclear and were clarified.
   - All corrections listed by the four reports were applied after the Lean declarations concerned were reopened, including the one optional precision of `recheck-a.md` (proof of Theorem 3.52); none was declined. See `notes/CHANGES.md`.

## Limits

- No verification is added beyond the comparison of statements with the Lean text. Nothing of the Lean development was compiled or run. The document does not assess whether the argument is correct.
- The passages corrected after the first check were rechecked in the second check. The corrections made after the second check (one table cell and one caption in part 1, one sentence in part 3, the inputs, the front matter) were not submitted to a further independent pass.
- 390 of the 541 examined statements of parts 1 to 10 were found faithful in the first check and are outside the control sample; they were compared with Lean once. Proof outlines other than the corrected ones were compared with Lean once. Ten numbered environments of parts 1 to 10 (nine remarks, one notation) were not examined.
- Not reopened in the second check: items 10 and 11 of the change log of part 9, item (3) of the cup-exponent theorem of part 9, and the optional proof remarks of the first reports on parts 7 and 10. In the front matter, the descriptions of the content of sections 2, 5, 6, 9, 10 beyond the quoted statements were not compared line by line with Lean. In the inputs, theorem numbers in the printed sources and the descriptions of Mathlib declarations were not verified.
- The library `src/Lib` (495 files; 285,088 lines, of which 177,492 are neither blank nor comment; the same count gives 122,410 for the 308 files expounded) is assumed and listed, not expounded. Its statements are often weaker than the theorems of the literature with the same names and use the library's own definitions; no comparison with the literature is made. Literature is given as "cited by the repository".
- About nine tenths of the 9,190 declarations are not stated individually; long families of auxiliary lemmas are summarised in tables.
- Proof outlines follow the readings; where a reading recorded only the lemmas used, the outline names those lemmas (see the notes of parts 6 and 9).
- Open points (all marked in the text or listed in the notes): the content of Mathlib declarations (`RiemannHypothesis`, `LinearMap.normDet`, `LFunction_changeLevel` and others) is not in the repository and is marked; which `Star` instance is meant in the fields `piMBar_mul_star`, `piN_mul_star` of `Data`; the quotient instance of `HasLogBound`; eighteen names of the last subsection of part 9 are given as table rows in outline and not as numbered statements; the library's `artinMap` is defined by a choice principle and, by its docstring, the existence of the chosen homomorphism is not proved in its file.

## Build

From `tex/`: `latexmk -pdf main.tex` (pdfLaTeX, `makeindex`). Files: `main.tex`, `preamble.tex` (shared macros, the only place where packages are loaded), `front.tex`, `inputs.tex`, `p01.tex` ... `p10.tex`. The folders `tex/build-pNN/` hold the wrapper files with which single parts were compiled.

## Source and licence

Source: `https://github.com/lsernau/grh-lean`, folder `grh/` (readable edition), commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Copyright 2026 Anthropic, PBC; licensed under the Apache License, Version 2.0. According to its README the development is a rewriting of Levent Alpöge's Lean proof.

This document is a derived work of that development: it restates its statements and proof structure in prose, reproduces Lean names and file names and quotes sentences of its documents. Copies of the files `LICENSE`, `NOTICE` and `ATTRIBUTION.md` of the work are in `third-party/grh-lean/`; the text of `NOTICE` and a statement of changes are printed in the section "Licence notice" of the document. The document is not part of the original work and was not prepared or reviewed by its authors.

Licence of the new text. The licence notice printed in the document says: "No separate licence is declared here for the new text of the present document." The file `LICENSES.md` at the root of this repository lists `papers/` under CC BY 4.0. Whether the new text of this derived work is offered under CC BY 4.0, under the Apache License 2.0, or under both has not been decided; see `../RELEASE_NOTES.md`, "Open points". The material taken from `grh-lean` (Lean names, file names, quoted sentences, the text of `NOTICE`) remains under the Apache License, Version 2.0.

Changes made for the release of 30 November 2026 are listed in `../RELEASE_NOTES.md` (in the document itself: four words removed from the licence notice; 381 pages before and after).

The companion edition that reads every declaration, including the library, is in `../long-edition/`.
