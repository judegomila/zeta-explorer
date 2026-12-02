# Geometric form of the crux: summary (2 December 2026)

> Released on 3 December 2026 in `papers/geometric-form/` of this repository; paths are those of that folder.
> Written by an AI system (Claude) under the author's direction; refereed by a second AI pass (`REFEREE.md`), not by
> a person. The manuscript restates the argument and shortens no proof.

Manuscript: `Geometric_Form_Of_The_Argument.pdf` (27 pages; source `tex/main.tex`). Working document, not refereed externally, not formalised. Revised after an internal adversarial check (`REFEREE.md`; section "Referee changes" below). It does not say that the Riemann Hypothesis is proved: grh-lean (commit 72fead10) passed machine checks, and no human referee report has been published.

## What "geometric form of the crux" now means

The argument of grh-lean rests on three theorems and one inequality that combines them. In the manuscript they read as follows, in the language of lattices with a hermitian norm (geometry of numbers).

- **One quantity.** For a space W of target forms, the *certified degree* is the best value of -(c + 2 delta)/2 over bases of W with covolume at most c and index at most delta (grh-lean's `CovolumeLe`, `IndexLe`). Under a descent hypothesis (D), which grh-lean does not state and which is open, it is at most the normalised Arakelov degree of the lattice of integral forms in W, with equality over Q.
- **Theorem A = sections.** The lifts of Poincaré series of short integral forms have squared norm at most exp(H + 2 deg D) and lie, up to a bounded index, in the lattice of integral target forms twisted by a divisor D = sum g_l [l] on Spec Z. This is equivalent to grh-lean's A(a) and A(b) by a change of normalisation (multiplication by the rational number c_B); it carries no further content. D is not explicit (g_l contains an error term obtained by choice) and need not be effective (its coefficient at the level N is <= 0); explicit are the real divisor D_v and the bounds deg D_v - u - b <= deg D <= deg D_v. It gives a lower bound for the certified degree of the span.
- **Theorem B = spanning by few translates, proved from four inputs.** Proved in full here from the statements of grh-lean on the Poincaré map: near-isometry on every subspace, the second moment, the dimension of the target, the codimension of the ramified forms. A consequence of the first three: the orbit of the Poincaré map under the finite group is a tight frame for the target up to a Hilbert-Schmidt error of relative size sqrt(19)/b^2. The frame statement does not by itself imply Theorem B (a rank-one map can have an exactly tight orbit and need as many translates as the dimension of the target); it is not an Import.
- **Theorem C = a bound for certified degrees.** No sub-lattice of nearly full rank has small covolume. Proved in full here from six statements of grh-lean; the proof is the product formula for one Gram determinant, read with one twist for each prime, together with non-vanishing (injectivity of the lifts) and integrality (heights of ratios of determinants). The Arakelov form (under descent) is proved for the whole lattice only, not for sub-lattices.
- **Main inequality.** Two bounds for the certified degree of the same sub-lattice: from below by A and B, from above by C. The main term cancels; by the Import statements it is the height of the same jets of theta functions, bounded from above in A and attained in C, and the finite parts agree prime power by prime power (a one-line identity). What remains is m rem = 2 deg D_v - (Arch - h_main): twice the degree of the divisor of guaranteed vanishing, less its expected value and the column part. The main inequality bounds this vanishing from above.

## What was achieved

- An exact dictionary (heights, covolume, index, twisted lattice) with proofs; over Q, for one twist for each prime and no completion, the exact defect of the product-formula inequality for the lattice of that twist (twice an index plus a discriminant), confirmed in 8 exact cases. grh-lean's inequality takes the index in a smaller lattice and has a further slack, not computed.
- Complete hand proofs of: the product-formula inequality (`covolume_add_index_nonneg`), Theorem C from its determinant inputs, Theorem B from its frame inputs (including the greedy count), the main inequality.
- A sharpness statement for Theorem B: the second moment is within 1 + O(b^-4) of its least possible value. An argument that uses only the near-isometry and a bound for the frame operator with a constant C > 1 cannot give a share above 1/C (proved, with an example). Other methods are not excluded.
- An end-to-end statement: "Imports => no Dirichlet L-function vanishes for Re s > 1/2", in which Theorems B and C are replaced by the lower declarations of grh-lean from which they are proved here and Theorem A is kept in an equivalent normalisation (19 declarations named, about 9 more used implicitly), plus the four Imports and three textbook facts of the earlier twin-ladder paper for the last step (that last step is machine-checked there).
- One correction of an earlier working note: an upper bound for the certified degree does not by itself bound the Arakelov degree (supremum against mean over places); the Arakelov form of Theorem C needs its own proof, given under (D).

## What was not achieved

- No proof of an input of A, B or C is shortened. The three blocks that prove them (180,801 lines, 94.2%) are reached at the level of statements only.
- The main inequality is not an instance of Bost's slope inequality. Under descent it is the degree identity deg E = deg F + h(det phi) for an isomorphism (the product formula on a determinant line); the published slope inequality (maximal slopes, operator norms) applied to the same map is too weak. The relation is an analogy. For abstract twisted lattices the data give no bound for a maximal slope (theorem, two-dimensional example with degree 0 and a line of degree log N); for the target lattice this is open.
- The Arakelov form of the upper bound for a proper sub-lattice is not proved.
- The descent hypothesis (D) is open for the target lattice.
- The wording "the section vanishes on the fibre at p" is refuted; the divisibility is that of Taylor coefficients in the logarithmic coordinate.
- What stays arithmetic, stated as six open problems with tests: uniform Selmer bounds for the glue group of the lifts (34,811 lines); the sharp second moment of the Bessel-Poincaré map (21,765 lines); the height of the jet map as one theorem; descent; maximal slopes; the determinant of the chain through local integrals (12,194 lines).

## Measured reach (script `scripts/reach_final.py`, on 191,998 lines / 9,220 declarations of `src/New`)

| class | declarations | lines | share |
|---|---|---|---|
| replaced before (earlier papers, same counting rule) | 38 | 864 | 0.45% (reported earlier as 0.42% to 0.55% by other rules) |
| replaced, new here | 62 | 1,009 | 0.53% |
| replaced, total (statement proved by hand) | 100 | 1,873 | 0.98% |
| reorganised (restated, relation to Lean statement proved, Lean proof still imported) | 44 | 501 | 0.26% |
| replaced + reorganised | 144 | 2,374 | 1.24% |
| described only (the proofs of the inputs of A, B, C) | 8,505 | 180,801 | 94.2% |

"Replaced" means a proof is on the pages; it does not mean the Lean development is shorter, and in Lean nothing is saved.

## Referee changes (2 December 2026)

Internal adversarial check; full report in `REFEREE.md`. No fatal error: the proofs of the dictionary, of Theorem C from its inputs, of Theorem B from its inputs and of the main inequality were rederived and stand, and the Import statements agree with the Lean files. Corrections applied to `main.tex` and to this summary:

1. Sign: m rem = 2 deg D_v - (Arch - h_main), not Arch - h_main - 2 deg D_v; "minus twice the degree" was wrong, and Arch - h_main is not an archimedean constant.
2. "Equal-rank case of Bost's slope inequality" downgraded: degree identity under the descent hypothesis; relation to Bost is an analogy.
3. Theorem B: "the frame form implies the Lean statement" was false; the frame form is a consequence of the inputs.
4. Sharpness: "no method that loses a constant can work" restricted to a stated class of arguments.
5. Maximal slopes: the example was incomplete; a complete one was supplied; theorem for abstract twisted lattices, open for the target lattice.
6. Arakelov form of the upper bound for sub-lattices: asserted before, now listed as not proved.
7. Defect formula: holds for the lattice of one twist, not for grh-lean's inequality as stated.
8. Theorem A: the divisor is neither explicit nor effective; the section form is a change of normalisation.
9. Imports: missing hypotheses added; 19 named declarations, not 18, and further ones used implicitly.
10. Reach: counts reproduced exactly (100 declarations / 1,873 lines replaced, 0.98%; 44 / 501 reorganised, 0.26%). Added: inside the three blocks that prove A, B, C the replaced part is 736 lines of 180,801 (0.41%; 495 new), all in the files that assemble Theorems B and C or state prime-sum identities; reorganised inside the blocks: 241 lines (0.13%). With the library src/Lib (285,088 lines) in the denominator: 0.39% replaced, 0.50% replaced and reorganised.

Not checked: the proofs of all Imports; notes 01 to 04 (note 01 still carries the sign of item 1); the Lean package of the earlier paper; the content of the cited papers of Bannai-Kobayashi, Katz, Colmez; the descent hypothesis for any actual data.
