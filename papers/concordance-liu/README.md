# Concordance: B. Liu's written proof, grh-lean, and the reader's edition of grh-lean: the argument

> **Status (2 December 2026).** A table of correspondences between three texts, not a review. It is a reading aid
> produced by machine comparison and checked row by row as described below. It certifies nothing about any of the
> three texts: no proof was verified, and "agree" says only that two written statements have the same hypotheses,
> conclusion and constants as far as they were compared. None of the three texts is refereed. The paper is an
> unrefereed preprint; `grh-lean` has passed machine checks and, by its README, no mathematician has read it
> through; the reader's edition was produced by machine reading and no person has checked it. This document does
> not state that the Riemann Hypothesis is proved. It was prepared by an AI system (Claude, Anthropic) under the
> author's direction; no person has checked it.

Author: Jude Gomila. The author is not an author of the paper compared here or of `grh-lean`.

## What is here

| file | what |
|---|---|
| `Concordance_Liu_Lean_Readers_Edition.pdf` | the document, 9 pages (A4, landscape): what it is, the three texts, how the table was made and checked, limits, and the table of 66 rows |
| `concordance.tsv` | the same 66 rows, tab-separated, UTF-8: `row`, `liu_statement`, `liu_page`, `lean_declaration`, `lean_file_line`, `short_edition_statement`, `comparison`, `note` |
| `tex/main.tex`, `tex/rows.tex`, `tex/make_rows.py` | LaTeX source; `rows.tex` is written from `concordance.tsv` by `make_rows.py` |

## The three texts

- **The paper.** Baiying Liu, *On a complete written proof of the Riemann Hypothesis*, arXiv:2611.38136v1
  [math.NT], 27 November 2026, 603 pages, <https://arxiv.org/abs/2611.38136v1>. Statement and page numbers are
  those of this version (printed page numbers equal PDF page numbers). Since 1 December 2026 the current version
  of the same arXiv identifier (version 2, 698 pages) is the author's companion text *On a complete written proof
  of the Generalized Riemann Hypothesis for Dirichlet L-Functions*; the numbers in the table do not refer to it,
  and it was not read.
- **The Lean development.** `grh-lean` (L. Sernau and colleagues at Anthropic, with Claude; after L. Alpöge),
  <https://github.com/lsernau/grh-lean>, commit `72fead10`, readable edition (folder `grh`). File paths are
  relative to `grh/src`; the number after the colon is the line of the declaration. Names are given in full, with
  the namespace `New`.
- **The argument edition** ("Reader's edition of grh-lean: the argument"; formerly called the short edition, and still so called in the PDF of this concordance, on the title page of the edition and in the column name `short_edition_statement` of the table). [`../short-proof/`](../short-proof/README.md), version 2 (1 December 2026) as
  rebuilt on 2 December 2026, 386 pages. Statement numbers are those of
  `../short-proof/Short_Proof_Readers_Edition.pdf`; the numbers of version 1 were not checked and may differ. The
  reader's edition prints Lean names without the prefix `New`.

## What a row says

For one statement or passage of the paper: its number and page; the matching declaration of `grh-lean` (name,
file, line); the number of the matching statement of the argument edition; and the comparison of the
paper's statement with the Lean statement, in one of five classes:

| class | meaning | rows |
|---|---|--:|
| agree | read side by side; same hypotheses, conclusion and constants | 20 |
| agree with a stated difference | the same, except for the difference written in the row | 21 |
| agree in content only | matched by subject; the forms differ and the statements were not compared clause by clause | 16 |
| differ | a constant or the form of the statement differs, as written in the row | 7 |
| not compared | the row records the pairing only | 2 |
| all | | 66 |

Differences are written as "Liu: ...; Lean: ...". In every row the reader's edition states what the Lean
declaration states, so its column carries a statement number only. Formulas are in plain text (`x^99`, `<=`, `!=`).

## How it was made and checked

A first table of 67 rows was produced on 1 December 2026 by machine reading of the paper beside the Lean files
and the reader's edition (39 rows marked agree, 6 with a stated difference, 8 in content only, 10 differ, 4 not
compared). On 2 December 2026 every row was checked again against the three texts:

- **Paper.** The statement number and page of each row were checked against the text of the PDF page by program
  (the label must occur on the cited page), and the statement was read on that page. Where the extracted text of
  a formula was unclear the page was rendered as an image and read (pages 32, 70, 182, 341 and 534); the other
  pages were read in the text layer of the PDF only.
- **Lean.** Each declaration was located in the cited file by program (the declaration with that full name must
  begin at the cited line), and its statement and docstring were read beside the statement of the paper. Nothing
  of the Lean development was compiled or run.
- **Reader's edition.** The number of each statement was taken from the label that the tagged Lean name receives
  when the edition is built, and the heading with that number was confirmed in the text of the built PDF.

Result: 66 rows. One row was dropped (Proposition D.1 of the paper: no single Lean declaration was identified for
it). In the other 66 rows the check changed the Lean declarations cited in 10 rows, the statement numbers of the
reader's edition in 22 rows, the pages cited in 15 rows and the class of the comparison in 24 rows; the wording
of every comparison was rewritten.

## Limits

- 190 of the 603 pages of the paper were read in full. Of its 77 numbered statements (1 theorem, 39 propositions,
  37 lemmas), 52 occur in the table; 54 rows concern numbered statements and 12 rows concern passages without a
  number (identified by section and page). The 25 numbered statements without a row are Lemmas 6.1, 7.5, 7.6, 7.9,
  10.1, 10.2, 12.2, 13.1, 14.2, 14.3, 15.1, 17.1, 17.2, 17.3, 18.2, 31.1, 35.1, 37.1, 40.1, 41.1, A.1, B.1 and
  Propositions 18.1, D.1, E.1. Most of the argument of the paper is in running text without numbered statements
  and is not covered.
- Statements were compared, not proofs. Where a row mentions a proof, it reports a sentence or a formula that
  occurs in it.
- The notations of the three texts differ. Quantities are identified by their defining formulas where these were
  read; a symbol whose definition was not traced is quoted as printed.
- The companion text on Dirichlet L-functions was not read.
- The table was made and checked by an AI system; no person has checked it.

## Build

From `tex/`: `python3 make_rows.py`, then
`latexmk -pdf -jobname=Concordance_Liu_Lean_Readers_Edition main.tex` (pdfLaTeX); copy the PDF to this folder.

## How to cite the paper

B. Liu, *On a complete written proof of the Riemann Hypothesis*, arXiv:2611.38136v1 [math.NT], 27 November 2026,
603 pages. <https://arxiv.org/abs/2611.38136v1>. Unrefereed preprint.

```
@misc{Liu2026WrittenRH,
  author        = {Liu, Baiying},
  title         = {On a complete written proof of the {R}iemann {H}ypothesis},
  year          = {2026},
  month         = nov,
  eprint        = {2611.38136v1},
  archivePrefix = {arXiv},
  primaryClass  = {math.NT},
  note          = {Version 1, 27 November 2026, 603 pages. Unrefereed preprint},
  url           = {https://arxiv.org/abs/2611.38136v1}
}
```

## Licence

The text and the table: CC BY 4.0, by this repository's policy for `papers/` (`LICENSES.md` at the root).
Statements of the paper are identified by number and page and by short quotations of formulas, as needed for
identification; the paper is the work of its author and is not reproduced here. Lean names and file names are
from `grh-lean`, Copyright 2026 Anthropic, PBC, Apache License, Version 2.0.
