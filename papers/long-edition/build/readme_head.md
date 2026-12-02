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
