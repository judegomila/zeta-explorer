# Reader's edition of grh-lean: declaration by declaration (sample-checked; quotations program-checked)

Formerly called the long edition; the PDFs of version 2 still carry the earlier wording on their title pages; the names change at the next version. Short label: declaration-by-declaration edition. The earlier name caused confusion with "the short Lean proof", which is `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge) and is not the author's work; `grh-lean` describes itself as "A short Lean 4 proof of the Generalized Riemann Hypothesis". The directory name `long-edition/` and the file names are unchanged, so that existing links keep working.

> **Status (1 December 2026, version 2).** A SAMPLE-CHECKED edition whose quotations are PROGRAM-CHECKED. The
> text was produced by machine reading of the Lean source. Independent checkers compared 3,911 of the 23,841
> statements with the Lean text: 3,866 faithful, 38 imprecise, 0 false, 7 uncertain. The other 19,930 statements
> were not individually checked by anyone but their reader. For all 23,841 entries a program compared the quoted
> Lean statement and the reference (file, line, name, kind) with the source: 23,124 exact, 553 exact after
> normalisation, 164 truncated with a mark, 0 otherwise; this checks quotations, not prose. The edition adds no
> verification beyond these comparisons and does not state in its own voice that the Riemann Hypothesis, or any
> statement about zeros of L-functions, is proved. Not prepared, reviewed or endorsed by the authors of
> `grh-lean`. Not refereed.

Author: Jude Gomila. A reader's edition prepared by the author, by machine reading with Claude (Anthropic), from
the Lean development `grh-lean` (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge). The author
of this edition is not an author of the Lean development.

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

## Where the files are

In this folder: this file, `INVENTORY.md`, `inventory.json`, `FIXES.md`, `FIXES_V2.md`, `INDEX.tsv`, volume 0
(front matter) and volume 11 (errata and index), `quotecheck/`, `method/`, `build/`, `tools/`, the order files
and `third-party/`.

Version 2, as assets of the GitHub release `papers-2026-12-01-v2`
(<https://github.com/judegomila/zeta-explorer/releases/tag/papers-2026-12-01-v2>): all twelve PDF volumes and
`long-edition-units.tar.gz` (the folder `units/`, which is the text of record), with `SHA256SUMS.txt`.

Version 1 remains available, unchanged, as the assets of the release `papers-2026-11-30`
(<https://github.com/judegomila/zeta-explorer/releases/tag/papers-2026-11-30>): its twelve volumes (7,589 pages)
and its unit files.

## Version 2 (1 December 2026): changes since version 1

- Quotation check. A program (`quotecheck/quotecheck.py`; report `quotecheck/QUOTECHECK.md`) compared the quoted
  Lean statement, file, line, name and kind of every one of the 23,841 entries with the Lean files at commit
  `72fead10`. On the unit files of version 1: 23,095 exact, 546 exact after normalisation, 164 truncated with a
  mark, 16 truncated without a mark, 5 differing, 15 with a heading name that is not the declared name, 0 file
  not found. The 37 flagged entries (the 36 of the last classes and one mark with a wrong line range) were read
  against the Lean files and corrected (`FIXES_V2.md`: 22 quotations, 15 heading names, in 20 unit files of
  volumes 1, 2, 3, 5, 6, 7, 9, 10); the name rule of `tools/measure.py` was corrected in the same step and the
  coverage gate passes for all 143 units. On the unit files of version 2: 23,124 exact, 553 exact after
  normalisation, 164 truncated with a mark, and none in the other classes. The check covers quotations and
  references; it does not check the prose.
- Title. "complete reader's edition, every declaration in prose" is replaced by "reader's edition of every
  declaration (sample-checked; quotations program-checked)" on the title page of every volume: every declaration
  has an entry (coverage), a sample was independently checked, the quotations of all entries were checked by
  program.
- Author named on the title page of every volume and in the PDF metadata, with the line on how the text was
  prepared.
- Volume 0: new sections "Version 2: changes since version 1", "Verification record" (the paragraph above),
  "Edition note" (the constants and names of the readable and compact editions of `grh-lean` differ; this edition
  follows the readable edition) and "Related expositions" (two groups: available before the first release of
  30 November 2026, with the date each first appeared; came to our attention after; no evaluation, no claim of
  priority).
- All twelve volumes were rebuilt with `build/build.sh`. No prose statement, proof sketch or mark of any entry
  was changed. Left as they are: reader remarks in nine units that say the heading "keeps the list's name" (listed
  in `FIXES_V2.md`), and the version-1 names in three check files and the errata lines derived from them.

Correction (2 December 2026), in the repository files only (`build/v2/related.tex`, `build/tex/vol00.tex`,
`Long_Edition_Vol00_Front.pdf`): the list of related expositions in volume 0 named Baiying Liu in group (b),
without a title and under the address of the companion text. The entry is now in group (a): Baiying Liu, *On a
complete written proof of the Riemann Hypothesis*, 603 pages, arXiv:2611.38136v1 (27 November 2026); it follows
the readable edition of `grh-lean` and treats the zeta function; its companion on Dirichlet L-functions
(698 pages) was first posted at `hexagonmath.org/2611.01218` and has been version 2 of the same arXiv identifier
since 1 December 2026. Volume 0 was rebuilt from `build/tex/vol00.tex` (61 pages, as before). The release assets
of version 2 (tag `papers-2026-12-01-v2`), volume 0 among them, were not changed and carry the earlier list; the
other eleven volumes do not contain the list.

Relative to the other expositions: this is a statement-level reference text on the readable edition, produced by
machine reading with the stated checks, without motivation, examples or figures, and with no human check.

The rest of this file is written by the build (`build/finish.py`). Paths in it are relative to the full folder,
that is, with `units/` unpacked here and the volumes placed here.

Title of the volumes: "grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions, after Alpöge: reader's edition of every declaration (sample-checked; quotations program-checked)", version 2, dated 1 December 2026 (version 1: 29 November 2026; its title read "complete reader's edition, every declaration in prose"). Author: Jude Gomila; reader's edition prepared by the author, by machine reading with Claude, from the Lean development grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge). This file is generated by `build/finish.py`.

The document is a reading, declaration by declaration, of the readable edition of the Lean 4 development `lsernau/grh-lean` (folder `grh`), commit `72fead102f663d5c7a407964a13dc0cf9d977207`: for each declaration its Lean name, file and line, kind, the statement in mathematical prose, the quoted Lean statement, a proof sketch and a mark READ or INFERRED. It is a reference text beside the 386-page reader's edition in `../short-proof/` (381 pages in its version 1), which is an exposition of the argument only.

Status. The text was produced by machine reading, with an independent sample check per unit and, in version 2, a program check of the quotations and references of all entries (`quotecheck/QUOTECHECK.md`; it checks quotations, not prose). The authors of the Lean development state that it has passed machine checks only and that no mathematician has read it through. An independent offline build of commit 72fead10 on 26 November 2026 completed with only the axioms `propext`, `Classical.choice`, `Quot.sound`; nothing was compiled or run for this document. The document adds no verification beyond comparison of statements with the Lean text, and does not state in its own voice that the Riemann Hypothesis or any statement about zeros of L-functions is proved.

## Contents of this folder

| path | what |
|---|---|
| `Long_Edition_Vol00_Front.pdf` | Volume 0 (61 pages, 0.4 MB). Front matter: what the document is and is not, reading guide, tables of units and files, glossary, licence and attribution |
| `Long_Edition_Vol01_Argument_Topics_1-4.pdf` | Volume 1 (844 pages, 4.5 MB). The argument: topic 1, Statements and final theorems; topic 2, The theorem and its reduction; topic 3, Derivatives of theta functions; topic 4, Upper bound: a composite lift (G001 to G018; 18 units, 3,025 declarations) |
| `Long_Edition_Vol02_Argument_Topic_5.pdf` | Volume 2 (862 pages, 4.8 MB). The argument: topic 5, Spanning: a second moment (G019 to G034; 16 units, 2,800 declarations) |
| `Long_Edition_Vol03_Argument_Topics_6-7.pdf` | Volume 3 (587 pages, 3.4 MB). The argument: topic 6, Lower bound: the determinant; topic 7, Lower bound: one lift (G035 to G045; 11 units, 1,666 declarations) |
| `Long_Edition_Vol04_Argument_Topics_8-9.pdf` | Volume 4 (572 pages, 3.4 MB). The argument: topic 8, Lower bound: congruences; topic 9, Supplement (G046 to G057; 12 units, 1,699 declarations) |
| `Long_Edition_Vol05_Library_Theories_1-5.pdf` | Volume 5 (807 pages, 4.6 MB). The library: theory 1, Cyclotomic: Cyclotomic fields; theory 2, Analytic: Analytic number theory; theory 3, GaloisRep: Galois representations; theory 4, PadicHodge: p-adic Hodge theory; theory 5, PadicComparison: p-adic comparison theorems (G086 to G115; 17 units, 2,464 declarations) |
| `Long_Edition_Vol06_Library_Theories_6-7.pdf` | Volume 6 (748 pages, 4.3 MB). The library: theory 6, Cohomology: Cohomology of schemes; theory 7, Shimura: Moduli of abelian varieties (G080 to G129; 14 units, 2,235 declarations) |
| `Long_Edition_Vol07_Library_Theories_8-9.pdf` | Volume 7 (549 pages, 3.1 MB). The library: theory 8, ClassField: Class field theory and Galois cohomology; theory 9, SiegelWeil: Siegel–Weil and Rallis formulas (G073 to G133; 11 units, 1,769 declarations) |
| `Long_Edition_Vol08_Library_Theory_10.pdf` | Volume 8 (526 pages, 2.9 MB). The library: theory 10, Weil: The Weil representation and theta lifts (G134 to G143; 10 units, 1,916 declarations) |
| `Long_Edition_Vol09_Library_Theories_11-12.pdf` | Volume 9 (824 pages, 4.4 MB). The library: theory 11, Adelic: Adeles, unitary groups and automorphic forms; theory 12, DiscreteSeries: Discrete series of U(p,q) (G059 to G093; 16 units, 3,058 declarations) |
| `Long_Edition_Vol10_Library_Theories_13-17.pdf` | Volume 10 (870 pages, 4.6 MB). The library: theory 13, CM: Complex multiplication; theory 14, GLn: Polynomial representations of GL(n); theory 15, LocalGL: GL(n) over finite and local fields; theory 16, General: General lemmas; theory 17, Base settings (G070 to G058; 18 units, 3,209 declarations) |
| `Long_Edition_Vol11_Errata_Index.pdf` | Volume 11 (343 pages, 1.5 MB). Errata and imprecisions, open points, docstring differences, index of declarations |
| `INDEX.tsv` | One line per declaration (23,841): name, full name, kind, file, line, unit, entry, mark, volume, page. Sorted by name. |
| `INVENTORY.md`, `inventory.json` | Inventory per unit: declarations in `meta.json`, in the Lean files (fresh count) and in the unit file; coverage gate; prose lines; READ/INFERRED; docstring differences; open points; the checker's counts; flags; the list of items classed imprecise or uncertain. |
| `FIXES.md` | The 28 corrections applied to the copies in `units/` (old and new text, and the test against the Lean file). |
| `FIXES_V2.md` | The 37 corrections of version 2 (22 quoted Lean statements, 15 heading names), found by the quotation check. |
| `quotecheck/` | The program check of quotations and references: `quotecheck.py`, `control.py`, the report `QUOTECHECK.md`, the totals before and after the corrections (`summary_v1.json`, `summary.json`, `TABLES_v1.md`, `TABLES.md`) and the patches (`fixes_v2.json`). |
| `units/` | The text of record: `GNNN.md` (unit reading), `GNNN.meta.json`, `GNNN.check.md` (independent check; `G065.check2.md` is the second check of G065 after its repair). The `.md` files equal the files of the reading except for the corrections of `FIXES.md` and `FIXES_V2.md`. |
| `method/` | `GLOSSARY.md` (also printed in volume 0), `READER_INSTRUCTIONS_GRH.md`, `CHECKER_INSTRUCTIONS_GRH.md`, `SCOPE.md`. |
| `order_new.json`, `order_lib.json`, `units.json` | Order of the units (9 topics of the argument, 17 theories of the library) and the files of each unit. |
| `tools/` | `coverage.py` and `measure.py` of the reading (coverage gate; text-only parser of declarations). |
| `build/` | The build: `build.sh` (all steps), `apply_fixes.py`, `inventory.py`, `fontcov.py`, `mdtex.py` and `md2tex.py` (unit files to LaTeX), `measure.sh`, `refine.py`, `volumes.py`, `backmatter.py`, `front.py`, `finish.py`, `tex/preamble.tex`; generated: `tex/*.tex`, `plan.json`, `pages.json`, `refine.json`, `fixes.json`, `typeset_notes.json`, `build_report.json`. `build/out/` (LaTeX output, logs, sample page images) is in `.gitignore`. |
| `third-party/grh-lean/` | `LICENSE`, `NOTICE`, `ATTRIBUTION.md` of the Lean development. |

Total size of the full folder without `build/out/`: 119 MB. In the repository are the files named at the head of this file; `units/`, the generated LaTeX of the units (`build/tex/units/`, written by `build/md2tex.py` from `units/`) and volumes 1 to 10 are listed in `.gitignore`.

## Numbers

| | units | Lean files | Lean lines | declarations | READ | INFERRED | docstring differences | open points | sampled by the checker | faithful | imprecise | false | uncertain |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| argument (src/New, Statements, Main) | 57 | 308 | 192,036 | 9,190 | 9,028 | 162 | 288 | 191 | 1,487 | 1,473 | 13 | 0 | 1 |
| library (src/Lib) | 86 | 495 | 285,088 | 14,651 | 14,397 | 254 | 390 | 344 | 2,424 | 2,393 | 25 | 0 | 6 |
| all | 143 | 803 | 477,124 | 23,841 | 23,425 | 416 | 678 | 535 | 3,911 | 3,866 | 38 | 0 | 7 |

Quotation check (program; all 23,841 entries; quotations and references, not prose): version 1: 23,095 exact, 546 exact after normalisation, 164 truncated with a mark, 16 truncated without a mark, 5 differing, 15 with a heading name that is not the declared name, 0 file not found; version 2, after the 37 corrections: 23,124 exact, 553 exact after normalisation, 164 truncated with a mark, 0 in each other class.

Pages: 7,593 in 12 volumes (vol. 0: 61, vol. 1: 844, vol. 2: 862, vol. 3: 587, vol. 4: 572, vol. 5: 807, vol. 6: 748, vol. 7: 549, vol. 8: 526, vol. 9: 824, vol. 10: 870, vol. 11: 343). Declarations typeset in volumes 1 to 10: 23,841. Index of volume 11: 23,243 named declarations; `INDEX.tsv`: 23,841 lines.

## How it was produced

1. Reading (before this folder was made). The 803 Lean files were divided into 143 units; each was read by one reader into `GNNN.md` under `method/READER_INSTRUCTIONS_GRH.md`; `tools/coverage.py` tests that every declaration of the unit's files is listed once (gate); an independent checker compared a sample of each unit with the Lean text (`GNNN.check.md`).
2. Inventory (`build/inventory.py`). Per unit the counts are taken from `meta.json`, from the unit file and from a fresh run of the gate against the Lean files; the checker's counts are parsed from the check files. All 143 gates pass; the three counts of declarations agree for every unit (23,841 in total). No final check reports a false statement. One flag: G065 failed its first check, was repaired by its reader and passed a second check on a larger sample.
3. Corrections (`build/apply_fixes.py`). Of the 45 sampled entries classed imprecise (38) or uncertain (7), 26 were corrected in the copies in `units/` (28 changes): quotes of Lean statements that had been cut at an inner `:=` or had lost comment lines were restored from the Lean file, and single phrases were changed as the checker asked. Each change is tested by the script against the Lean file. The other 19 items are unchanged and are listed, with all 45, in the errata of volume 11. The unit files of the reading were not edited.
4. Typesetting (`build/build.sh`). No pandoc is installed on the machine; `build/mdtex.py` converts the subset of Markdown used by the units to LaTeX. Engine XeLaTeX (TeX Live 2026). Fonts: Latin Modern for prose (as in the argument edition), New Computer Modern Math for mathematics, JuliaMono for Lean text; single symbols that the prose font lacks are taken from New Computer Modern Math, STIX Two Math or JuliaMono; the converter assigns each character to a font that has it, from the coverage tables read with `fc-query` (`build/fontcov.py`). Lean blocks are set line by line at 7.6 pt (100 columns fit the measure); a longer line is continued with a hanging indent. Display formulas wider than the measure are scaled down. A measuring pass over all units finds paragraphs with overfull lines; `build/refine.py` gives those paragraphs more break points (and, at the last level, scales a formula that cannot be broken) and the pass is repeated. Volumes are planned from the measured pages (at most about 875 pages of units per volume, cut at topic or theory boundaries). Each PDF has bookmarks for topic or theory, unit, section of the unit and file.
3a. Quotation check and corrections of version 2 (`quotecheck/quotecheck.py`, 30 November 2026). A program compared the quoted Lean statement, file, line, name and kind of every entry with the Lean files; the 37 entries it flagged were read against the Lean files and corrected in `units/` (`FIXES_V2.md`), and the name rule of `tools/measure.py` was corrected so that the coverage gate reads the declared names. After the corrections no entry is flagged.
5. The final volume and `INDEX.tsv` (`build/backmatter.py`) take the page of every declaration from files written by LaTeX at shipout; volume 0 (`build/front.py`) takes its numbers from the inventory and the built volumes.

## Checks on the build (`build/finish.py`, `build/build_report.json`)

- Every unit is typeset exactly once: True (143 units). Every declaration is typeset exactly once and the set equals the entries of the unit files: True. Declarations in the volumes: 23,841; inventory: 23,841.
- LaTeX errors in the final logs: 0. Missing-glyph warnings (`\tracinglostchars`): 0. Overfull lines over 1 pt: 1, the largest 5.4 pt (the side margins are 68 pt, so nothing leaves the page). Largest volume: 870 pages. The logs also contain 62 messages `ignored: Infinite glue shrinkage found in box being split`, raised when `longtable` measures the first rows of a table near the foot of a page; pages with such tables were looked at and are set correctly.
- Display formulas wider than the measure and reduced to it: 214; inline formulas that could not be broken and were reduced: 1. The strongest reduction is to about 41 per cent of the natural size (text of about 5 pt; legible when enlarged on screen, small in print).
- Text layer (searching and copying): for 300 declarations drawn at random from `INDEX.tsv`, the text of the page named in the index was extracted with `pdftotext`; the name and the entry number were found on 300 of them. No letter of the tested pages is mapped to a code point of another script (an earlier build with New Computer Modern as text font mapped n, u, h, o to Armenian letters; the text font was changed to Latin Modern for that reason).
- Bookmarks per volume: 0: 32, 1: 265, 2: 237, 3: 159, 4: 173, 5: 247, 6: 202, 7: 171, 8: 151, 9: 242, 10: 280, 11: 42.
- 30 pages drawn at random over all volumes (seed 72: 1:47, 1:161, 1:541, 2:152, 2:270, 2:621, 3:52, 3:138, 4:161, 4:455, 4:464, 5:141, 5:187, 5:804, 6:724, 7:389, 7:424, 8:48, 8:161, 9:60, 9:113, 9:140, 9:170, 9:203, 9:324, 9:493, 9:503, 10:28, 10:236, 10:248) were rendered to images (`build/out/sample/`) and looked at; see the note below.
- Defects of the unit text met in typesetting (14 places: control characters where a backslash escape was lost, `$` signs whose formula was lost) are printed as described in volume 11, section 3 of the errata, and listed in `build/typeset_notes.json`. The unit files keep them.

Note on the page sample of version 1 (29 November 2026, final build of version 1; the page numbers of that sample were those of version 1). The 30 sampled pages fell in volumes 1 to 10: one title page and 29 pages of units (entries with Lean statements of up to 25 lines, Notation and import lists, a self-check table, a reader's log, display formulas). On all 30 the Lean blocks are complete and readable, no line or formula runs past the text block, and no symbol is replaced by an empty box. Besides the sample, the contents and first unit of volume 1, pages of the reading guide, the table of files and the licence text in volume 0, and pages of the errata and of the index in volume 11 were looked at. Cosmetic points seen and left: lines with wide word spacing where a long Lean name or formula that cannot be broken follows; display formulas reduced to the page width are small (none fell in this sample; one was seen in the sample of an earlier build).

Note on the rebuild of version 2 (30 November 2026). The same 30 positions were drawn (the list above, with the page numbers of version 2) and rendered. Looked at for version 2: three of the 30 (3:138, 5:804, 9:324), the title pages of volumes 0 and 6, pages 7 and 8 of volume 0 (edition note, related expositions) and page 1:436 (entry 2 of unit G011, one of the corrected quotations). On these the Lean blocks are complete and readable, no line runs past the text block, and no symbol is replaced by an empty box. The other 27 pages of the sample were rendered and not looked at. A first build of version 2 had a running head that was too long (overfull lines of up to 33 pt in the page heads of ten volumes); the head was shortened and all volumes were built again, after which the logs show the same single overfull line as in version 1.

## Limits

- The quotation check of version 2 covers quotations and references only. It does not check that the prose statement of an entry says what the quoted Lean says, and it checks nothing about proof sketches, notation sections or glosses.
- The independent check is a sample: 3,911 of 23,841 entries (16.4 per cent). The other 19,930 entries were compared with the Lean text only by their reader. In the sample, 45 entries (1.2 per cent) were not faithful as first written.
- Mathlib was not opened (its source is not in the clone). Glosses of Mathlib notions are the readers' recollection.
- 416 entries are marked INFERRED: part of the statement was not read from text (a Mathlib definition, an instance or an implicit argument fixed by elaboration).
- Proof sketches follow the Lean proofs by naming steps and lemmas; they were checked only as far as the checker's sample (the lemmas named occur in the proof).
- 19 items of the check are open (not corrected): see the errata.
- Nothing here assesses whether the argument is correct, whether the library's definitions are the standard ones, or how the development relates to the Lean proof it rewrites.
- The conversion to LaTeX is by a script written for this build; the unit files in `units/` are the text of record.

## Rebuild

Unpack `long-edition-units.tar.gz` (asset of the release of version 2) here first, so that `units/` exists. `build/build.sh` (all steps; its first step `apply_fixes.py` needs the unit files of the reading before the corrections of `FIXES.md`, which are not released, and is skipped when the environment variable `GRH_READING` is not set: the released `units/` already contain the corrections of `FIXES.md` and `FIXES_V2.md`; the Lean clone at the path in `build/common.py` (environment variable `GRH_SRC`) read-only, TeX Live with XeLaTeX, `fc-query`, `pdfinfo`, `pdftoppm`). `build/build.sh volumes` repeats only the LaTeX runs and the later steps. Nothing of the Lean clone is executed; `lake` and `lean` are not used.

## Source and licence

Source: `https://github.com/lsernau/grh-lean`, folder `grh` (readable edition), commit `72fead10`; Copyright 2026 Anthropic, PBC; Apache License, Version 2.0; a rewriting of Levent Alpöge's Lean proof. The volumes quote the statements of the Lean declarations and are a derived work under that licence; the notice, the statement of changes and the licence text are in volume 0, and `third-party/grh-lean/` holds `LICENSE`, `NOTICE` and `ATTRIBUTION.md`. 

## Licence

The new prose of this document is released under CC BY 4.0, by this repository's policy for `papers/` (`LICENSES.md` at the root). The Lean declarations quoted in it are from `grh-lean`, Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version 2.0, and are reproduced with its `NOTICE` and a statement of changes (printed in volume 0; copies of `LICENSE`, `NOTICE` and `ATTRIBUTION.md` are in `third-party/grh-lean/`). Build scripts (`*.py`, `*.sh`): MIT, by the same policy.
