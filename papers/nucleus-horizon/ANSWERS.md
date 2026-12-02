# Answers to the questions of 30 November 2026

> Released with version 3 of the paper (3 December 2026); file name without its date. Short answers, written by
> an AI system (Claude), to questions the author put on 30 November 2026; the detail and the labels are in
> Sections 15 to 18 of the paper. Not checked by a person. The items `imp-...` in answer 2 are entries of the
> improvement log of this repository (`IMPROVEMENTS.md`).

Detail: Sections 15, 16, 17 of the paper draft of 1 December 2026 (135 pages, after the referee pass of the same
day; the list of corrections is in REFEREE.md). Nothing here is evidence for or against the Riemann Hypothesis
(status: the joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 certifies the statement
and the proof of the Riemann Hypothesis in L. Alpöge's Lean release; independent checker runs are recorded; no
human referee report on the mathematics has been published; the full record is in Section 1.6 of the paper and
in `README.md`). Zeta computations use zeros below height 3e12, where the zeros are verified to be
on the line, except two blocks of Odlyzko's zeros (near the 1e21-st and 1e22-nd zero) used for spacing
statistics only.

**1. Forces in the nucleus from the string side; what can be hooked to the ladder?** [ESTABLISHED PHYSICS + IDENTITY (classical); predictions: none survived]
U-238 is held by the short-range strong force (3748.5 MeV), reduced by the surface (683.6), proton repulsion (971.1) and neutron excess (290.4), plus pairing (0.7): 1804 MeV against 1801.69 measured. These forces give a real Hamiltonian, so one lossless channel and an R-function; for zeta, losslessness for thickness below 1/2 is the statement equivalent to RH, and the forces have no counterpart. Exact hooks, both classical identities read in the model's variables: the crossing-symmetric Veneziano amplitude equals the product of the reciprocals of three bridge factors, and one channel of the p-adic amplitude is the series over the rungs m log p. "Thickness = 1/2 + Regge variable" is an identity only for intercept 1; for the rho trajectory it is an analogy. Five proposed predictions were tested; all failed (one not testable).

**2. Did I explore surface tension with zeta before; what does it give now?** [THEOREM for one statement; NO COUNTERPART]
Yes: imp-142 and imp-143 (4 April 2026), checked by imp-914, closed by imp-2323, the route map of 19 June and imp-34813. What holds is "2 pi per zero", which is the argument principle, a count and not a tension. Five recorded numbers or claims are false as stated or not reproduced (the integral with the absolute value; the "blow-up" of the Laplacian, a stencil error; the ratio 0.99, which the module itself returns as 0.753; the free-energy minimum, a barrier; the ground state, false for the functional as recorded with a quadratic one-body term and trivially true locally for the |sigma - 1/2| form in the code). The nucleus has 0.98 to 1.08 MeV/fm^2; the two-rail system has no surface energy in five places examined. In the modular-surface picture the main term of the count of zeros is the cusp term of the Weyl law (identity); calling that a boundary is an analogy.

**3a. Hawking radiation and RH.** [IDENTITY; ANALOGY for the rest]
Two exact contacts: the scattering phase of the near-horizon dilation model is the gamma factor, and the Planck factor's Mellin transform is Gamma(s) zeta(s), vanishing at the zeros once its classical part is removed. Both restate definitions; no derivation exists. A horizon exterior absorbs (greybody factors computed; not compared with a published table); the model has |S| = 1 on the real axis.

**3b. Are nucleons pairing like primes?** [NO COUNTERPART]
No. Nucleons pair by attraction with a 0.78 MeV gap; primes and zeros have pair statistics, and zeros repel. No sequence tested alternates. Not holographic: a shared word.

**3c. How many rungs at the horizon?** [THEOREM; NUMERICAL OBSERVATION; NO COUNTERPART]
Infinitely many. The number carrying the fluctuation is 11.5 at thickness 1/2, 43 at 1/4, 0.0118/a^4 as a -> 0. No relation to the entropy 1.05e77 (it would need a = 1.8e-20, or two other rules giving numbers tens of orders apart).

**3d. Compound levels = zeros; horizon resonance width = bridge thickness?** [IDENTITY of class; FALSE; ANALOGY]
Same function class, different statistics. False for the tower set by surface gravity (one frequency, many widths). The light-ring family has one width at large l, but is a picket fence away from the horizon.

**3e. Deeper than the horizon?** [IDENTITY; NO COUNTERPART]
The model has no interior. At a = 0 scattering vanishes and the fluctuation of the delay diverges (variance 1/(2a^2), root mean square 0.707/a); negative a is the time-reversed system.

**3f. Do the statistics line up beyond uranium and at the horizon?** [NUMERICAL OBSERVATION; ANALOGY]
Beyond uranium: orthogonal class, as uranium. Pooled Pu, Cm, Cf spacing ratio 0.530 +- 0.012 over the lower halves of the evaluated files (unitary excluded at 5.6 standard deviations) and 0.555 +- 0.012 over the full ranges (3.7; 2.0 above orthogonal); the difference comes from the upper half of the Pu-240 file. Widths follow Porter-Thomas in the four large files (relative variance 1.75 to 2.03); the small files give 0.8 to 1.7 and one gives 7.2. SYK takes all three classes with N mod 8 (reproduced by the referee for N = 16 to 22), so short-range agreement follows symmetry only. Long range: zeros more rigid than their class (primes); the SYK ensemble less rigid (a few collective modes of the couplings), and equal to its class once those are removed.

**4. Best use of the graphics server next.** [proposal]
Open one channel in SYK and compare its widths and time delays with the two-rail system. Store the raw spectra and seeds this time. It bears on the analogy, not on RH.

---

**Correction of 2 December 2026.** Answer 1 above says that the forces give "one lossless channel and an R-function". That stands for the nucleus and for the function class of the two-rail system. It does not carry over to the bridge thickness: in a system with one open channel the width of each level is its coupling to the channel and fluctuates from level to level, whereas the common width 2a of the two-rail system is the same absorption on every level (the function read at complex energy t + ia; equivalently infinitely many weak channels). The computation proposed in the last answer (one channel opened in SYK) was done on 1 December 2026 and is Section 18 of the draft of 2 December 2026; the corrected dictionary row is row 75. Nothing in it is evidence for or against RH.
