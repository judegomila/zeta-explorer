# Release notes: version 2 of the four documents, 1 December 2026

This file records what changed between the first release of the folders `nucleus-horizon/`, `geometric-v2/`,
`short-proof/` and `long-edition/` (30 November 2026, tag `papers-2026-11-30`, notes in `RELEASE_NOTES.md`) and
version 2. The first release is not changed: its tag, its release text and its 14 assets stay as they are, and
the files of version 1 remain in the history of this repository at that tag. Version 2 is a new release with
the tag `papers-2026-12-01-v2` and its own assets. The changes were made by an AI system (Claude) at the
author's request; a reviewer checks them before the pull request is merged and the release is published.

## 1. Author

"Jude Gomila" is named as author on the title page and in the PDF metadata (field Author) of every document:

| document | author line as printed | how the text was prepared (kept) |
|---|---|---|
| `nucleus-horizon` (both PDFs) | Jude Gomila (unchanged on the page; the PDF fields Author and Title were empty and are now set) | footnote: prepared by an AI system (Claude, Anthropic) under the author's direction |
| `geometric-v2`, paper | Jude Gomila (unchanged) | title footnote, extended: `grh-lean` is the work of L. Sernau and colleagues at Anthropic, with Claude, after L. Alpöge; the author is not an author of it |
| `geometric-v2`, companion note (new) | Jude Gomila | the same footnote |
| `short-proof` | Jude Gomila (new; version 1 named no author) | "Reader's edition prepared by the author, by machine reading with Claude (Anthropic), from the Lean development grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge). The author of this edition is not an author of the Lean development." |
| `long-edition`, all twelve volumes | Jude Gomila (new; version 1 named no author) | the same line |

In version 1 the PDF field Author of the two reader's editions held the line "Prepared from the Lean development
grh-lean (...)"; that line is now in the field Subject. No e-mail address is given anywhere.

## 2. Verification record

Version 1 used a one-sentence status ("certified as a formal statement and proof by the Lean FRO and the Mathlib
Initiative on 21 November 2026") and, for `grh-lean`, the sentence of its authors ("machine checks only"). That
wording did not say that the joint statement concerns the Riemann Hypothesis statement of Alpöge's release and
not `grh-lean`, and it did not cite the independent checks of `grh-lean` reported since 26 November 2026. The
following paragraph, written from the primary sources (fetched on 30 November 2026), now stands in every
document, in the four READMEs, in `geometric-v2/lean/CHECKERS.md`, in the papers section of the top-level README
and in the site manifest (`src/data/papers-release-manifest.js`, constant `PAPERS_VERIFICATION_RECORD`):

> **Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

Points confirmed or corrected against the sources: the joint statement is dated 21 November 2026 and names the
Riemann Hypothesis only; A. V. Sutherland's page on `grh-lean` records `lake comparator --paranoid` on the
readable edition ending at 02:47:54 UTC on 26 November 2026 and `lean4lean` on the readable export ending at
01:49:24 UTC on the same day (page last updated 27 November 2026, 17:27 UTC); M. O. Rubinstein's page on
`grh-lean` concerns the compact edition only (last updated 26 November 2026, 05:36 UTC). Our own checker runs
are dated 30 November 2026, 03:05 to 06:46 UTC.

## 3. Related expositions, edition note

Each document has a section "Related expositions" (appendix C of the twin-ladder paper; unnumbered front-matter
sections of the short edition and of volume 0; Section 1.6 of the nucleus paper; a paragraph of the companion
note). It lists the other public expositions of the two Lean developments in two groups: (a) available before
the first release of 30 November 2026, each with author, title, length, the Lean artefact it follows, address
and the date on which it first appeared (from repository creation and first-commit dates, version histories of
the preprint server, page dates and PDF date fields); (b) texts that came to our attention after the first
release, for which only their existence is recorded. No exposition first dated 30 November or 1 December 2026
was found. One descriptive line each; no evaluation and no claim of priority. Each section says what the present
document is relative to them: a statement-level text on the readable edition, produced by machine reading with
the stated checks, without motivation, examples or figures, and with no human check. The twin-ladder paper and
the companion note say that M. O. Rubinstein's outline proves the same deduction from Theorems A, B, C by hand
(its Sections 9, 10 and 3, version 1.5.7 of 29 November 2026) and that the paper differs in being compiled
against `grh-lean`.

"Edition note" (same places): the readable and the compact edition of `grh-lean` have the same final statements
and different intermediate statements; six examples (main inequality, Theorems A, B, C, one-sided bound,
criterion) were read in both editions at commit `72fead10`; the documents follow the readable edition.

## 4. Titles and versions

| document | version 1 | version 2 |
|---|---|---|
| `short-proof` | "A reader's edition of grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions, after Alpöge", 26 November 2026, 381 pages | "A reader's edition of grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions (after Alpöge): the argument, following the readable edition", version 2, 1 December 2026, 386 pages; a note on the title page says that "short" describes `grh-lean`, not this text and not the compact edition |
| `long-edition` | "...: complete reader's edition, every declaration in prose", 29 November 2026, 7,589 pages | "...: reader's edition of every declaration (sample-checked; quotations program-checked)", version 2, 1 December 2026, 7,593 pages; running head "grh-lean, reader's edition, vol. N" |
| `geometric-v2` | "..., version 2" (version 2 of the reduction), 26 November 2026, revised 30 November 2026, 39 pages | the same title; "release version 2, 1 December 2026" in the date line and the title footnote, 43 pages. "Version 2" in the title counts versions of the reduction, "release version 2" counts public releases |
| `nucleus-horizon` | 29 November 2026, 106 pages | version 2, 1 December 2026, 108 pages |

Each document has a list "Changes since version 1" (twin-ladder paper: Appendix C.1; short edition and volume 0:
section "Version 2: changes since version 1"; nucleus paper: Section 1.6; and the READMEs).

## 5. Companion note (new)

`geometric-v2/Deduction_From_ABC_Standard_Notation.pdf`, 11 pages, source `geometric-v2/deduction/main.tex`:
"The deduction of the zero-free half-plane from Theorems A, B, C of grh-lean, in standard notation". It states
the eight Imports with their Lean names and proves the main inequality, the remainder identity, the one-sided
bound, a criterion of Landau's type and the passage to the zeros, without the twin-ladder vocabulary (a table in
its appendix translates). It was derived from Sections 5 and 6 of the paper and from the Lean files, and adds no
mathematics. Its 14 numbered statements with proofs each name a declaration of `TwinLadder`; 12 are
machine-checked with the printed statement and 2 in a narrower form, stated at the place: Lemma 4.1(i) (Lean has
the inequality for absolute values; `0 <= det M` is not formalised and not used) and Lemma 7.1 (Lean has the
formula for the Mellin transform for Re s > 2 and the growth bound in exponential form; the range
1 < Re s <= 2 is not formalised and not used). One remark and the appendix are not formalised.

## 6. Long edition: quotation check and corrections

A program (`long-edition/quotecheck/quotecheck.py`, with a second, independent control `control.py`; report
`long-edition/quotecheck/QUOTECHECK.md`) compared, for each of the 23,841 entries, the cited file, line, name and
kind and the quoted Lean block with the Lean files at commit `72fead10`.

| | exact | exact after normalisation | truncated, marked | truncated, unmarked | differs | name not found | file not found |
|---|--:|--:|--:|--:|--:|--:|--:|
| version 1 (unit files of the release `papers-2026-11-30`) | 23,095 | 546 | 164 | 16 | 5 | 15 | 0 |
| version 2 | 23,124 | 553 | 164 | 0 | 0 | 0 | 0 |

37 corrections in 20 unit files (`long-edition/FIXES_V2.md`): 22 quotations (13 cut inside the signature at an
inner `:=`, 5 without the token `where`, 3 that entered the body without a mark, 1 mark with a wrong line range)
and 15 heading names. The name rule of `tools/measure.py` was corrected in the same step (function
`written_name`); the coverage gate passes for all 143 units with 23,841 declarations. The check covers
quotations and references; it does not check the prose. For the short edition the same program finds 797 of the
798 tagged Lean names in the cited files; the one other tag names an unnamed instance, as the text says.

All twelve volumes were rebuilt with `long-edition/build/build.sh` (XeLaTeX, one run at a time):

| volume | pages, version 1 | pages, version 2 |
|---|--:|--:|
| 0 | 56 | 61 |
| 1 | 845 | 844 |
| 2 | 862 | 862 |
| 3 | 587 | 587 |
| 4 | 572 | 572 |
| 5 | 807 | 807 |
| 6 | 748 | 748 |
| 7 | 549 | 549 |
| 8 | 526 | 526 |
| 9 | 824 | 824 |
| 10 | 869 | 870 |
| 11 | 344 | 343 |
| all | 7,589 | 7,593 |

Checks of the build (`build/build_report.json`): every unit and every declaration typeset exactly once; 0 LaTeX
errors; 0 missing glyphs; 1 overfull line over 1 pt (5.4 pt, as in version 1); 300 of 300 index entries found on
their page. Changes to the build scripts: `volumes.py` (title, author, date, status sentence, running head, PDF
fields), `front.py` (new sections of volume 0; the quotation check; the "sample-checked" block of the title page
of volume 0, which in version 1 had been inserted into the generated LaTeX by hand and is now written by the
script), `finish.py` (README: head read from `build/readme_head.md`; quotation check; `.gitignore`), `build.sh`
(the step `apply_fixes.py` is skipped when `GRH_READING` is not set). A first build of version 2 had a running
head that was too long; the head was shortened and all volumes were built again.

Left as they are: remarks of the readers in nine units that say the heading "keeps the list's name" (listed in
`FIXES_V2.md`); the version-1 names in three check files (`units/*.check.md`) and in the lines of `INVENTORY.md`,
`FIXES.md` and the errata of volume 11 derived from them; the second name of the alias of unit G081, entry 38,
has no index line of its own.

Release assets of version 2 (tag `papers-2026-12-01-v2`): the twelve PDF volumes, `long-edition-units.tar.gz`
(the folder `units/`, 430 files) and `SHA256SUMS.txt`.

## 7. Sanitation and scan

The rules of `RELEASE_NOTES.md` (sections 4 to 6) were applied to every new or changed file: no local path, no
machine or user name, no network address, no e-mail address, no key or token, no name of a working repository,
no reference to an unreleased document. The quotation-check script takes its paths from the environment
variables `GRH_SRC`, `QC_UNITS`, `QC_SHORT`, `QC_OUT`. Scan after the edits: every changed or new text file with
a pattern search; every rebuilt PDF (the five in the repository folders, volume 0, volume 11, and the ten
volumes that are release assets) by its extracted text (`pdftotext`), its metadata (`pdfinfo -meta`) and its raw
strings; the 430 unit files. Patterns: absolute home and system paths; names of the working repositories, of the
local clone directory and of the machines; IPv4 addresses; e-mail addresses; key and token prefixes; names of
unreleased documents. Result: no match in the new or changed content. Reported by the patterns and not changed:
Lean module names that contain `.Local` (two lines of the volumes and lines of the units); the file names
`proposed_fixes.json` and `PROPOSED_FIXES.md`, which are outputs that the public script writes and that
`.gitignore` lists; and lines of files that version 2 did not touch and that the first release reviewed
(the home-relative directory of the build machine in `geometric-v2/lean/CHECKERS.md`, section 5 of
`RELEASE_NOTES.md`). The only personal name in the released files other than names of cited authors is the
author's.

## 8. What was not done

- No person has checked version 2. The dates of first appearance of the related expositions were taken by
  program and from the pages on 30 November 2026; for M. O. Rubinstein's outline the first public version could
  only be placed between 27 and 28 November 2026.
- Comparator and `lean4lean` have not been run on `TwinLadder`.
- The prose of the long edition was not re-read; the quotation check does not cover it.
- The texts of group (b) of the related expositions were not read.
- The site page that renders the manifest was not changed; the verification record is shown in the entry of the
  twin-ladder reduction and referred to from the other entries.

## 9. Correction of 2 December 2026

The entry for Baiying Liu in the lists of related expositions (section 3) was in group (b) with the address of
the companion text; it is now in group (a) as arXiv:2611.38136v1 (27 November 2026). The release assets of
version 2 carry the earlier list; the correction is in the repository files. Details, the list of rebuilt PDFs
and the concordance added on the same day: `RELEASE_NOTES.md`, section "Corrections".
