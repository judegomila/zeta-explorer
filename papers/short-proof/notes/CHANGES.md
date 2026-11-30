# Changes

## 2026-11-26: corrections after the second check

Source: `notes/recheck-a.md`, `notes/recheck-b.md`, `notes/recheck-inputs.md`, `notes/recheck-front.md`. Each correction was applied after the Lean declaration it concerns was reopened in `grh-lean/grh/src` (read only; nothing run from it; line counts by a Python script kept outside it, `python3 -I`). No listed correction was declined. `recheck-b.md` lists none.

### tex/p01.tex
- Table 1.1 (`tab:p1-zeros`), row `analyticAt_logDerivMean_of_one_le_re`: "used in" now names `ofReal_re_logDerivMean_one` (`PrimeError.lean:342`) and `isPolar_primeRemainder` (:433). `notes/p01.md`, item 2 of its change list, corrected accordingly.
- Caption of Table `tab:p1-cancel`: the last two rows (`jetSize_sub_mainPrimeSum_le`, `mul_jetSize_sub_mainPrimeSum_sub_le`, both in `New/UpperBound/Size/ArchimedeanSize.lean`) concern the archimedean size of the composite lift and Theorem A(a), not Theorem C (recheck-front F1).

### tex/p03.tex
- Proof of Theorem 3.52 (optional precision of recheck-a): the entry of `B = latticeLift` vanishes because it has the entry of `neighbourLift` as a factor (`mul_eq_zero_of_left` in `conjTranspose_latticeLift_mulVec_mem`).

### tex/inputs.tex
- Input `CMLattice.chowla_selberg`: hypothesis added, `d` prime with `d mod 8 = 7` (`variable {d : ℕ} [PrimeSevenModEight d]`, `ChowlaSelberg.lean:253`).
- Input `vacuumSum_eq_L_div_eulerProd`: first argument `Unit` shown and explained.
- Subsection on p-adic Hodge theory: open image of `toGp` stated as part of the class `OverGp` (field `isOpen_range`); the docstring remark removed.
- Definition `GaloisRep.Attached`, item (1): "a group with a topology" (`[Group H] [TopologicalSpace H]`).
- Remark after `GaloisRep.sphericalCompat_std`: `IsGoodAt` given as the Lean conjunction (`LocalConditions.lean:85`), outside the not-read mark; "dense set" attributed to the glossary of the guide; omission in the guide quotation marked.
- Remark after `exists_length_shaOdd_le`: the quotation is attributed to the head note of `Lib/Cyclotomic/OddSha.lean` and given in its words.
- Input `artinMap_surjective`: stated for a group `Γ` with a topology, `MulSemiringAction Γ Ω`, `IsProGalois Γ K Ω`; the Galois group named as a special case.
- Sources of the Tauberian input and the zero-free region: Section 6.2 for the first, Chapter 11 for the second.
- First paragraph and table introduction: the two measures of length (285,088 lines; 177,492 neither blank nor comment) and the sum of the folder figures (284,994, with `Base` and `Speed` 285,088).
- Table of folders: `AreMatched`, `IsTraceNondeg` moved to `Lib/General`; `Exchange.IsTameFor` to `Lib/ClassField`; `selmerModule`, `shaOdd` to `Lib/GaloisRep`; `KummerChart` kept under `Lib/PadicHodge` only; `DescentPair` removed (defined in `New/UpperBound/Objects/AuxiliaryPair`, not in `Lib`). Row `Lib/Cyclotomic`: quotation replaced by the words of the head note. Row Cohomology: "Half of the holomorphic Lefschetz (Woods Hole) formula" quoted from the index. Row `Lib/CM`: no overview theorem is named by the guide. Rows `Lib/General`, `Lib/Weil`: marked as summaries of the table, not of the guide.

### tex/front.tex, tex/main.tex
- I1: title changed to "The Lean development grh-lean (readable edition): a reader's edition of the argument" (also `pdftitle`).
- I2: abstract and leitfaden table: `src/New` has 306 files and 191,998 lines; 308 and 192,036 include `Statements.lean` and `Main.lean`.
- I3, G4: the reflection input is used by `zeros_on_line` only; `zeta_zeros_on_line` uses Mathlib's `completedRiemannZeta_one_sub` and `Gammaℝ_eq_zero_iff` and the case `N = 1`, `χ = 1`.
- I4: `c_q` given by the formula of `logDerivMean`, with the term `-1` and the entire functions.
- I5: weights `1 - χ_K(n)` on prime powers with `χ_K(n) ≠ 1`.
- I6: the transform is written out (`∫ R(e^v) e^{(1-s)v} dv`); meromorphic on the plane, poles described for `re s > 0`.
- G1: Legendre symbol; relation to `Q(√-d)` for `d ≡ 3 mod 4`.
- G2: convention of `placeOfInt` for `ν` not prime to `q_1`. G3: formula of `bigOmega`.
- I7: description of Theorem A(a) as a spanning statement.
- F1: third cancellation attributed to the size bound of Theorem A(a); the cancellation of `c_1` against the period added.
- I8: the two bounds at `x_1` and the factor `log b`.
- I9: `IsSpread` described by its definition; the second moment named as the hypothesis of `isSpread_of_second_moment`.
- G5: both forms of the height bound of one lift.
- G6: library and expounded files in both measures (lines; lines neither blank nor comment: 177,492 and 122,410).
- G7 and status section: 541 of 551 numbered environments examined; the two imprecisions of part 7 outside the 36 defects; numbers of both checks.
- G8: licence notice says which files the Apache notice refers to and that no separate licence is declared for the new text.

### Numbers of the two checks
- First check: 541 statements (759 declarations); 525 faithful, 14 imprecise, 2 false; 20 proof steps missing or incorrect; 36 defects, all corrected.
- Second check: 292 items; 274 agree, 16 imprecise, 2 false or lacking a hypothesis. By pass: corrected passages of parts 1 to 5, 27 (26 agree, 1 imprecise); controls of parts 1 to 5, 74 (all agree); corrected passages of parts 6 to 10, 28 (all agree); controls of parts 6 to 10, 61 (all agree); inputs, 29 (22, 6, 1); front matter, 73 (63, 9, 1), with 8 further unclear points.
- Not rechecked: the corrections of this entry; 390 statements found faithful in the first check and outside the control sample; proof outlines other than the corrected ones.

### Build
`latexmk -pdf main.tex` in a temporary directory outside the repository: 381 pages (front matter 14, was 12; other parts unchanged), 798 index entries, no undefined reference, no multiply defined label. Output copied to `Short_Proof_Readers_Edition.pdf`; the temporary directory was removed. `README.md` updated (title, page counts, second check, limits).
