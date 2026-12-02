# Reader's edition of grh-lean: the argument

Formerly called the short edition; the PDFs of version 2 still carry the earlier wording on their title pages; the names change at the next version. Short label: argument edition. The earlier name caused confusion with "the short Lean proof", which is `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge) and is not the author's work; `grh-lean` describes itself as "A short Lean 4 proof of the Generalized Riemann Hypothesis". The directory name `short-proof/` and the file names are unchanged, so that existing links keep working.

> **Status (1 December 2026, version 2).** An exposition. It restates in prose the statements and the proof structure of
> part of the Lean 4 development `grh-lean`; it adds no verification beyond the comparison of its statements
> with the Lean text, and it does not state in its own voice that the Riemann Hypothesis, or any statement on
> zeros of L-functions, is proved. Produced by machine reading under written instructions, with independent
> checking passes described below. Not prepared, reviewed or endorsed by the authors of `grh-lean`. Not refereed.

Author: Jude Gomila. A reader's edition prepared by the author, by machine reading with Claude (Anthropic), from the Lean development `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge). The author of this edition is not an author of the Lean development.

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

`Short_Proof_Readers_Edition.pdf` (386 pages; 381 in version 1): "A reader's edition of grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions (after Alpöge): the argument, following the readable edition", version 2, 1 December 2026 (version 1: 26 November 2026, with the title "A reader's edition of grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions, after Alpöge"). "Short" in the name of this edition describes `grh-lean`, the shorter Lean development written after Alpöge's release; it does not describe the length of this text, and it does not mean the compact edition of `grh-lean`: the text follows the readable edition (folder `grh/`). The earlier title, "The short Lean proof of the Riemann Hypothesis for Dirichlet L-functions", was changed after the second check because it named the object as a proof in the document's own voice.

## Version 2 (1 December 2026): changes since version 1

Version 1 (released 30 November 2026) remains available, unchanged, at the tag `papers-2026-11-30`.

- Title page: the author is named, with the line on how the text was prepared; the title says that the text follows the readable edition; a note says what "short" refers to. PDF metadata: Author "Jude Gomila".
- New unnumbered sections in the front matter (`tex/v2-record.tex`): "Version 2: changes since version 1", "Verification record" (the paragraph above), "Edition note" (the constants and names of the readable and compact editions of `grh-lean` differ; examples read in both editions; this text follows the readable edition), "Related expositions" (two groups: available before the first release of 30 November 2026, with the date each first appeared; came to our attention after; no evaluation, no claim of priority).
- Program check of the Lean names (30 November 2026, `../long-edition/quotecheck/quotecheck.py`): of the 798 tags `\lean`/`\leanalso`, 797 name a declaration of the cited file; one, `Data.filling.IsAdmissible` in part 5, names an unnamed instance, as the text there says. The program checks names and files, not the prose statements.
- No numbered statement, proof outline, table or formula of Sections 0 to 10 was changed.

Correction (2 December 2026), in `tex/v2-related.tex` and the PDF: the list of related expositions named Baiying Liu in group (b), without a title and under the address of the companion text. The entry is now in group (a): Baiying Liu, *On a complete written proof of the Riemann Hypothesis*, 603 pages, arXiv:2611.38136v1 (27 November 2026); it follows the readable edition of `grh-lean` and treats the zeta function; its companion on Dirichlet L-functions (698 pages) was first posted at `hexagonmath.org/2611.01218` and has been version 2 of the same arXiv identifier since 1 December 2026. The PDF was rebuilt (386 pages, as before); no other text was changed. A table matching 66 passages of that paper with Lean declarations and with the statements of this edition is in [`../concordance-liu/`](../concordance-liu/README.md).

Relative to the other expositions: this is a statement-level text on the readable edition, produced by machine reading with the checks stated below, without motivation, examples or figures, and with no human check.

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
| title, abstract, contents, introduction, leitfaden, status, version 2 sections, licence notice | `tex/front.tex`, `tex/v2-*.tex` | 19 |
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
| total | | 386 |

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

From `tex/`: `latexmk -pdf main.tex` (pdfLaTeX, `makeindex`). Files: `main.tex`, `preamble.tex` (shared macros, the only place where packages are loaded), `front.tex`, `v2-record.tex` with `v2-verification.tex`, `v2-edition.tex`, `v2-related.tex`, `v2-related-ours.tex` (version 2), `inputs.tex`, `p01.tex` ... `p10.tex`. The folders `tex/build-pNN/` hold the wrapper files with which single parts were compiled.

## Source and licence

Source: `https://github.com/lsernau/grh-lean`, folder `grh/` (readable edition), commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Copyright 2026 Anthropic, PBC; licensed under the Apache License, Version 2.0. According to its README the development is a rewriting of Levent Alpöge's Lean proof.

This document is a derived work of that development: it restates its statements and proof structure in prose, reproduces Lean names and file names and quotes sentences of its documents. Copies of the files `LICENSE`, `NOTICE` and `ATTRIBUTION.md` of the work are in `third-party/grh-lean/`; the text of `NOTICE` and a statement of changes are printed in the section "Licence notice" of the document. The document is not part of the original work and was not prepared or reviewed by its authors.

Licence. The new prose of this document is released under CC BY 4.0, by this repository's policy for `papers/` (`LICENSES.md` at the root). The Lean names and sentences quoted in it are from `grh-lean`, Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version 2.0, and are reproduced with its `NOTICE` and a statement of changes (printed in the section "Licence notice" of the document; copies of `LICENSE`, `NOTICE` and `ATTRIBUTION.md` are in `third-party/grh-lean/`).

Changes made for the release of 30 November 2026 are listed in `../RELEASE_NOTES.md` (in the document itself: the sentence on the licence of the new prose in the licence notice; 381 pages before and after); those of version 2 in `../RELEASE_NOTES_V2.md`.

The companion edition, the reader's edition of grh-lean: declaration by declaration, which reads every declaration, including the library, is in `../long-edition/`.
