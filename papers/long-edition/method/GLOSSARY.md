# Glossary for the readable edition of grh-lean

Source: lsernau/grh-lean @72fead10, folder `grh/`. Built from `GUIDE.md` sections 2 and 3, the first table of `INDEX.md`, and the Lean text of the defining declarations. Status of the source, in its own words: machine checks only; no mathematician has read it through.

How to use this file.

- Every entry gives: the word or letter; the Lean name; the file (path under `src/`) and line; the Lean definition, quoted, or its type; the meaning in one sentence; the rendering to use in prose ("Write:").
- Names omit the prefix `New.` unless shown. `P : Parameters`, `D : Data P` throughout. `D.foo` is `New.Data.foo`.
- Line numbers were copied from the scoping parser (`tools/measure_grh.json`) and from numbered prints of the files. A reader who uses an entry still opens the Lean line once to confirm it (READER_INSTRUCTIONS section 2, item 4).
- Status marks. `[OPENED]`: the whole defining declaration was read. `[PART]`: the signature and first lines were read, not the whole body or not every field; state from this entry only what it quotes, and open the rest yourself. `[DOC]`: the meaning line rests on the docstring because the body is a choice or was not read; treat as INFERRED until you open it.
- Where `GUIDE.md` and the Lean text differ, this file follows the Lean text. Section 12 lists the differences.
- One word, one meaning. Do not use the alternative words of the source's comments (column, row, volume, thick, fit, auxiliary pair) in prose; use the words fixed here and give the alternative once in parentheses if a quoted name contains it.

Contents: 1 Parameters and fields. 2 The data and its scales. 3 Derived numbers and ranks. 4 Places, weights, characters, twists. 5 Size classes. 6 Heights, lattices, colength. 7 Prime sums and amounts. 8 Labels, index types, spaces, target forms. 9 Source forms, chains, composite lift, Poincaré map. 10 Words of the guide defined outside the named files. 11 The last step: statements. 12 Differences between guide and Lean. 13 Mathlib names. 14 Unresolved.

---

## 1. Parameters and fields

**1. parameters; q₀, d** — `Parameters` — `New/Reduction/Data/FieldsAndPlaces.lean:64` (structure) [OPENED]
- Lean: fields `q₀ : ℕ`, `d : ℕ`, `dvd_q₀ : 18480 ∣ q₀`, `d_prime : d.Prime`, `q₀_dvd_and_not_dvd : q₀ ∣ 2 * (d + 1) ∧ ¬q₀ ∣ d + 1`.
- Meaning: a natural number $q_0$ divisible by 18480 and a prime $d$ with $q_0 \mid 2(d+1)$ and $q_0 \nmid d+1$.
- Write: "the parameters $P = (q_0, d)$". The congruence "$d \equiv q_0/2 - 1 \bmod q_0$" is the docstring's reading; the Lean field is the pair of divisibility conditions. Instances at lines 80 and 85: $q_0 \ne 0$; $d$ is a prime with $d \equiv 7 \bmod 8$ (`PrimeSevenModEight P.d`).

**2. l₀** — `New.l₀` — `New/Reduction/Data/FieldsAndPlaces.lean:90` (def) [OPENED]
- Lean: `def _root_.New.l₀ (s : ℕ) : ℕ := 3 ^ (Nat.log 3 s + 4)`
- Meaning: $l_0(s) = 3^{\lfloor \log_3 s\rfloor + 4}$, with `Nat.log 3 0 = 0`, so $l_0(0) = 81$.
- Write: "$l_0 = l_0(s) = 3^{\lfloor\log_3 s\rfloor+4}$". Proved next to it: $27s < l_0(s)$ for all $s$ (`mul_lt_l₀`, :92); $l_0(s) \le 81s$ for $s \ne 0$ (`l₀_le_mul`, :97).

**3. T, tower degree** — `New.towerDeg` — `New/Reduction/Data/FieldsAndPlaces.lean:103` (def) [OPENED]
- Lean: `def _root_.New.towerDeg : ℕ := 3 ^ (Nat.log 3 s + 5) * 2 ^ s` (`s : ℕ` is a section variable; `deriving NeZero`).
- Meaning: $T(s) = 3^{\lfloor\log_3 s\rfloor+5}\,2^s = 3\,l_0(s)\,2^s$ (`towerDeg_eq`, :106).
- Write: "$T = T(s)$ (`towerDeg s`)". It equals $q_1/q_0$ and the number of a-places (`card_aPlaces`, `New/Reduction/PrimeSums.lean:79`).

**4. q₁** — `Parameters.q₁`, `Data.q₁` — `New/Reduction/Data/FieldsAndPlaces.lean:110` (abbrev); `New/Reduction/Data/AdmissibleData.lean:188` (abbrev) [OPENED]
- Lean: `abbrev q₁ : ℕ := P.q₀ * towerDeg s`; `abbrev q₁ : ℕ := P.q₁ D.towerExp`.
- Meaning: $q_1 = q_0\,T(s)$, the order of the root of unity $\zeta$; for data, $s$ = `D.towerExp`.
- Write: "$q_1$".

**5. K** — `Parameters.K` — `New/Reduction/Data/FieldsAndPlaces.lean:171` (abbrev) [OPENED]
- Lean: `abbrev K : IntermediateField ℚ ℂ := QuadField P.d`, with `def QuadField : IntermediateField ℚ ℂ := ℚ⟮I * √d⟯` (`Lib/General/NumberTheory/ImaginaryQuadraticField.lean:97`).
- Meaning: the subfield $\mathbb{Q}(i\sqrt d)$ of $\mathbb{C}$.
- Write: "$K = \mathbb{Q}(\sqrt{-d})$, a subfield of $\mathbb{C}$".

**6. q₂** — `Parameters.q₂` — `New/Reduction/Data/FieldsAndPlaces.lean:175` (def) [OPENED]
- Lean: `def q₂ : ℕ := (P.q₀ * P.d) ^ (s + 6)`
- Meaning: $q_2 = (q_0 d)^{s+6}$; it depends on $s$ although the prefix is `P`. `q₁_mul_d_dvd_q₂` (:181): $q_1 d \mid q_2$.
- Write: "$q_2 = q_2(s)$".

**7. E** — `Parameters.E`, `Data.E` — `New/Reduction/Data/FieldsAndPlaces.lean:195` (def); `New/Reduction/Data/AdmissibleData.lean:181` (def) [OPENED]
- Lean: `def E : Type := CyclotomicField (P.q₁ s) P.K` (deriving `Field, Algebra P.K, NumberField`); `@[reducible] def E : Type := P.E D.towerExp` (deriving `NumberField, CharZero, IsCMField`).
- Meaning: the cyclotomic extension of $K$ of order $q_1$ (Mathlib's `CyclotomicField`).
- Write: "$E = K(\zeta)$, $\zeta$ a primitive $q_1$-th root of unity". The chosen root is `Parameters.ζ` (:296): `def ζ : P.E s := zeta (P.q₁ s) P.K (P.E s)`.

**8. Φ, the group of infinite places** — `Parameters.Φ`, `Data.Φ` — `New/Reduction/Data/FieldsAndPlaces.lean:200`; `New/Reduction/Data/AdmissibleData.lean:184` (abbrev) [OPENED]
- Lean: `protected abbrev Φ : Type := InfinitePlace (P.E s)`; `protected abbrev Φ : Type := InfinitePlace D.E`. Group structure: `instance : CommGroup (P.Φ s)` at `FieldsAndPlaces.lean:264`, transported from $\mathrm{Gal}(E/K)$ along $g \mapsto$ the place of (a fixed $K$-embedding of $E$) $\circ\, g$.
- Meaning: the set of infinite places of $E$, made a commutative group through a bijection with $\mathrm{Gal}(E/K)$.
- Write: "the group $\Phi$ of infinite places of $E$". The letter Φ also denotes the CM type and theta data elsewhere (GUIDE section 4); say which.

**9. the isomorphisms of Φ** — `Parameters.galOfPlace` :278, `Parameters.placeMulEquiv` :282 — `New/Reduction/Data/FieldsAndPlaces.lean` (def) [OPENED]
- Lean: `def galOfPlace : P.Φ s ≃* Gal(P.E s/P.K) := Equiv.mulEquiv _`; `def placeMulEquiv : P.Φ s ≃* (ZMod (P.q₁ s))ˣ := (P.galOfPlace s).trans (autEquivPow (P.E s) (P.irreducible_cyclotomic s))`.
- Meaning: $\Phi \cong \mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1)^\times$, the second map by the action on $\zeta$.
- Write: "the place $\sigma$, read in $(\mathbb{Z}/q_1)^\times$".

**10. the place of an integer** — `Parameters.placeOfInt` :287, `Data.placeOfInt` (`AdmissibleData.lean:222`) [OPENED]
- Lean: `def placeOfInt (ν : ℤ) : P.Φ s := if h : IsUnit (Int.cast ν) then (P.placeMulEquiv s).symm h.unit else 1`
- Meaning: the place whose class in $(\mathbb{Z}/q_1)^\times$ is $\nu$ if $\nu$ is prime to $q_1$; the identity of $\Phi$ otherwise.
- Write: "the place named by $\nu$ (the identity place if $(\nu, q_1) \ne 1$)". The product $-\nu\sigma$ of the comments is `D.placeOfInt (-ν) * σ`.

**11. class of a place modulo a divisor** — `Parameters.placeClass` — `New/Reduction/Data/FieldsAndPlaces.lean:292` (def) [OPENED]
- Lean: `def placeClass {s m : ℕ} (d : m ∣ P.q₁ s) : P.Φ s →* (ZMod m)ˣ := (ZMod.unitsMap d).comp (P.placeMulEquiv s).toMonoidHom`
- Meaning: reduction of a place, read in $(\mathbb{Z}/q_1)^\times$, modulo a divisor $m$ of $q_1$. (The argument named `d` here is a proof of divisibility, not the prime $d$.)
- Write: "the class of $\sigma$ modulo $m$".

**12. Ω** — `Parameters.bigOmega` — `New/Reduction/Data/FieldsAndPlaces.lean:204` (def) [OPENED]
- Lean: `def bigOmega : ℝ := Real.exp (chowlaSelbergConst P.d) * (2 * Real.pi / rootDiscr (P.E s))`
- Meaning: $\Omega = \exp(c_{CS}(d))\cdot 2\pi/\mathrm{rd}_E$ with $c_{CS}$ of entry 13; it depends on $s$.
- Write: "$\Omega = \Omega(s)$". In Galois-theoretic files Ω is the algebraic closure of $\mathbb{Q}$ (`New.Ω`); say which.

**13. the Chowla–Selberg constant** — `chowlaSelbergConst` — `Lib/General/NumberTheory/ImaginaryQuadraticField.lean:74` (def) [OPENED]
- Lean: `def chowlaSelbergConst : ℝ := Real.eulerMascheroniConstant - (logDeriv (entireL (quadTwist (N := 1) 1 d)) 1).re`
- Meaning: $\gamma - \mathrm{Re}\,(L'/L)(1)$ for the entire function attached (entry 15) to the twist by $(\cdot/d)$ of the character modulo 1.
- Write: "$\gamma - \mathrm{Re}\,L'/L(1,\chi_K)$ (`chowlaSelbergConst d`)".

**14. χ_K** — `chiK` — `Lib/General/NumberTheory/ImaginaryQuadraticField.lean:58` (def) [OPENED]
- Lean: `def chiK : DirichletCharacter ℤ d := quadraticChar (ZMod d)`
- Meaning: the Legendre symbol $(\cdot/d)$ as an integer-valued Dirichlet character modulo $d$.
- Write: "$\chi_K = (\cdot/d)$". "Split, inert, ramified in $K$" for a prime $p$ are, in Lean, $\chi_K(p) = 1, -1, 0$; write the value of $\chi_K$ when the Lean text does.

**15. twisted character, entire L** — `quadTwist` :64, `entireL` :69 — `Lib/General/NumberTheory/ImaginaryQuadraticField.lean` (def) [OPENED]
- Lean: `def quadTwist : DirichletCharacter ℂ (N * d) := χ.changeLevel ⟨d, rfl⟩ * .changeLevel (by simp) ((chiK d).ringHomComp (algebraMap ℤ ℂ))`; `def entireL : ℂ → ℂ := if χ = 1 then DirichletCharacter.LFunctionTrivChar₁ N else χ.LFunction`.
- Meaning: $\chi\cdot(\cdot/d)$ as a character modulo $Nd$; $L(s,\chi)$ for $\chi \ne 1$, and Mathlib's `LFunctionTrivChar₁` (the continuation of $(s-1)L(s,\chi)$, by the docstring) for $\chi = 1$.
- Write: "the entire function $L^{\mathrm{ent}}(s,\chi)$ (`entireL χ`)".

**16. constant bound** — `Parameters.constantBound` — `New/Reduction/Data/AdmissibleData.lean:50` (def) [OPENED]
- Lean: `P.vacuumBoundConst + (2 * P.d + 6) + (P.q₀ + |chowlaSelbergConst P.d| + ∑ w ∈ primitiveRoots P.q₀ ℂ, |log ‖(Polynomial.cyclotomic P.q₀ ℂ).derivative.eval w‖|)`
- Meaning: a real number that depends on $P$ only. `le_constantBound` (`Magnitudes.lean:56`): it is at least 64, $q_0$, $d$ and $\varphi(q_0)$.
- Write: "`P.constantBound`" (no letter). `P.vacuumBoundConst` was not opened.

**17. embedding into a cyclotomic field** — `Parameters.toCycloField` — `New/Reduction/Data/FieldsAndPlaces.lean:236` (def) [PART]
- Lean type: `E P s →ₐ[ℚ] cycloField (P.q₁ s * P.d)`
- Meaning: a chosen $\mathbb{Q}$-embedding of $E$ in $\mathbb{Q}(\zeta_{q_1 d})$.
- Write: "a chosen embedding $E \to \mathbb{Q}(\zeta_{q_1 d})$". `D.cyclotomicConductor` (`AdmissibleData.lean:194`) is `D.q₁ * P.d`.

## 2. The data and its scales

**18. the data** — `Data` — `New/Reduction/Data/AdmissibleData.lean:77` (structure) [OPENED]
- Lean fields, in order (name : type):
  - `natX natX₁ natB : ℕ`; `logX logX₁ logB : ℝ`; `exp_logX : exp logX = natX`; `exp_logX₁ : exp logX₁ = natX₁`; `exp_logB : exp logB = natB`
  - `constantBound_le : 1e12 * P.constantBound ≤ log logB`
  - `mul_log_logB_le_logX : 100 * log logB ≤ logX`
  - `logX_le_logX₁ : 1e6 * logX ≤ logX₁`; `logX₁_le_logB : 1e6 * logX₁ ≤ logB`
  - `log_logX₁_le_log_logB : 6 * log logX₁ ≤ log logB`
  - `m r towerExp : ℕ`
  - `m_mem : (m : ℝ) ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))`
  - `r_mem : (r : ℝ) ∈ Icc (exp (5 * logX)) (3 * exp (5 * logX))`
  - `exists_m_eq_two_pow : ∃ e : ℕ, m = 2 ^ (e + 1) ∧ towerExp = (e + 1) * 22`
  - `exists_r_eq_three_pow : ∃ e : ℕ, r = 3 ^ (e + 1)`
  - `towerExp_le : towerExp ≤ 32 * logX`
  - `dvd_natB : P.q₁ towerExp * natX₁ ∣ natB`
  - `bPlaces : Finset (P.Φ towerExp)`
  - `placeClass_of_mem_bPlaces : ∀ σ ∈ bPlaces, P.placeClass (P.q₀.dvd_mul_right (towerDeg towerExp)) σ = -1`
  - `towerDeg_le_card_bPlaces_mul : towerDeg towerExp ≤ bPlaces.card * logB`
  - `sparse : P.IsSparse towerExp ((r + 1 - m) * (5 * r)) bPlaces`
  - `weight : P.Φ towerExp → ℕ`
  - `weight_eq (τ) : weight τ = if τ ∈ bPlaces then natB else natX * natB / natX₁`
  - `levelPrime : Fin 2 → ℕ`; `levelPrime_prime (i) : (levelPrime i).Prime`; `levelPrime_modEq_one_q₂_sq (i) : levelPrime i ≡ 1 [MOD P.q₂ towerExp ^ 2]`; `levelPrime_injective : levelPrime.Injective`; `levelPrime_mem (i) : (levelPrime i : ℝ) ∈ Icc (exp logB ^ 10) (exp logB ^ 11)`
  - `piMBar : 𝓞 P.K`; `piMBar_mul_star : piMBar * star piMBar = levelPrime 0 * levelPrime 1`
  - `N : ℕ`; `N_prime : N.Prime`; `N_modEq_one_q₂_sq : N ≡ 1 [MOD P.q₂ towerExp ^ 2]`
  - `log_N_mem : log N ∈ Icc (P.logLevelMin towerExp m weight (levelPrime 0 * levelPrime 1) logB) (P.logLevelMin towerExp m weight (levelPrime 0 * levelPrime 1) logB + √logB)`
  - `piN : 𝓞 (P.E towerExp)`; `piN_mul_star : piN * star piN = N`
- Meaning: one record holding the scales, the ranks, the field exponent, the b-places, the weights, three primes and two integers of norm $p_0p_1$ and $N$.
- Write: "the data $D$ (for the parameters $P$)". A field is cited as "the field `D.m_mem` of the data".

**19. x, x₁, b** — `Data.x` :172, `Data.x₁` :175, `Data.b` :178 — `New/Reduction/Data/AdmissibleData.lean` (abbrev) [OPENED]
- Lean: `abbrev x : ℝ := exp D.logX`; `abbrev x₁ : ℝ := exp D.logX₁`; `abbrev b : ℝ := exp D.logB`
- Meaning: the three scales as real numbers; they equal the natural numbers `D.natX`, `D.natX₁`, `D.natB` by the fields `exp_log…`.
- Write: "$x$ (the length of the prime sum), $x_1$ (the second cut-off), $b$ (the weight at the b-places)". When a statement uses `D.natX` etc., say "the integer $x$".

**20. m** — `Data.m` — field of `Data`, `AdmissibleData.lean:108` [OPENED]
- Meaning: number of lifts; $m = 2^{e+1}$ for some $e$, and $\sqrt{x} \le m \le 2\sqrt{x}$.
- Write: "the number $m$ of lifts".

**21. r** — `Data.r` — field, `AdmissibleData.lean:110` [OPENED]
- Meaning: $r = 3^{e+1}$ for some $e$, and $x^5 \le r \le 3x^5$.
- Write: "the rank $r$ (of the target)".

**22. s** — `Data.towerExp` — field, `AdmissibleData.lean:112` [OPENED]
- Meaning: $s = 22(e+1)$ where $m = 2^{e+1}$, so $2^s = m^{22}$ (`m_pow_eq_two_pow_towerExp`, `Sizes.lean:108`); $s \le 32\log x$.
- Write: "$s$ (`D.towerExp`)". The letter $s$ is also a list of signs, an element of `D.chosenGL`, and the complex variable; rename the others where they meet.

**23. p₀, p₁, M** — `Data.levelPrime` (field, :140), `Data.M` (`AdmissibleData.lean:235`, def) [OPENED]
- Lean: `def M : ℕ := D.levelPrime 0 * D.levelPrime 1` (deriving `NeZero`).
- Meaning: two distinct primes $p_0, p_1 \equiv 1 \bmod q_2^2$ in $[b^{10}, b^{11}]$, and their product. `M_mem_Icc` (`Magnitudes.lean:508`): $b^{20} \le M \le b^{22}$.
- Write: "$p_0, p_1$" and "the principal level $M = p_0p_1$".

**24. N** — `Data.N` — field, `AdmissibleData.lean:154` [OPENED]
- Meaning: a prime $N \equiv 1 \bmod q_2^2$ with $\log N_- \le \log N \le \log N_- + \sqrt{\log b}$, $\log N_-$ of entry 25.
- Write: "the level $N$". In the Selmer bounds the source's comments write $N$ for `D.chosenGroupOrder`; do not.

**25. N₋** — `Parameters.logLevelMin` :67, `Data.logLevelTarget` (`New/Reduction/Data/LevelAndTwists.lean:198`) (def) [OPENED]
- Lean: `m * ((∑ τ : P.Φ s, log (κ τ)) / Core.numInfPlaces (P.E s)) + (m - 1) * log (M * rootDiscr (P.E s) / (2 * Real.pi)) - 15 / 2 * logB`; `logLevelTarget` is the same expression with `D.m`, `D.weight`, `D.f`, `D.M`, `D.rootDisc`, `D.logB`.
- Meaning: $\log N_- = m\cdot\overline{\log\kappa} + (m-1)\log(M\,\mathrm{rd}_E/2\pi) - \tfrac{15}{2}\log b$, where $\overline{\log\kappa}$ is the mean of $\log\kappa(\tau)$ over all infinite places.
- Write: "$\log N_-$". `Parameters.logLevelMin_mem_Icc` (`AdmissibleData.lean:338`) gives $mL \le \log N_- \le 24mL$ under its hypotheses; the bound $m\log b \le \log N \le 30\,m\log b$ is `D.log_N_mem_Icc` in `LevelAndTwists.lean` (cited at :244; not opened).

**26. π_M** — `Data.piMBar` (field, `AdmissibleData.lean:150`), `Data.piM` (`New/Derivatives/Field/ChosenPlaces.lean:64`, abbrev) [OPENED]
- Lean: `piMBar : 𝓞 P.K` with `piMBar * star piMBar = levelPrime 0 * levelPrime 1`; `abbrev piM : 𝓞 D.E := star (algebraMap (𝓞 P.K) (𝓞 D.E) D.piMBar)`.
- Meaning: an integer of $K$ of norm $p_0p_1$; $\pi_M$ is its complex conjugate, read in $E$.
- Write: "$\pi_M$ (the conjugate of `D.piMBar`, an integer of $E$ coming from $K$)".

**27. π_N** — `Data.piN` — field, `AdmissibleData.lean:163` [OPENED]
- Lean: `piN : 𝓞 (P.E towerExp)` with `piN * star piN = N`.
- Meaning: an integer of $E$ with $\pi_N\bar\pi_N = N$.
- Write: "$\pi_N$". The comments also write π for it.

## 3. Derived numbers and ranks

All in `New/Reduction/Data/AdmissibleData.lean` unless another file is named. All [OPENED].

**28. f** — `Data.f` :191 — `abbrev f : ℕ := Core.numInfPlaces D.E`, where `Core.numInfPlaces : ℕ := card (InfinitePlace K)` (`Lib/General/NumberTheory/EmbeddingsAndDifferent.lean:77`).
- Meaning: the number of infinite places of $E$; `numInfPlaces_E` (`FieldsAndPlaces.lean:353`): $f = T(s)\,\varphi(q_0)$.
- Write: "$f$".

**29. rd_E** — `Data.rootDisc` :197 — `abbrev rootDisc : ℝ := rootDiscr D.E`.
- Meaning: the root discriminant of $E$ (`rootDiscr`: Mathlib, section 13).
- Write: "$\mathrm{rd}_E$".

**30. k** — `Data.k` :200 — `def k : ℕ := D.r + 1 - D.m`.
- Meaning: natural-number subtraction; exact, since `r_add_one` (`Magnitudes.lean:440`) proves $r + 1 = k + m$.
- Write: "the rank $k = r + 1 - m$ of the source". `k_le_r` (`Magnitudes.lean:445`), `r_le_two_mul_k` (`Sizes.lean:103`): $k \le r \le 2k$.

**31. t** — `Data.t` :203 — `def t : ℕ := 5 * D.r`.
- Write: "$t = 5r$".

**32. Δ/2, Δ** — `Data.halfGap` :206, `Data.gap` :209 — `def halfGap : ℕ := D.r ^ 8`; `def gap : ℕ := 2 * D.halfGap`.
- Write: "half the gap $\Delta/2 = r^8$", "the gap $\Delta = 2r^8$".

**33. reduced half gap** — `Data.reducedHalfGap` :212 — `def reducedHalfGap : ℕ := D.halfGap - (D.t + 1) / 2`.
- Meaning: natural-number subtraction and division; $t$ is odd (docstring), so $(t+1)/2$ is exact.
- Write: "$\Delta/2 - (t+1)/2$".

**34. a** — `Data.a` :215 — `def a : ℕ := D.natX * D.natB`.
- Meaning: the natural number $a = xb$ (`cast_a`, `Magnitudes.lean:87`).
- Write: "the long order $a = xb$".

**35. the weight off the b-places** — `Data.offWeight` :218 — `def offWeight : ℕ := D.a / D.natX₁`.
- Meaning: natural-number division; exact, because $q_1x_1 \mid b$ (field `dvd_natB`).
- Write: "$a/x_1$".

**36. n_j** — `Data.n` :225 — `def n (j : ℕ) : ℕ := D.k + j * (D.t + 1)`.
- Write: "the rank $n_j = k + j(t+1)$ (of $X_j$)".

**37. number of plus signs of W_j** — `Data.posRank` :230 — `abbrev posRank (j : ℕ) : ℕ := D.k + j - 1`.
- Write: "$k + j - 1$" (natural-number subtraction).

**38. s_∞** — `Data.jetSize` :259 — `def jetSize (j : ℕ) : ℝ := log j.factorial + j * log (D.M / P.bigOmega D.towerExp)`.
- Meaning: $s_\infty(j) = \log j! + j\log(M/\Omega)$.
- Write: "the size $s_\infty(j)$ charged to a derivative of order $j$".

**39. error unit** — `Data.errorUnit` :255 — `abbrev errorUnit : ℝ := D.f * D.a * D.logB ^ 3`.
- Write: "the error unit $f\,a\,(\log b)^3$".

**40. ϱ** — `Data.ϱ` — `New/UpperBound/Objects/LabelsAndIndexTypes.lean:247` (def) — `def ϱ : ℕ := D.m / 2 - 1`.
- Meaning: natural-number division and subtraction. `m_eq_two_mul_varrho_add_two` (`New/UpperBound/Objects/Columns.lean:891`): $m = 2\varrho + 2$.
- Write: "the number $\varrho = m/2 - 1$ of hyperbolic planes of $Y_0$". ϱ is also the Heisenberg operator (`Lib/Weil/Construction/AdelicRepresentation.lean:253`).

## 4. Places, weights, characters, twists

**41. a-place, Φ_a** — `Data.aPlaces` — `New/Reduction/Data/AdmissibleData.lean:238` (def) [OPENED]
- Lean: `def aPlaces : Finset D.Φ := {τ : D.Φ | P.placeClass (P.q₀.dvd_mul_right (towerDeg D.towerExp)) τ = 1}`
- Meaning: the infinite places whose class modulo $q_0$ is 1.
- Write: "a-place"; "the set $\Phi_a$ of a-places". There are $T(s)$ of them (`card_aPlaces`, `PrimeSums.lean:79`).

**42. b-place, Φ_b** — `Data.bPlaces` — field of `Data`, `AdmissibleData.lean:126` [OPENED]
- Meaning: a finite set of infinite places, each of class $-1$ modulo $q_0$, sparse (entry 43) for the primes up to $(r+1-m)\cdot 5r$, with $T(s) \le \#\Phi_b\cdot\log b$.
- Write: "b-place"; "the set $\Phi_b$ of b-places". It is a datum, not the set of all places of class $-1$. The comments also say "thick" (and "b-letter"); do not.

**43. sparse** — `Parameters.IsSparse` — `New/Reduction/Data/AdmissibleData.lean:58` (def) [OPENED]
- Lean: `def New.Parameters.IsSparse (P : Parameters) (s L : ℕ) (T : Finset (P.Φ s)) : Prop := ∀ ℓ : ℕ, ℓ.Prime → ℓ ≤ L → ∀ i j : ℕ, 0 < i → i < j → j < l₀ s → let φ : P.Φ s →* (ZMod (ordCompl[ℓ] (P.q₁ s)))ˣ := P.placeClass (Nat.ordCompl_dvd (P.q₁ s) ℓ); ¬∃ σ ∈ T, ∃ τ ∈ T, ∃ ρ ∈ T, ∃ ε ε' : ℤˣ, (φ (τ / σ)).val = (ε : ℤ) * ℓ ^ i ∧ (φ (ρ / σ)).val = (ε' : ℤ) * ℓ ^ j`
- Meaning: for every prime $\ell \le L$ and all $0 < i < j < l_0(s)$ there are no $\sigma,\tau,\rho \in T$ (not necessarily distinct) with $\tau/\sigma \equiv \pm\ell^i$ and $\rho/\sigma \equiv \pm\ell^j$ modulo the prime-to-$\ell$ part of $q_1$, the two signs independent.
- Write: "$T$ is sparse for the primes up to $L$". Here $T$ is a set of places, not the tower degree.

**44. weight κ** — `Data.weight` — field of `Data`, `AdmissibleData.lean:136`, with `weight_eq` :138 [OPENED]
- Lean: `weight τ = if τ ∈ bPlaces then natB else natX * natB / natX₁`
- Meaning: $\kappa(\tau) = b$ at the b-places and $a/x_1$ at all other places (natural-number division, exact).
- Write: "the weight $\kappa(\tau)$". The comments also write $w$. `weight_mem_Icc` (`LevelAndTwists.lean:57`): $a/x_1 \le \kappa(\sigma) \le a/x$.

**45. shifted weight; κ_j** — `Data.shiftedWeight` :243, `Data.liftWeight` :246 — `New/Reduction/Data/AdmissibleData.lean` (def) [OPENED]
- Lean: `def shiftedWeight (i : ℕ) (σ : D.Φ) : ℕ := D.weight σ + (i + 1) * D.halfGap`; `def liftWeight (j : ℕ) (σ : D.Φ) : ℕ := D.shiftedWeight (2 * j) σ`.
- Meaning: $\kappa(\sigma) + (i+1)\Delta/2$; and $\kappa_j(\sigma) = \kappa(\sigma) + (2j+1)\Delta/2 = \kappa(\sigma) + (j+\tfrac12)\Delta$.
- Write: "the weight $\kappa_j(\sigma)$ of lift $j$". The comments also write $w_j$.

**46. κ̄** — no Lean name [OPENED as part of entry 25]
- Meaning: the geometric mean of the $\kappa(\tau)$ over all infinite places; in Lean only its logarithm occurs, as `(∑ τ, log (D.weight τ)) / D.f`.
- Write: "$\bar\kappa$, with $\log\bar\kappa = f^{-1}\sum_\tau\log\kappa(\tau)$".

**47. target parameter** — `Data.targetParameter` — `New/Reduction/Data/LevelAndTwists.lean:160` (def) [OPENED]
- Lean: `def targetParameter (v : D.Φ) (i : ℕ) : ℤ := if i + 1 < D.k then D.k / 2 - 1 - i else -D.shiftedWeight (2 * (i + 1 - D.k) + 1) v`
- Meaning: entry $i$ is $k/2 - 1 - i$ for $i < k-1$ and $\Delta/2 - \kappa_{i+2-k}(v)$ for $i \ge k-1$ (`targetParameter_eq`, :170). Not doubled.
- Write: "the target parameter $\varsigma_v$" (the source's comments call it the row parameter).

**48. finite place, residue field** — `FinPlace` (`Lib/Adelic/Adeles/Basic.lean:91`), `ResField` (:127) [OPENED]
- Lean: `abbrev FinPlace : Type _ := HeightOneSpectrum (𝓞 E)`; `def ResField : Type _ := IsLocalRing.ResidueField (LocInt w)`.
- Meaning: nonzero prime ideals of the ring of integers of $E$; the residue field of the completion at $w$. `w.q` is the cardinality of the residue field (used as "norm of $w$"; its definition was not opened).
- Write: "finite place $w$ of $E$", "residue field $\mathbb{F}_w$".

**49. chosen place** — `Data.IsChosen` :68, `Data.ChosenPlace` :75 — `New/Derivatives/Field/ChosenPlaces.lean` [OPENED]; `Data.chosenPlace` — `New/UpperBound/Objects/LabelsAndIndexTypes.lean:334` [OPENED]
- Lean: `def IsChosen (w : FinPlace D.E) : Prop := D.piM ∈ w.asIdeal`; `protected abbrev ChosenPlace (i : Fin 2) : Type := {w : FinPlace D.E // D.piM ∈ w.asIdeal ∧ ↑(D.levelPrime i) ∈ w.asIdeal}`; `def chosenPlace (x : Σ i : Fin 2, D.ChosenPlace i) : New.FinPlace D.E := x.2.val`.
- Meaning: a finite place of $E$ that contains $\pi_M$; `ChosenPlace i` is the type of chosen places above $p_i$.
- Write: "chosen place (a prime divisor of $\pi_M$)"; "chosen place above $p_i$".

**50. automorphic character of U(1)** — `AutChar` — `Lib/ClassField/HeckeCharacter/Basic.lean:74` (abbrev) [OPENED]
- Lean: `abbrev AutChar : Type _ := ↥(charsTrivialOnPrincipal E (unitary (𝔸 E)) Subtype.val)`
- Meaning: by the docstring, the continuous circle-valued characters of the norm-one adeles of $E$ that are trivial on elements coming from $E$ (`charsTrivialOnPrincipal` not opened).
- Write: "automorphic character of $U(1)(\mathbb{A})$".

**51. weight and tame part of a character** — `AutChar.HasWeight` — `Lib/ClassField/HeckeCharacter/Basic.lean:126` (class) [PART]
- Lean: `class AutChar.HasWeight (μ : AutChar E) (e : outParam (NumberField.InfinitePlace E → ℤ)) (ψ : outParam (∀ w : FinPlace E, MulChar (ResField w) ℂ))` with fields `finite_ramification : {w : FinPlace E | ψ w ≠ 1}.Finite` and `apply_eq (u : unitary (𝔸 E)) (h : (u : 𝔸 E).snd ∈ Ô E) : …` (right side at :133 onward not copied).
- Meaning (docstring for the second field): $\mu(u) = \prod_v u_v^{e(v)}\prod_w\psi_w(u \bmod w)$ whenever $u$ has integral finite part; only finitely many $\psi_w \ne 1$.
- Write: "$\mu$ has weight $e$ and tame part $\psi$".

**52. tame character** — `Data.TameChar` — `New/Reduction/Data/LevelAndTwists.lean:260` (structure) [OPENED]
- Lean fields: `toAutChar : AutChar D.E`; `Q : Finset (New.FinPlace D.E)`; `tamePart : (w : New.FinPlace D.E) → MulChar (ResField w) ℂ`; `hasWeight : toAutChar.HasWeight 0 tamePart`; `tamePart_eq_one : ∀ w ∉ Q, tamePart w = 1`; `star_notMem : ∀ w ∈ Q, star w ∉ Q`; `coprime : (D.M * D.N).Coprime (∏ w ∈ Q, w.q)`.
- Meaning: an automorphic character of $U(1)$ of weight 0 with a finite set $Q$ of places, disjoint from its conjugate and of norms prime to $MN$, outside which the tame part is trivial.
- Write: "tame character $\vartheta$ with modulus $Q$". `TameChar.normQ` (:277) is $\prod_{w\in Q} q_w$; write "$\mathrm{Nm}\,Q$".

**53. twist** — `Data.Twist` — `New/Reduction/Data/LevelAndTwists.lean:281` (structure) [OPENED]
- Lean: `structure Twist extends D.TameChar where tamePart_ne_one : ∀ w ∈ Q, tamePart w ≠ 1`
- Meaning: a tame character whose tame part is non-trivial at every place of $Q$. The trivial twist 1 has $Q = \emptyset$ (instance :286).
- Write: "twist $\vartheta$". The guide's letter ξ is ϑ in the code; write $\vartheta$. A twist used as a function or as a tame character is read through the coercion `Twist.toTameChar` (:298).

**54. m-fold twist** — `Data.MFoldTwist` — `New/Reduction/Data/LevelAndTwists.lean:372` (structure) [OPENED]
- Lean: `structure MFoldTwist extends D.Twist where pow_ne_one : ∀ n ∈ D.LiftIndex, ∀ w ∈ Q, tamePart w ^ n ≠ 1`
- Meaning: a twist with $\psi_w^n \ne 1$ for all $w \in Q$ and $1 \le n \le m$.
- Write: "$m$-fold twist". `MFoldTwist.powTwist ϑ n` (:387) is $\vartheta^n$ as a twist, $1 \le n \le m$; `TameChar.pow ϑ n` (:361) is $\vartheta^n$ as a tame character, same $Q$, any $n$.

**55. index of a lift** — `Data.LiftIndex` — `New/Reduction/Data/LevelAndTwists.lean:349` (abbrev) [OPENED]
- Lean: `abbrev LiftIndex : Set ℕ := Icc 1 D.m`
- Write: "$1 \le j \le m$".

**56. characters of the lifts** — `Data.untwistedLiftChar` :308, `Data.liftChar` :332, `Data.liftTamePart` :336, `Data.chainChar` :378 — `New/Reduction/Data/LevelAndTwists.lean` [OPENED]
- Lean: `def untwistedLiftChar (j : ℕ) : AutChar D.E := D.chiZero * (upsilonU1 ^ (-D.gap : ℤ) * D.chiM) ^ j`; `def liftChar (ϑ : D.TameChar) (j : ℕ) : AutChar D.E := D.untwistedLiftChar j * ϑ.toAutChar`; `def liftTamePart (ϑ : D.TameChar) (j : ℕ) … := D.chiMLocal ^ (j : ℤ) * ϑ.tamePart`; `abbrev chainChar (ϑ : D.TameChar) (j : ℕ) : AutChar D.E := D.liftChar (ϑ.pow j) j`.
- Meaning: $\mu_j^0 = \mu^\flat(\upsilon^{-\Delta}\chi)^j$; $\mu_j^0\vartheta$; its tame part $\omega^j\psi$; and $\mu_j^0\vartheta^j$. `untwistedLiftChar_hasWeight` (:318): $\mu_j^0$ has weight $-\kappa_j$ and tame part $\omega^j$.
- Write: "$\mu_j^0$", "$\mu_j^0\vartheta$", "$\mu_j^0\vartheta^j$ (the character of lift $j$ of a chain)".

**57. μ♭, χ, ω, υ** — `Data.chiZero` :255, `Data.chiM` :259, `Data.chiMLocal` :156 — `New/Derivatives/Field/ChosenPlaces.lean`; `WeilData.upsilonU1` — `Lib/Weil/DualPair/Defs.lean:137` [DOC for the first two]
- Lean: `def chiZero : AutChar D.E := (D.exists_char_hasWeight 1 0).choose`; `def chiM : AutChar D.E := (D.exists_char_hasWeight 0 1).choose`; `def chiMLocal (w : FinPlace D.E) : MulChar (ResField w) ℂ := if h : D.IsChosen w then D.chiMLocalRoot h ^ P.q₂ D.towerExp else 1`.
- Meaning: `chiZero` and `chiM` are choices; by their docstrings, of weight $-\kappa_0$ with trivial tame part, and of weight 0 with tame part $\omega$ = `chiMLocal`. $\omega_w$ is the $q_2$-th power of a chosen character at chosen places and 1 elsewhere. `upsilonU1` is the restriction of the splitting character υ to the norm-one ideles.
- Write: "$\mu^\flat$ (`D.chiZero`)", "$\chi$ (`D.chiM`)", "$\omega$ (`D.chiMLocal`)", "$\upsilon$". State the first two as choices with the properties named by the lemmas you open (`exists_char_hasWeight` was not opened).

## 5. Size classes

All in `New/Reduction/Data/Magnitudes.lean`. All [OPENED] except where marked.

**58. logarithmic bound** — `Data.HasLogBound` :49 (class), `Data.HasLogUpper` :169, `Data.HasLogLower` :172 (abbrev)
- Lean: `class HasLogBound (D : Data P) (u : Bool) (F : ℝ) (l : outParam ℝ) where out : if u then |F| ≤ exp l else exp l ≤ F`; `abbrev HasLogUpper : ℝ → outParam ℝ → Prop := D.HasLogBound true`; `abbrev HasLogLower : ℝ → outParam ℝ → Prop := D.HasLogBound false`.
- Meaning: $|F| \le e^l$ (upper), or $e^l \le F$ (lower). The inequality does not depend on $D$.
- Write: "$l$ is an upper exponent of $F$", "$l$ is a lower exponent of $F$". In a Statement write the inequality itself.

**59. the five scale inequalities** — `Data.scale_inequalities` :77 (lemma)
- Lean: `1e12 * P.constantBound ≤ log D.logB ∧ 100 * log D.logB ≤ D.logX ∧ 1e6 * D.logX ≤ D.logX₁ ∧ 1e6 * D.logX₁ ≤ D.logB ∧ 6 * log D.logX₁ ≤ log D.logB`
- Meaning: $10^{12}c_P \le \log\log b$; $100\log\log b \le \log x$; $10^6\log x \le \log x_1$; $10^6\log x_1 \le \log b$; $6\log\log x_1 \le \log\log b$. These are the five corresponding fields of `Data`.
- Write: "the scale inequalities (`D.scale_inequalities`)". The forms without logarithms are separate lemmas: `x_pow_le_x₁` (`Sizes.lean:46`), `x₁_pow_le_b` (:52), `logX₁_pow_le_logB` (:58), `logB_pow_le_x` (:63).

**60. comparison by exponents** — `Data.lt_of_hasLogBound` :398, `Data.le_of_hasLogBound` :405, `Data.nat_lt_of_hasLogBound` :408, `Data.nat_le_of_hasLogBound` :411 (lemma)
- Lean (section variables :389–394): `[D.HasLogUpper F l] [D.HasLogLower G l'] [D.HasLogUpper A l] [D.HasLogLower B l'] (h_exp : l < l' := by clear_aux_decl; clear * - D; repeat clear ‹_›; grind (splits := 99) [D.scale_inequalities])`; conclusions `F < G`, `F ≤ G`, `A < B`, `A ≤ B` (`F G : ℝ`, `A B : ℕ`).
- Meaning: an upper exponent of $F$ strictly below a lower exponent of $G$ gives $F < G$, hence $F \le G$; the strict inequality between exponents is a default argument left to `grind`.
- Write (in a Proof): "exponents by instance search over `HasLogBound`, compared by `grind` with `D.scale_inequalities`; not reproduced" (READER_INSTRUCTIONS 6.1).

**61. positivity** — `Data.HasLogBound.pos` :183 (lemma)
- Lean: `lemma HasLogBound.pos [D.HasLogLower F l] : 0 < F`
- Write: "$F > 0$, from a lower exponent of $F$ found by instance search".

**62. transfer of exponents** — `Data.HasLogBound.of_mem_Icc` :193, `Data.HasLogBound.of_lower_of_upper` :208 (lemma)
- Lean: `lemma HasLogBound.of_mem_Icc {F l l' c : ℝ} {u : Bool} (G H : ℝ) [D.HasLogLower G l] [D.HasLogUpper H l'] (h_mem : F ∈ Set.Icc G H) (h_exp : if u then l' ≤ c else c ≤ l) : HasLogBound D u F c`
- Meaning: if $G \le F \le H$, a lower exponent of $G$ and an upper exponent of $H$ pass to $F$, weakened to $c$.

**63. sizes proved as instances or lemmas (selection)** [statements read; proofs not]
- $T(s)$: `instance` :472, `HasLogBound D u (towerDeg D.towerExp) (11 * D.logX + (if u then Real.log D.logB / 5 else 0))`, that is $x^{11} \le T \le x^{11}(\log b)^{1/5}$.
- $f$: `hasLogBound_f` :487, exponent `11 * D.logX + if u then Real.log D.logB / 5 + P.constantBound else 0`, that is $x^{11} \le f \le e^{c_P}x^{11}(\log b)^{1/5}$.
- $n_m$: `instance` :498, $x^{5.5} \le n_m \le e^{12}x^{5.5}$.
- $p_i$: `instance` :503, $b^{10} \le p_i \le b^{11}$.
- `ten_thousand_le_m` :436: $10000 \le m$. `hundred_mul_m_le_k` :572: $100m \le k$. `k_add_t_add_one_le_halfGap` :605: $k + t + 1 \le \Delta/2$.
- In `LevelAndTwists.lean`: $\Omega$ (`instance` :184): $x^{-13} \le \Omega \le 1$; $\log N$ (`instance` :242): $\sqrt{x}\log b \le \log N \le e^{32}\sqrt{x}\log b$; $N$ (`instance` :251): $b^{101} \le N$.
- In `Sizes.lean`: `m_sq_mem_Icc` :69: $x \le m^2 \le 4x$; `f_mem_Icc` :125: $m^{22} \le f \le q_1$; `q₁_le` :141: $q_1 \le x^{12}$; `q₂_le` :146: $q_2 \le x^{33 q_0 d}$; `towerExp_ne_zero` :80: $s \ne 0$.

## 6. Heights, lattices, colength

**64. ι** — `PrimePadicIso` — `New/Reduction/Lattices/Heights.lean:30` (structure) [OPENED]
- Lean: fields `prime : Nat.Primes`, `iso : ℂ ≃+* PadicAlgCl prime`.
- Meaning: a prime $l$ with a ring isomorphism $\mathbb{C} \cong \overline{\mathbb{Q}_l}$.
- Write: "$\iota$, a pair of a prime $l$ and an isomorphism $\mathbb{C} \cong \overline{\mathbb{Q}}_l$"; "$\iota \mid l$". Derived (`New/Reduction/Lattices/TwistedLattice.lean`): `conj` :52, $\bar\iota(z) = \iota(\bar z)$; `place` :55, the map $\mathbb{C} \to \mathbb{C}_l$ as a `PadicPlace`; `integers` :58, the valuation ring $\mathcal{O}_\iota = \{z : \|\iota z\| \le 1\}$. ι is also an index type and, in comments, the chain; say which.

**65. height bound** — `HeightLe` — `New/Reduction/Lattices/Heights.lean:41` (def) [OPENED]
- Lean: `def HeightLe (c : ℝ) (y : PrimePadicIso → ℂ) : Prop := ∃ (H : ℂ) (α : ℝ) (h : ℕ → ℝ), H ≠ 0 ∧ (∀ l : ℕ, 0 ≤ h l) ∧ (∀ σ : ℂ ≃+* ℂ, ‖σ H‖ ≤ exp α) ∧ (∀ ι : PrimePadicIso, ‖ι.iso (H * y ι)‖ ≤ ((ι.prime : ℕ) : ℝ) ^ h ι.prime) ∧ ∀ T : Finset ℕ, (∀ l ∈ T, l.Prime) → α + ∑ l ∈ T, h l * log l ≤ c`
- Meaning: there are $H \ne 0$, $\alpha$ and $h_l \ge 0$ (for every natural number $l$) with $\|\sigma H\| \le e^\alpha$ for all ring automorphisms $\sigma$ of $\mathbb{C}$, $\|\iota(Hy_\iota)\| \le l^{h_l}$ for all $\iota \mid l$, and $\alpha + \sum_{l\in T}h_l\log l \le c$ for every finite set $T$ of primes.
- Write: "the family $y$ has height at most $c$". `HeightLe.nonneg_of_one` (:191): `(h_one : HeightLe c 1) : 0 ≤ c`. Calculus: `mono` :77, `mul` :141, `prod` :159, `pow` :169, `neg_le_of_norm_map_le` :225.

**66. carries** — `PrimePadicIso.Carries` — `New/Reduction/Lattices/TwistedLattice.lean:75` (structure) [OPENED]
- Lean: for `u : Matrix S S ι.integers`, `y : S → W`, `M : Submodule ι.integers W`, `a : ℝ`: `le_norm_det : ((ι.prime : ℕ) : ℝ) ^ (-a) ≤ ‖ι.iso (u.det : ℂ)‖`; `sum_smul_mem (i : S) : ∑ k : S, u i k • y k ∈ M`.
- Write: "the matrix $u$ over $\mathcal{O}_\iota$ carries the family $y$ into $M$ with loss $a$".

**67. twisted lattice** — `TwistedLattice` — `New/Reduction/Lattices/TwistedLattice.lean:109` (structure) [OPENED]
- Lean: `structure TwistedLattice (V T : Type) [AddCommGroup V] [Module ℂ V] [One T]` with fields `Space : T → Type` (each a complex inner product space); `lift (ξ : T) : V →ₗ[ℂ] Space ξ`; `IsAllowed : ℕ → T → Prop`; `lattice (ξ : T) (ι : PrimePadicIso) : Submodule ι.integers (Space ξ)`; `norm_inner_le_one {ξ : T} (ι : PrimePadicIso) (hξ : IsAllowed ι.prime ξ) : ∀ φ ∈ lattice ξ ι.conj, ∀ φ' ∈ lattice ξ ι, ‖ι.iso ⟪φ, φ'⟫_ℂ‖ ≤ 1`; `Coord : Type` (finite); `coord : Space 1 →ₗ[ℂ] Coord → ℂ`; `gramMatrix : Matrix Coord Coord ℚ`; `posDef_gramMatrix : (gramMatrix.map (↑) : Matrix Coord Coord ℂ).PosDef`; `inner_eq (φ φ' : Space 1) : ⟪φ, φ'⟫_ℂ = star (coord φ) ⬝ᵥ gramMatrix.map (↑) *ᵥ coord φ'`.
- Meaning: a family of linear maps $\Theta_\xi : V \to$ inner product spaces indexed by a type $T$ of "twists" with a distinguished element 1; a relation "ξ is allowed at $l$"; integral vectors at each $\iota$ in each space; rational coordinates on the space of the trivial twist.
- Write: "twisted lattice $L$ on $V$ with twists $T$"; "$\Theta_\xi$ (`L.lift ξ`)"; "ξ is allowed at $l$". In this abstract structure "twist" is an element of $T$, not a `D.Twist`.

**68. integral vectors** — `TwistedLattice.integralVectors` — `New/Reduction/Lattices/TwistedLattice.lean:146` (def) [OPENED]
- Lean: `def integralVectors (ι : PrimePadicIso) : Submodule ι.integers V := ⨅ (ξ : T) (_ : L.IsAllowed ι.prime ξ), (L.lattice ξ ι).comap ((L.lift ξ).restrictScalars ι.integers)`
- Meaning: the $y \in V$ with $\Theta_\xi y$ integral at $\iota$ for every $\xi$ allowed at the prime of $\iota$ (`mem_integralVectors`, :150).
- Write: "the vectors of $V$ integral at $\iota$".

**69. index** — `TwistedLattice.IndexLe` — `New/Reduction/Lattices/TwistedLattice.lean:159` (def) [OPENED]
- Lean: `def IndexLe (y : S → V) (δ : ℝ) : Prop := ∃ e : ℕ → ℝ, (∀ l : ℕ, 0 ≤ e l) ∧ (∀ U : Finset ℕ, (∀ l ∈ U, l.Prime) → ∑ l ∈ U, e l * log l ≤ δ) ∧ ∀ ι : PrimePadicIso, ∃ u : Matrix S S ι.integers, ι.Carries u y (L.integralVectors ι) (e ι.prime)`
- Meaning: there are $e_l \ge 0$ with $\sum_{l\in U}e_l\log l \le \delta$ over every finite set $U$ of primes, and for every $\iota \mid l$ a matrix over $\mathcal{O}_\iota$ that carries $y$ into the integral vectors at $\iota$ with loss $e_l$.
- Write: "the family $y$ has index at most $\delta$".

**70. covolume** — `TwistedLattice.CovolumeLe` :275, with `conjCoord` :265, `normSqAt` :269, `conjAut` :103 — `New/Reduction/Lattices/TwistedLattice.lean` (def) [OPENED]
- Lean: `def conjCoord (σ : ℂ ≃+* ℂ) (y : V) : L.Coord → ℂ := σ ∘ L.coord (L.lift 1 y)`; `def normSqAt (y : V) (σ : ℂ ≃+* ℂ) : ℝ := (star (L.conjCoord σ y) ⬝ᵥ L.gramMatrix.map (↑) *ᵥ L.conjCoord σ y).re`; `def CovolumeLe (y : S → V) (c : ℝ) : Prop := ∀ σ : ℂ ≃+* ℂ, ‖(formGram (L.gramMatrix.map (↑)) (L.conjCoord σ ∘ y)).det‖ ≤ exp c`; `abbrev conjAut (σ : ℂ ≃+* ℂ) : ℂ ≃+* ℂ := (starRingAut.trans σ).trans starRingAut`. `formGram G v` is the matrix of the products `star (v i) ⬝ᵥ G *ᵥ v k` (`Lib/General/LinearAlgebra/GramDeterminant.lean:100`).
- Meaning: for every automorphism $\sigma$ of $\mathbb{C}$, the Gram determinant of the coordinate vectors $\sigma(\Theta_1y_i)$, formed with the rational Gram matrix, has absolute value at most $e^c$.
- Write: "the family $y$ has covolume at most $c$"; "$\|\Theta_1y\|_\sigma^2$ (`L.normSqAt y σ`)".

**71. Z(ξ)** — `TwistedLattice.volume` — `New/Reduction/Lattices/TwistedLattice.lean:353` (def) [OPENED]
- Lean: `def volume (ξ : T) : ℂ := (L.lift ξ).normDet ^ 2` (here `V` is a finite-dimensional inner product space).
- Meaning: the square of `normDet` of $\Theta_\xi$; `volume_eq_det_adjoint_comp` (:359): if `L.Space ξ` has finite dimension, it equals $\det(\Theta_\xi^*\Theta_\xi)$.
- Write: "$Z(\xi)$". The source's comments say "volume"; the word here is "determinant".

**72. colength divides** — `ColengthDvd` — `New/Reduction/Lattices/Colength.lean:34` (def) [OPENED]
- Lean (`M N : Submodule O V`, `z : O`, `O` a commutative ring): `def ColengthDvd : Prop := ∀ (n : ℕ) (Φ : Fin n → V), (∀ k : Fin n, Φ k ∈ M) → ∃ m : Matrix (Fin n) (Fin n) O, det m ∣ z ∧ ∀ i : Fin n, ∑ k : Fin n, m i k • Φ k ∈ N`
- Meaning: every finite family in $M$ is carried into $N$ by a square matrix whose determinant divides $z$. $N \le M$ is not required.
- Write: "the colength of $N$ in $M$ divides $z$ (in the sense of `ColengthDvd`)".

**73. onto up to colength** — `IsOntoUpToColength` — `New/Reduction/Lattices/Colength.lean:104` (def) [OPENED]
- Lean: `def IsOntoUpToColength (p : O) (M : Submodule O V) (n : ℕ) (y : End O V) (c : ℝ) : Prop := M.map y ≤ M ∧ ∃ l : ℕ, l ≤ c ∧ ColengthDvd M (M.map y ⊔ p ^ n • M) (p ^ l)`
- Write: "$y$ keeps $M$ and is onto on $M$ modulo $p^n$ up to a colength dividing $p^l$ for some $l \le c$".

## 7. Prime sums and amounts

**74. Λ_K, the weight of the prime sums** — `lambdaKResidueClass` — `New/Reduction/Zeros/PrimeError.lean:45` (def) [OPENED]
- Lean (`d : ℕ`, `[Fact d.Prime]`, `q : ℕ` section variables): `def lambdaKResidueClass (n : ℕ) : ℝ := residueClass (1 : ZMod q) n * (1 - chiK d n)`; `residueClass` is Mathlib's `ArithmeticFunction.vonMangoldt.residueClass` (the file opens `ArithmeticFunction`; section 13), not `Lib/SiegelWeil/OneVector/ResidueClasses.lean:53`.
- Meaning: $\Lambda(n)(1 - \chi_K(n))$ if $n \equiv 1 \bmod q$, and 0 otherwise. `lambdaKResidueClass_eq_ite` (`New/Reduction/PrimeSums.lean:38`) writes it by cases.
- Write: "$\Lambda_K(n) = \Lambda(n)(1-\chi_K(n))$" for $q = 1$; "$\lambda_q(n)$" for general $q$.

**75. R_q, the remainder of the prime sum** — `primeRemainder` :65, `lambdaKSum` :49, `logDerivMean` :56 — `New/Reduction/Zeros/PrimeError.lean` (def) [OPENED]
- Lean: `def lambdaKSum (r : ℕ) (y : ℝ) : ℝ := (∑ n ∈ Icc 1 ⌊y⌋₊, lambdaKResidueClass d q n / n * n ^ r) / y ^ r`; `def logDerivMean [NeZero q] (s : ℂ) : ℂ := (∑ ψ : DirichletCharacter ℂ q, (logDeriv (entireL (quadTwist ψ d)) s - logDeriv (entireL ψ) s) - 1) / φ q`; `def primeRemainder [NeZero q] (x : ℝ) : ℝ := lambdaKSum d q 0 x - lambdaKSum d q 1 x - x.log / φ q - re (logDerivMean d q 1)`.
- Meaning: $R_q(x) = \sum_{1\le n\le\lfloor x\rfloor}\lambda_q(n)\left(\tfrac1n - \tfrac1x\right) - \tfrac{\log x}{\varphi(q)} - c_q$, with $c_q = \mathrm{Re}\,G_q(1)$ and $G_q(s) = \left(\left(\sum_\psi\left(\tfrac{d}{ds}\log L^{\mathrm{ent}}(s,\psi\chi_K) - \tfrac{d}{ds}\log L^{\mathrm{ent}}(s,\psi)\right)\right) - 1\right)/\varphi(q)$; the $-1$ is outside the sum over ψ. For $x = 0$ the divisions are Lean's (`1/0 = 0`); `⌊x⌋₊` is 0 for negative $x$.
- Write: "$R_q(x)$ (`primeRemainder d q x`)", "$c_q$", "$c_1$ for $q = 1$".

**76. prime sum s_fin** — `Data.primeSum` — `New/Reduction/Data/AdmissibleData.lean:251` (def) [OPENED]
- Lean: `def primeSum (y : ℝ) (σ : D.Φ) : ℝ := ∑ ν ∈ Finset.Icc 1 D.a, lambdaKResidueClass P.d 1 ν * (y / ν - D.weight (D.placeOfInt (-ν) * σ))⁺`
- Meaning: $s_{\mathrm{fin}}(y,\sigma) = \sum_{1\le\nu\le a}\Lambda_K(\nu)\,(y/\nu - \kappa(-\nu\sigma))_+$, where $-\nu\sigma$ is the product of $\sigma$ with the place named by $-\nu$ (entry 10: the identity place if $(\nu,q_1) \ne 1$).
- Write: "the prime sum $s_{\mathrm{fin}}(y,\sigma)$".

**77. direction amount h_dir** — `Data.directionAmount` — `New/Reduction/Data/AdmissibleData.lean:264` (def) [OPENED]
- Lean: `def directionAmount : ℝ := ∑ σ : D.Φ, (D.jetSize (D.weight σ) - D.primeSum (D.weight σ) σ)`
- Meaning: $h_{\mathrm{dir}} = \sum_\sigma\left(s_\infty(\kappa(\sigma)) - s_{\mathrm{fin}}(\kappa(\sigma),\sigma)\right)$ over all infinite places.
- Write: "the direction amount $h_{\mathrm{dir}}$" (the cost of one idle direction).

**78. main amount h_main** — `Data.mainAmount` — `New/Reduction/PrimeSums.lean:62` (def) [OPENED]
- Lean: `def mainAmount : ℝ := D.m * D.k * D.directionAmount`
- Write: "the main amount $h_{\mathrm{main}} = m\,k\,h_{\mathrm{dir}}$".

**79. expected value s_main** — `Data.mainPrimeSum` — `New/Reduction/PrimeSums.lean:68` (def) [OPENED]
- Lean: `def mainPrimeSum : ℝ := D.a * (log D.a - (∑ τ : D.Φ, log (D.weight τ)) / D.f + (logDerivMean P.d 1 1).re)`
- Meaning: $s_{\mathrm{main}} = a\left(\log a - \log\bar\kappa + c_1\right)$.
- Write: "the expected value $s_{\mathrm{main}}$".

**80. total remainder rem** — `Data.totalRemainder` — `New/Reduction/PrimeSums.lean:73` (def) [OPENED]
- Lean: `def totalRemainder : ℝ := ∑ τ ∈ D.aPlaces, (D.primeSum D.a τ - D.mainPrimeSum)`
- Meaning: $\mathrm{rem} = \sum_{\tau\in\Phi_a}\left(s_{\mathrm{fin}}(a,\tau) - s_{\mathrm{main}}\right)$.
- Write: "the total remainder $\mathrm{rem}$".

**81. local prime sum, its total, gain** — `Data.localPrimeSum` :72, `Data.localPrimeSumTotal` :78, `Data.gain` :83 — `New/UpperBound/Size/ShortColumns.lean` (def; `p : ℕ` a section variable) [OPENED]
- Lean: `def localPrimeSum (y : ℝ) (σ : D.Φ) : ℝ := piPrimeValuation P.d p * ∑' e : ℕ, if e ∈ positivePartnerExponents P.d p then (y / p ^ e - D.weight (D.placeOfInt (-p ^ e) * σ))⁺ else 0`; `def localPrimeSumTotal : ℝ := ∑ σ : D.Φ, D.localPrimeSum p (D.weight σ) σ`; `def gain : ℝ := D.m * (∑ τ ∈ D.aPlaces, D.localPrimeSum p D.a τ + D.k * D.localPrimeSumTotal p)`. With `piPrimeValuation (d p : ℕ) : ℝ := if p = d then 1 / 2 else 1` (`Lib/CM/FormalGroup/PrimeNotation.lean:74`), `positivePartnerExponents d p = {e | 0 < e ∧ e ∈ partnerExponents d p}` (:167) and `partnerExponents d p = {e | p = d ∨ chiK d p = -1 ∧ Odd e}` (:163).
- Meaning: $s_p(y,\sigma) = v(\pi_p)\sum_{e\in I_p}(y/p^e - \kappa(-p^e\sigma))_+$ with $v(\pi_p) = 1/2$ for $p = d$ and 1 otherwise, $I_p$ = all $e \ge 1$ if $p = d$, the odd $e$ if $\chi_K(p) = -1$, empty otherwise; $F(p) = \sum_\sigma s_p(\kappa(\sigma),\sigma)$; $\mathrm{gain}(p) = m\left(\sum_{\tau\in\Phi_a}s_p(a,\tau) + k\,F(p)\right)$. The sum over $e$ is an infinite sum (`∑'`).
- Write: "the local prime sum $s_p(y,\sigma)$", "$F(p)$", "the gain at $p$".

**82. gain exponent, c_B** — `Data.gainExponent` :89, `Data.invGainFactor` :93, `Data.divisibilityError` :41 — `New/Reduction/ShortAndEnough.lean` (def) [OPENED; the error is a choice]
- Lean: `def gainExponent (l : ℕ) : ℤ := ⌊D.gain l - D.divisibilityError l⌋`; `def invGainFactor : ℚ := ∏ l ∈ D.smallNonsplitPrimes ∪ {D.N}, (l : ℚ) ^ (-D.gainExponent l)`; `def divisibilityError : ℕ → ℝ := D.exists_err_gaugeLe_compositeLift.choose`; `abbrev smallNonsplitPrimes : Finset ℕ := {p ∈ range ⌈D.x₁⌉₊ | Nat.Prime p ∧ chiK P.d p ≠ 1}` (`New/UpperBound/Size/Estimates.lean:51`).
- Meaning: $g_l = \lfloor\mathrm{gain}(l) - \mathrm{err}_l\rfloor$ with $\mathrm{err}_l$ a choice from `exists_err_gaugeLe_compositeLift` (not opened); $c_B = \prod l^{-g_l}$ over the primes $l < x_1$ with $\chi_K(l) \ne 1$ and over $l = N$; a rational number.
- Write: "$g_l$", "$c_B$", "the errors $\mathrm{err}_l$ (a choice with the properties of `D.exists_err_gaugeLe_compositeLift`)".

**83. denominator budget** — `Data.denominatorBudget` — `New/Determinant/Twist/FitTwists.lean:153` (abbrev) [OPENED]
- Lean: `noncomputable abbrev denominatorBudget : ℝ := D.errorUnit / (D.m * D.k)`
- Write: "the denominator budget $f\,a\,(\log b)^3/(mk)$".

**84. clearing bound β_ℓ** — `Selmer.clearingBound` (written `clearingBound`) — `New/Congruences/FirstOrder/TraceRelations.lean:128` (def) [PART]
- Lean: `noncomputable def clearingBound : NNReal := localDefectBound D ℓ + (1 + 2 * D.t) * twistError ℓ D + (denominatorError D ℓ).toNNReal + padicValNat ℓ D.chosenGroupOrder`
- Meaning: a non-negative real for each prime ℓ; its three named summands were not opened.
- Write: "the clearing bound $\beta_\ell$".

**85. exceptional prime** — `Data.IsExceptional` :118, with `Data.IsPlusMinusOneModLifts` :91, `Data.ceilLogLifts` :99, `Data.o₀` :113, `Data.IsSmallNonsplit` :87 — `New/UpperBound/Size/ShortColumns.lean` (def; `p : ℕ`) [OPENED]
- Lean: `def IsExceptional : Prop := chiK P.d p = -1 ∧ ¬D.IsPlusMinusOneModLifts p ∧ Odd (D.o₀ p) ∧ D.o₀ p ≤ D.ceilLogLifts p`; `def IsPlusMinusOneModLifts : Prop := D.m ∣ p - 1 ∨ D.m ∣ p + 1`; `def ceilLogLifts : ℕ := p.clog D.m`; `def o₀ : ℕ := orderOf (P.placeClass ⟨towerDeg D.towerExp, rfl⟩ (D.placeOfInt (-p)))`; `abbrev IsSmallNonsplit : Prop := p < D.x₁ ∧ chiK P.d p ≠ 1`.
- Meaning: $\chi_K(p) = -1$; $m \nmid p-1$ and $m \nmid p+1$ (natural-number $p - 1$); the order $o_0$ of the class modulo $q_0$ of the place named by $-p$ is odd and at most $\lceil\log_p m\rceil$. The definition does not assume $p$ prime.
- Write: "$p$ is exceptional (`D.IsExceptional p`)", with the four conditions when first used.

**86. marked set, full mark** — `Data.IsMarked` :57, `Data.IsFullMark` :69, `inducedPlace` :53 — `New/UpperBound/Divisibility/MarkedPrimes.lean` (structure) [OPENED; the section variables `p`, `Λ` and the `PadicPlace` in scope were not printed]
- Lean: `IsMarked`: `star_notMem : ∀ l ∈ Λ, star l ∉ Λ`; `isExceptional : D.IsExceptional p`; `induced_by_aPlace : ∀ l ∈ Λ, ∃ τ ∈ D.aPlaces, inducedPlace τ = l`; `isSmallNonsplit : D.IsSmallNonsplit p`. `IsFullMark extends D.IsMarked Λ` with `mem_or_star_mem : ∀ τ ∈ D.aPlaces, inducedPlace τ ∈ Λ ∨ star (inducedPlace τ) ∈ Λ`. `def inducedPlace (σ : D.Φ) : FinPlace D.E := placeOfEmb (ιₚ.comp (Φ σ))`.
- Write: "$\Lambda$ is a marked set of primes of $E$ (for the exceptional prime $p < x_1$)"; "full mark". Here Λ is a set of places, not the von Mangoldt function.

## 8. Labels, index types, spaces, target forms

**87. label** — `IsLabel` — `Lib/LocalGL/Green/TauFunctions.lean:153` (def) [OPENED]
- Lean: `def IsLabel : Prop := c.Monic ∧ Squarefree c ∧ c.natDegree = r ∧ c.coeff 0 ≠ 0` (`c` a polynomial over a field `k`, `r : ℕ`).
- Write: "label of degree $r$ over $k$: a monic squarefree polynomial of degree $r$ with non-zero constant term".

**88. idempotent of a label, of a tuple** — `labelIdem` (`Lib/LocalGL/Green/TauFunctions.lean:171`), `tupleIdem` (`Lib/LocalGL/Green/LabelCharacters.lean:490`) (def) [OPENED; `labelChar`, `faithfulChar`, `piTensorElem` not opened]
- Lean: `def labelIdem : MonoidAlgebra ℂ (GL n k) := let Ξ := (labelChar (faithfulChar k) c).evalGL (n := n); if IsLabel (Fintype.card n) c then groupAlgElem fun g ↦ Ξ 1 / Nat.card (GL n k) * starRingEnd ℂ (Ξ g) else 0`; `noncomputable def tupleIdem : MonoidAlgebra ℂ ((i : ι) → GL n (k i)) := piTensorElem fun w ↦ labelIdem n (c w)`.
- Meaning: $e_c = \sum_g\frac{\Xi_c(1)}{|G|}\overline{\Xi_c(g)}\,g$ in $\mathbb{C}[GL_n(k)]$ if $c$ is a label of degree $|n|$, and 0 otherwise; the product over a tuple.
- Write: "the element $e_c$ of the group algebra (`labelIdem`)". That it is an idempotent is a lemma, not part of the definition.

**89. primitive polynomial** — `IsPrimitivePolynomial` — `New/UpperBound/Objects/LabelsAndIndexTypes.lean:54` (def) [OPENED]
- Lean (`k` a finite field): `def IsPrimitivePolynomial (r : ℕ) (c : k[X]) : Prop := IsLabel r c ∧ Irreducible c ∧ ∃ ξ : AlgebraicClosure k, c.aeval ξ = 0 ∧ IsPrimitiveRoot ξ (Nat.card k ^ r - 1)`
- Write: "primitive label of degree $r$: an irreducible label with a root of order $|k|^r - 1$".

**90. allowed polynomial** — `IsAllowedPolynomial` — `New/UpperBound/Objects/LabelsAndIndexTypes.lean:122` (def) [OPENED]
- Lean: `def IsAllowedPolynomial (M r : ℕ) (c : k[X]) : Prop := IsLabel r c ∧ ∀ x : k, x ^ M = 1 → ¬c.IsRoot x`
- Write: "allowed label for $M$: a label with no root $x \in k$ with $x^M = 1$". Here $M$ is a parameter (in use, $q_2$), not the principal level.

**91. good tuples, good families** — `goodTuples` :143, `Data.goodTupleFamilies` :351 — `New/UpperBound/Objects/LabelsAndIndexTypes.lean` (def) [OPENED]
- Lean: `noncomputable def goodTuples (M r : ℕ) : Finset (∀ w : ι, (k w)[X]) := {c ∈ Fintype.piFinset fun w ↦ monicsOfDegree (k w) r | (∀ w : ι, IsAllowedPolynomial M r (c w)) ∧ ∃ w : ι, IsPrimitivePolynomial r (c w)}`; `goodTupleFamilies := (piFinset fun _ ↦ goodTuples (P.q₂ D.towerExp) (card D.RowIndex)).map (Equiv.piCurry …).symm.toEmbedding`.
- Meaning: tuples of monic polynomials of degree $r$, all allowed for $M$, at least one primitive; a good family has, for each of $p_0$ and $p_1$, a good tuple (for $M = q_2$, degree $\#$`D.RowIndex` $= r$) over the chosen places above it.
- Write: "good tuple", "good family of labels".

**92. the finite group Ḡ and e₀** — `Data.chosenGL` :341, `Data.e₀` :376 — `New/UpperBound/Objects/LabelsAndIndexTypes.lean` [OPENED]
- Lean: `abbrev chosenGL : Type := ∀ x : (i : Fin 2) × D.ChosenPlace i, GL D.RowIndex (ResField (D.chosenPlace x))`; `def e₀ : MonoidAlgebra ℂ (…) := ∑ c ∈ D.goodTupleFamilies, tupleIdem D.RowIndex c`.
- Meaning: $\bar G = \prod_w GL_r(\mathbb{F}_w)$ over the chosen places above $p_0, p_1$; $e_0$ is the sum of the elements $e_c$ over the good families.
- Write: "$\bar G$ (`D.chosenGL`)" and "$e_0$". The comments also write 𝖦.

**93. index types** — `New/UpperBound/Objects/LabelsAndIndexTypes.lean` [OPENED]
- `BlockIndex` :180: `def BlockIndex (S T : Type) : ℕ → Type | 0 => S | j + 1 => BlockIndex S T j ⊕ T` ($S$ and $j$ copies of $T$).
- `Data.InitIndex` :250: `abbrev InitIndex : Type := Fin (D.n j - 1)`.
- `Data.X` :254: `abbrev X : Type := D.InitIndex j ⊕ Unit` (index set of a basis of $X_j$; $n_j$ elements when $n_j \ge 1$).
- `Data.shape` :258: `abbrev shape : Shape where ϱ := D.ϱ; κ := D.X 0; k₀ := Sum.inr ()`, with `Shape` at `Lib/General/Groups/BesselGroups.lean:40` (fields `ϱ : ℕ`, `κ : Type`, …, `k₀`).
- `Data.RowIndex` :266: `def RowIndex : Type := D.shape.BesselIndex` (index set of a basis of $Y_0$: $e_1,\dots,e_\varrho$, the indices of $X_0$, a middle vector $z$, $e_1^*,\dots,e_\varrho^*$, by the docstring of `Shape.BesselIndex`, `BesselGroups.lean:94`).
- `Data.Y` :270: `abbrev Y : Type := BlockIndex D.RowIndex (Fin D.t) j` (index set of $Y_j$).
- `Data.basisNumber` :290: `def basisNumber : D.RowIndex ≃ Fin D.r := equivFinOfCardEq D.card_rowIndex` (a chosen numbering).
- Write: "the index set of $X_j$ (`D.X j`)", "of $Y_j$ (`D.Y j`)", "of $Y_0$ (`D.RowIndex`)". Note that `D.X j` and `D.Y j` are index types, not the spaces.

**94. doubled parameter and signs on W_j** — `Data.paramW` :297, `Data.signsW` :328 — `New/UpperBound/Objects/LabelsAndIndexTypes.lean` (def; `τ : D.Φ`, `j : ℕ` section variables) [OPENED]
- Lean: `def paramW (i : D.RowIndex) : ℤ := 2 * D.targetParameter τ (D.basisNumber i)`; `def signsW (i : D.RowIndex) : ℤˣ := if D.posRank j ≤ D.basisNumber i then (-1 : ℤˣ) else 1`.
- Meaning: twice the target parameter; signs $+1$ on the first $k+j-1$ basis numbers and $-1$ on the others.
- Write: "the doubled parameter $2\varsigma_\tau$ (`D.paramW τ`)", "the signs of $W_j$".

**95. hermitian space with a point** — `Space` — `Lib/Adelic/Unitary/Defs.lean:498` (structure) [OPENED]
- Lean: `structure Space (n : Type*) [Fintype n] [DecidableEq n] (s : n → ℤˣ)` with `J : Matrix n n E`; `x : GL n (𝔸 E)`; `gram_point : x.1ᴴ * J.map toAdele * x.1 = stdForm E s`.
- Meaning: a matrix $J$ over $E$ and an adelic point $x$ with $x^HJx$ equal to the standard form of signs $s$ (by the docstring: $\mathrm{diag}(s)$ at the infinite places and 1 at the finite places; `stdForm` not opened).
- Write: "a hermitian space $(J, x)$ with signs $s$ (a `Space`)".

**96. Y_j** — `Data.spaceY` — `New/UpperBound/Objects/Rows.lean:244` (def) [DOC: a choice]
- Lean: `def spaceY : Space D.E (D.Y j) (D.signsY j) := (D.exists_space_isStd_of_le_and_gram_eq_of_lt j).choose`
- Meaning: a choice. Properties: `spaceY_gram_eq` (:254): for $j < m$, `(D.spaceY j).J = gradedGram (D.indexEquivY j hj) (D.N : D.E)`; others named in the docstring: `isStd_spaceY_of_le`, `exists_spaceY_xFin_eq` (not opened). `gradedGram` (`Lib/Weil/Periods/Grading.lean:85`): identity on $X$; string vectors $a, b$ with $a + b = s - 1$ pair to 1, or to $-N$ if $a = b$.
- Write: "the space $Y_j$ (`D.spaceY j`), a choice with the properties …". Never give a formula for it.

**97. signs and parameter of Y_j** — `Data.signsY` :143, `Data.paramY` :147 — `New/UpperBound/Objects/Parameters.lean` (def) [PART]
- Lean: `def signsY (j : ℕ) : D.Y j → ℤˣ := D.gridSigns false 0 0 j`; `def paramY (j : ℕ) : D.Φ → D.Y j → ℤ := D.gridParam false 0 0 j`. `gridParam` is at :97 (quoted in part in section 14); `gridSigns` (:88) not opened.
- Write: "the signs of $Y_j$", "the doubled parameter of $Y_j$".

**98. W_j** — `Data.spaceW` — `New/UpperBound/Objects/Rows.lean:274` (abbrev) [OPENED]
- Lean: `abbrev spaceW : Space D.E D.RowIndex (D.signsW j) := signedSpace D.E (D.signsW j)`; `signedSpace` (`Lib/Adelic/Unitary/ComponentsAndBlockSums.lean:524`) has `J := diagonal fun i ↦ s i`.
- Meaning: the diagonal hermitian space of rank $r$ with the signs of entry 94.
- Write: "the space $W_j$".

**99. type kernel, form of a type** — `typeKernel` (`Lib/Adelic/AutomorphicForms/Basic.lean:68`), `Space.IsForm` (:125), `Space.Form` (:230) [PART]
- Lean: `abbrev typeKernel (l : NumberField.InfinitePlace E → n → ℤ) (s : n → ℤˣ) (x : GInf E s) : ℂ := ∏ w : NumberField.InfinitePlace E, dsKernel (l w) (x w)`; `structure IsForm extends V.IsAutomorphic F where bounded : ∃ C : ℝ, ∀ g : G E s, ‖F g‖ ≤ C; realConv_eq : Integrable e → realConv e F = F`; `def Form : Type := V.formSubmodule e`.
- Meaning: a function on $G_\infty$ built from doubled parameters; a form of type $e$ is automorphic, bounded and, if $e$ is integrable, fixed by right convolution with $e$.
- Write: "form of type $e$ on $V$"; "the type kernel $e_\lambda$ of the doubled parameter $l = 2\lambda$".

**100. level, forms of a level** — `levelOf` (`Lib/Adelic/Unitary/CongruenceLevels.lean:259`), `levelSpace` (`Lib/Adelic/Hecke/Basic.lean:63`), `stdLevel` (`Lib/Adelic/Unitary/Defs.lean:228`) (def) [OPENED]
- Lean: `def levelOf (w : ι → FinPlace E) (H : Subgroup (∀ i : ι, GL n (ResField (w i)))) : Subgroup (Gf E n) := (H.comap (reduceFamily w)).map (stdLevel E n).subtype`; `def levelSpace (χ : K →* A := 1) : Submodule A W` with carrier `{v : W | ∀ k : K, π k v = χ k • v}`; `def stdLevel : Subgroup (Gf E n) := (intGL n (Ô E)).subgroupOf (U 1)`.
- Meaning: the elements of $K_0$ whose reductions at the places $w_i$ lie in $H$; the vectors on which $K$ acts through χ; $K_0 = G_f \cap GL_n(\hat{\mathcal{O}})$.
- Write: "the level cut out by $H$ at the places $w_i$"; "$K_0$"; "principal level at the $w_i$" for $H = \bot$.

**101. forms of principal level** — `Data.principalForms` :281, `Data.principalRep` :287 — `New/UpperBound/Objects/Rows.lean` [OPENED]
- Lean (`{s : D.RowIndex → ℤˣ}`; `V` a `Space D.E D.RowIndex s`, its binder not printed): `abbrev principalForms : Submodule ℂ (V.Form (typeKernel D.paramW s)) := levelSpace (V.formRep (typeKernel D.paramW s)) (levelOf D.chosenPlace ⊥) (MonoidHom.comp 1 (levelOf.reduction D.chosenPlace ⊥))`; `def principalRep : Representation ℂ D.chosenGL (D.principalForms V) := levelRep (V.formRep (typeKernel D.paramW s)) 1 (MonoidHom.id D.chosenGL) (by simp)`.
- Meaning: the forms on $V$ of the type of the doubled parameter `D.paramW` that are fixed by the principal level at the chosen places; $\bar G$ acts on them.
- Write: "the forms of principal level on $V$ (`D.principalForms V`)".

**102. good form** — `Data.goodForms` — `New/UpperBound/Objects/Rows.lean:292` (def) [OPENED]
- Lean: `def goodForms : Submodule ℂ (D.principalForms V) := ((D.principalRep V).asAlgebraHom D.e₀).range`
- Meaning: the image of $e_0$ acting on the forms of principal level on $V$.
- Write: "good form on $V$".

**103. target form** — `Data.targetForms` :296, `Data.targetDim` :300 — `New/UpperBound/Objects/Rows.lean` (abbrev) [OPENED]
- Lean: `abbrev targetForms : Submodule ℂ (D.principalForms (D.spaceY 0)) := D.goodForms (D.spaceY 0)`; `abbrev targetDim : ℕ := Module.finrank ℂ D.targetForms`.
- Meaning: the good forms on $Y_0$, and their dimension.
- Write: "target form"; "the dimension $\dim$ of the target forms (`D.targetDim`)". The comments say "row" and write $d$ for the dimension; do not.

**104. level places of a tame character** — `LevelPlaces` (`Lib/Adelic/AutomorphicForms/PAdicGauge.lean:346`, structure), `Data.levelPlaces` (`New/UpperBound/Objects/Rows.lean:90`, def), `Data.twistModulus` (:109) [OPENED]
- Lean: `LevelPlaces` fields `ChosenIndex TwistIndex : Type` (finite), `chosenPlace : ChosenIndex → FinPlace E`, `twistPlace : TwistIndex → FinPlace E`, `apart : IsConjApart (chosenPlace ⊕ᵥ twistPlace)`; `IsConjApart` (`Lib/Adelic/Unitary/CongruenceLevels.lean:246`): `injective : w.Injective`, `star_ne (i j : ι) : star (w i) ≠ w j`. `def levelPlaces : LevelPlaces D.E where ChosenIndex := (i : Fin 2) × D.ChosenPlace i; TwistIndex := ϑ.Q; chosenPlace := D.chosenPlace; twistPlace := (↑); apart := …` (`ϑ : D.TameChar`).
- Meaning: two finite families of finite places, pairwise distinct and none conjugate to a member; for ϑ: the chosen places and the places of $Q$.
- Write: "the level places of $\vartheta$".

**105. descent pair** — `DescentPair` (`New/UpperBound/Objects/AuxiliaryPair.lean:172`, structure), `Data.descentPair` (`New/UpperBound/Objects/Rows.lean:309`, def) [OPENED for the fields quoted]
- Lean: `structure DescentPair extends LevelPlaces E` (parameters `E r n`) with `signs : r → ℤˣ`; `W : Space E r signs`; `incl : r ↪ n`; `numbering : r → ℕ`; `colsPlus colsMinus : InfinitePlace E → ℕ → ℕ`; `u1Char : AutChar E`; `weight : InfinitePlace E → ℤ`; `tamePart : ∀ w : FinPlace E, MulChar (ResField w) ℂ`; `hasWeight : u1Char.HasWeight weight tamePart`; `tame_eq_one : ∀ w : FinPlace E, w ∉ toLevelPlaces.places → tamePart w = 1`; `rank_lt : card r < card n`. For the data: `def descentPair : DescentPair D.E D.RowIndex (D.RowIndex ⊕ Fin D.t)` with `toLevelPlaces := D.levelPlaces ϑ`, `signs := D.signsW j`, `W := D.spaceW j`, `incl := Function.Embedding.inl`, `u1Char := D.liftChar ϑ j`, and `numbering`, `colsPlus`, `colsMinus` as at :314–319 (fields after :320 not read).
- Meaning: the data of one lift $W \to V$ with $V$ the standard definite space on the larger index set; for the data, lift $j$ from $W_j$ (rank $r$) to rank $r + t$ with the character $\mu_j^0\vartheta$.
- Write: "descent pair"; "the descent pair of lift $j$ for $\vartheta$ (`D.descentPair ϑ j`)". The file name and comments say "auxiliary pair"; do not. Predicate `DescentPair.FitsParams` (:704, [PART]): the doubled parameter on $W$ fits the pair.

## 9. Source forms, chains, composite lift, Poincaré map

**106. algebraic forms** — `AlgForm` :112, `algFormRep` :117 — `Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms.lean` (abbrev) [PART]
- Lean: `abbrev AlgForm : Submodule ℂ (Gf E n → WeylIndex n κ → ℂ) := SmoothForm (stdSpace E n).embFin (weightRep κ e (stdSpace E n))`.
- Meaning (docstring): functions φ on the finite adelic unitary group of the standard definite space with $\varphi(\gamma g) = \rho(\gamma)\varphi(g)$ for rational γ and open stabiliser under right translation; the weight is the pair (κ, e): κ gives the number of columns of each height at each place, $e$ the power of the determinant.
- Write: "algebraic form of weight $(\kappa, e)$ on the standard space of index set $n$". Here κ is a column count, not the weight of a place: write "column counts $c$" if both occur.

**107. finite adelic unitary group, unitary group** — `Gf` :185, `G` :238, `GInf` :234 — `Lib/Adelic/Unitary/Defs.lean`; `U` — `Lib/General/Groups/CongruenceSubgroups.lean:302` [OPENED]
- Lean: `def U (J : Matrix n n R) : Subgroup (GL n R)` with carrier `{g : GL n R | g.1ᴴ * J * g.1 = J}`; `def Gf : Type _ := ↥(U (1 : Matrix n n (𝔸f E)))`; `abbrev GInf : Type _ := InfinitePlace E → USign s`; `abbrev G : Type _ := GInf E s × Gf E n`.
- Write: "$U(J)$", "$G_f$", "$G_\infty$", "$G = G_\infty \times G_f$". A point `g : Gf` used in `G` is read as `(1, g)`.

**108. weight on X_j** — `Data.columnCount` :53, `Data.lastEntry` :71, `Data.firstRowExcess` :141, `twiceBlockEntry` :101, `Data.paramX` :146, `Data.weightX` :169 — `New/UpperBound/Objects/Weights.lean` (def) [OPENED]
- Lean: `def columnCount (τ : D.Φ) (h : ℕ) : ℕ := if h = 1 then (if τ ∈ D.aPlaces then D.a else 0) else if h = D.k then D.liftWeight 1 τ - (D.k + D.t + 1) / 2 else if D.k < h ∧ D.t + 1 ∣ h - D.k then D.gap - (D.t + 1) else 0`; `def lastEntry (j : ℕ) (τ : D.Φ) : ℤ := if j = 0 then 0 else (D.n (j - 1) / 2 - D.liftWeight j τ : ℤ)`; `def firstRowExcess (τ : D.Φ) : ℕ := if τ ∈ D.aPlaces then D.a else 0`; `def twiceBlockEntry (n p : ℕ) : ℤ := n - 1 - 2 * p`; `def paramX (τ : D.Φ) (p : ℕ) : ℤ := if p < D.k then twiceBlockEntry D.k p + if p = 0 then 2 * (D.firstRowExcess τ : ℤ) else 0 else twiceBlockEntry (D.t + 1) ((p - D.k) % (D.t + 1)) - 2 * D.liftWeight ((p - D.k) / (D.t + 1) + 1) τ`; `def weightX (j : ℕ) (τ : D.Φ) (p : ℕ) : ℤ := (D.paramX τ p - twiceBlockEntry (D.n j) p) / 2`.
- Meaning: the number of columns of height $h$ at τ (subtraction of natural numbers); the last entry; the doubled Harish-Chandra parameter of the $X_j$; the highest weight of $X_j$.
- Write: "the column counts `D.columnCount`", "the last entry `D.lastEntry j`", "the doubled parameter of $X_j$", "the highest weight $\mu(X_j)$".

**109. weight on Y_m** — `Data.keptColumns` :77, `Data.columnsY` :82, `Data.weightY` :442, `Data.branchExponent` :562 — `New/UpperBound/Objects/Weights.lean` (def) [OPENED except `sortedParamY` :399]
- Lean: `def keptColumns (h : ℕ) : ℕ := if D.k ≤ h ∧ D.t + 1 ∣ h - D.k then D.reducedHalfGap else 0`; `def columnsY (τ : D.Φ) (h : ℕ) : ℕ := D.keptColumns h + (D.columnCount τ (h + 1) - D.keptColumns (h + 1))`; `def weightY (τ : D.Φ) (p : ℕ) : ℤ := (D.sortedParamY τ p - twiceBlockEntry (D.n D.m - 1) p) / 2`; `def branchExponent (τ : D.Φ) : ℤ := ∑ p ∈ range (D.n D.m), D.weightX D.m τ p - ∑ p ∈ range (D.n D.m - 1), D.weightY τ p`.
- Write: "the column counts `D.columnsY` of the weight on $Y_m$", "the exponent $n_\tau = |\mu(X_m)_\tau| - |\mu(Y_m)_\tau|$ (`D.branchExponent τ`)".

**110. places above N, level of stage j** — `Data.piNPlaces` :593, `Data.levelX` :635 — `New/UpperBound/Objects/Columns.lean`; `Data.chosenLevel` — `New/UpperBound/Objects/LiftChains.lean:465` [OPENED]
- Lean: `def piNPlaces : Finset (FinPlace D.E) := (finite_factors (span_singleton_eq_bot.ne.mpr D.piN_ne_zero)).toFinset`; `abbrev chosenLevel : Subgroup (Gf D.E n) := levelOf (n := n) D.chosenPlace ⊥`; `def levelX : Subgroup (Gf D.E (D.X j)) := D.chosenLevel (n := D.X j) ⊓ (congruenceGL (Ô D.E ∙ algebraMap (NumberField.RingOfIntegers D.E) (𝔸f D.E) D.piN) Sum.inr).subgroupOf (U 1)`.
- Meaning: the primes of $E$ dividing $\pi_N$; the elements of the principal level at the chosen places that satisfy a congruence modulo $\pi_N$ attached to the last index (by the docstring: last row $\equiv (0,\dots,0,1)$; `congruenceGL` not opened).
- Write: "the primes dividing $\pi_N$", "the level `D.levelX j` of stage $j$".

**111. source form** — `Data.SourceForm` :760, `Data.FormX` :764 — `New/UpperBound/Objects/Columns.lean` (abbrev) [OPENED]
- Lean: `abbrev SourceForm := levelSpace (algFormRep D.columnCount (D.lastEntry 0)) (D.levelX 0)`; `abbrev FormX : Submodule ℂ (Gf D.E (D.X j) → WeylIndex (D.X j) D.columnCount → ℂ) := AlgForm (D.X j) D.columnCount (D.lastEntry j)`.
- Meaning: the algebraic forms on the index set of $X_0$ of weight (`D.columnCount`, `D.lastEntry 0`) fixed by `D.levelX 0`; the algebraic forms on $X_j$ of weight (`D.columnCount`, `D.lastEntry j`).
- Write: "source form"; "algebraic form on $X_j$". The comments say "column"; do not. See section 12, item 6, for the weight.

**112. ramified source form** — `Data.ramifiedSourceForms` — `New/UpperBound/Size/ShortColumns.lean:741` (def) [OPENED; `centralRep`, `scalingGenerator` not opened]
- Lean: `def ramifiedSourceForms {P : Parameters} (D : Data P) : Submodule ℂ D.SourceForm := ⨅ w : D.piNPlaces, LinearMap.ker (∑ i ∈ range (D.N - 1), D.centralRep (D.scalingGenerator w) ^ i)`
- Meaning: the source forms killed, for each prime $w \mid \pi_N$, by $\sum_{0\le i<N-1}z_w^i$ for the chosen scaling $z_w$.
- Write: "ramified source form". `D.integralRamified` (`New/Reduction/ShortAndEnough.lean:208`): the ramified source forms integral at every ι.

**113. theta kernel, lift** — `Kernel` :133, `Kernel.lift` :189 — `Lib/Weil/CompactLift/ThetaKernelDefs.lean`; `Space.lift` — `Lib/Weil/DualPair/ThetaLiftConvergence.lean:293` [PART]
- Lean: `structure Kernel (K : Subgroup (Gf E n)) (S : Type*) …` with `ω : Representation ℂ (Gf E n × Gf E n') S`, `jetMap : S →ₗ[ℂ] (WeylIndex n κ → ℂ) →ₗ[ℂ] WeylIndex n' κ → ℂ`, … ; `def Kernel.lift : S →ₗ[ℂ] AlgForm n κ e →ₗ[ℂ] AlgForm n' κ ea`; `def Space.lift (φ : X) (y : G E s → ℂ) (h : G E t) : ℂ := ∫ g : G E s, K.θ (K.ω (g, h) φ) * y g ∂S.quotMeasure`.
- Meaning: the theta lift between definite spaces as a class sum (`Kernel.lift`), and the adelic theta lift as an integral (`Space.lift`).
- Write: "the lift with datum $\Phi$ (a class sum over $\Gamma\backslash G_f$)"; "the adelic theta lift with datum $\varphi$". The word "lift" alone means a theta lift. `Lift` (`Lib/LocalGL/Shintani/CosetDescent.lean:99`) is Shintani lifting; `New/Congruences/Lifting` is $p$-adic Hodge theory.

**114. kernel of lift j+1 on the X_j** — `Data.liftKernel` — `New/UpperBound/Objects/Columns.lean:849` (def) [PART]
- Lean type: `Kernel (D.X j) (D.X (j + 1)) D.columnCount (D.lastEntry j) (D.lastEntry (j + 1)) (D.levelX j) (D.homX j).finitePart` (`ϑ : D.TameChar`, `j : ℕ`).
- Write: "the theta kernel of lift $j + 1$ from $X_j$ to $X_{j+1}$ for $\vartheta$".

**115. chain of lifts** — `chain` — `New/UpperBound/Objects/LiftChains.lean:67` (def); `compUpTo` — `Lib/General/LinearAlgebra/TensorChains.lean:39` [OPENED]
- Lean: `def chain (Φ : (j : ℕ) → S j) : ∀ j : ℕ, AlgForm (n 0) κ (e 0) →ₗ[ℂ] AlgForm (n j) κ (e j) := compUpTo fun j ↦ (k j).lift (Φ j)`; `compUpTo L 0 = id`, `compUpTo L (j+1) = L j ∘ₗ compUpTo L j`.
- Write: "the chain of $j$ lifts with data $\Phi_0,\dots,\Phi_{j-1}$".

**116. translations, glued tensor, chain datum** — `Data.Translations` :867, `Data.gluedTensor` :947, `Data.IsChainDatum` :960, `Data.IsWeakChainDatum` :1001 — `New/UpperBound/Objects/Columns.lean`; `IsAdmissibleCoeffs` — `New/UpperBound/Seesaw/AdmissibleCombinations.lean:110` [OPENED for the lines quoted]
- Lean: `abbrev Translations : Type := ∀ j : ℕ, D.X (j + 1) × D.X j → 𝔸f D.E`; `noncomputable def gluedTensor (Ψ : D.Translations →₀ ℂ) : D.ChainTensor := Ψ.sum fun (x : D.Translations) (c : ℂ) ↦ c • D.gluedVacuum x`; `structure IsChainDatum (Ψ : D.Translations →₀ ℂ) : Prop extends IsAdmissibleCoeffs (D.admissibleTranslations ϑ.normQ ∩ D.supportedTranslations (D.M * ϑ.normQ)) ϑ.normQ 1 (ϑ.Q = ∅) (D.M ^ (3 * D.f * D.m * D.n D.m ^ 2)) Ψ where isInvariant : (gluedTensor Ψ).IsInvariant ϑ` (`ϑ : D.Twist`); `structure IsWeakChainDatum (Ψ : D.Translations →₀ ℂ) : Prop extends IsAdmissibleCoeffs (D.admissibleTranslations (ϑ.normQ * D.N)) ϑ.normQ 1 (ϑ.Q = ∅) (Real.exp (D.x ^ 60)) Ψ where isJointlyInvariant : …`. `IsAdmissibleCoeffs A n d p B r`: `support_subset : ∀ x ∈ r.support, x ∈ A`; `integral (x : X) : d * r x ∈ integralAway n`; `sum_norm_le : p → ∀ σ : ℂ ≃+* ℂ, r.sum (fun (_ : X) (c : ℂ) ↦ ‖σ c‖) ≤ B`.
- Meaning: a chain datum for ϑ is a finitely supported function Ψ on tuples of finite adelic matrices with support in a prescribed set, values integral away from $\mathrm{Nm}\,Q$, the bound $\sum_x\|\sigma\Psi(x)\| \le M^{3fm\,n_m^2}$ for all σ only if $Q = \emptyset$, and an invariant glued tensor.
- Write: "chain datum $\Psi$ for $\vartheta$"; "weak chain datum".

**117. restriction to Y_m** — `Data.restrictToY` — `New/UpperBound/Objects/Columns.lean:779` (def) [PART]
- Lean type: `AlgForm (D.InitIndex D.m ⊕ Unit) D.columnCount (D.lastEntry D.m) →ₗ[ℂ] AlgForm (D.Y D.m) D.columnsY (D.lastEntry D.m)`; body begins `(∏ τ : NumberField.InfinitePlace D.E, Φ τ (star ↑D.piN) ^ (-D.branchExponent τ)) • ((D.branching.map (↑)).mulVecLin.compLeft (U 1) ∘ₗ .funLeft ℂ … D.borderU).restrict …`.
- Meaning: restriction of algebraic forms from $X_m$ to $Y_m$ through `D.borderU` and the branching matrix, multiplied by $\prod_\tau\Phi_\tau(\bar\pi_N)^{-n_\tau}$.
- Write: "the restriction to $Y_m$ (`D.restrictToY`)".

**118. composite lift** — `Data.compositeLift` :992, `Data.restrictedChain` :883 — `New/UpperBound/Objects/Columns.lean` (def) [OPENED]
- Lean: `noncomputable def compositeLift (ϑ : D.TameChar) (Ψ : D.Translations →₀ ℂ) (φ : D.SourceForm) : AlgForm (E := D.E) (D.Y D.m) D.columnsY (D.lastEntry D.m) := restrictToYOfEq D.m_eq_two_mul_varrho_add_two (chainOfTensor ϑ φ (gluedTensor Ψ))`; `def restrictedChain (Ψ : D.Translations →₀ ℂ) : D.SourceForm →ₗ[ℂ] AlgForm (E := D.E) (D.Y D.m) D.columnsY (D.lastEntry D.m) := D.restrictToY ∘ₗ chainCombination ϑ Ψ D.translateDatum D.m ∘ₗ D.SourceForm.subtype`.
- Meaning: the chain of double lifts with the glued tensor of Ψ as data, then the restriction to $Y_m$; and the combination of chains of $m$ lifts with translate data, then the restriction.
- Write: "the composite lift of $\varphi$ for $(\vartheta,\Psi)$"; "the restricted chain of $\Psi$".

**119. forms on Y_j and the lifts along the Y_j** — `Data.FormY` :63, `Data.liftY` :120, `Data.lowerChainUpTo` :172, `Data.lowerChain` :178, `Data.lowerChainAtLevel` :403, `Data.lastResidueLevel` :128, `Data.lastLevel` :167, `Data.lastLevelChar` :357 — `New/UpperBound/Objects/RowChain.lean` [OPENED for the lines quoted]
- Lean: `abbrev FormY (j : ℕ) : Type := (D.spaceY j).Form (typeKernel (D.paramY j) (D.signsY j))`; `def liftY (ϑ : D.TameChar) (j : ℕ) : D.FormY j →ₗ[ℂ] D.FormY (j + 1) := (stdLevelIndex (levelY ϑ j) : ℂ) • formLift (thetaKernelY ϑ j) (typeKernel (D.paramY j) (D.signsY j)) (typeKernel (D.paramY (j + 1)) (D.signsY (j + 1))) (datumY ϑ j)`; `def lowerChainUpTo (ϑ : D.TameChar) (j : ℕ) : D.principalForms (D.spaceY 0) →ₗ[ℂ] D.FormY j := compUpTo (liftY ϑ) j ∘ₗ (D.principalForms (D.spaceY 0)).subtype`; `def lowerChain (ϑ : D.TameChar) : D.principalForms (D.spaceY 0) →ₗ[ℂ] AlgForm (D.Y D.m) D.columnsY (D.lastEntry D.m) := (toAlgForm (D.spaceY D.m) D.isHCParam_paramY).toLinearMap ∘ₗ lowerChainUpTo ϑ D.m`; `def lowerChainAtLevel (ϑ : D.TameChar) : D.principalForms (D.spaceY 0) →ₗ[ℂ] LevelForm (D.levelPlaces ϑ) (lastResidueLevel ϑ) (lastLevelChar ϑ) D.columnsY (D.lastEntry D.m) := (lowerChain ϑ).codRestrict _ (lowerChain_mem_levelSpace ϑ)`.
- Meaning: lift $j+1$ from $Y_j$ to $Y_{j+1}$ (a theta lift times the index of a level in $K_0$); the composite of the first $j$; the composite of all $m$, read as algebraic forms on $Y_m$; the same with values in the forms of the last level and character.
- Write: "the chain $Y_0 \to Y_m$ for $\vartheta$ (`D.lowerChain ϑ`)", defined on all forms of principal level on $Y_0$. The comments write $\iota_\mu$, $\iota_\vartheta$ and "row chain".

**120. forms with level and character; integral forms** — `LevelPlaces.LevelForm` :467, `LevelPlaces.LevelForm.integralForms` :738, `GaugeLe` :167 — `Lib/Adelic/AutomorphicForms/PAdicGauge.lean`; `weylGauge` — `Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms.lean:126` [PART]
- Lean: `def LevelForm : Type := levelSpace (algFormRep κ e) (levelOf S.placeAt H) (χ.comp (levelOf.reduction S.placeAt H))`; `integralForms : Submodule embValRing (S.LevelForm H χ κ e)` with carrier `{φ | ∀ g : Gf E n, weylGauge κ e g (φ g) ≤ 1}`; `def GaugeLe (c : ℝ) (φ : AlgForm (E := E) n κ e) : Prop := ∀ g : Gf E n, weylGauge κ e (g * d) (φ.val g) ≤ c`.
- Meaning: algebraic forms of weight (κ, e) on which the level cut out by $H$ acts through χ; those whose values have gauge at most 1 at every point, for the $p$-adic place in scope.
- Write: "form integral at $\iota$" (gauge at most 1 at every point); "the gauge of a value" for `weylGauge`. `Floors.Gauge` (`New/Spanning/Frames/Correlations.lean:123`) and `Filling.maxGauge` (`New/Spanning/RemainingTerms/BorderedDeterminant.lean:447`) are unrelated; name them in full.

**121. Θ_ϑ on the target forms** — `Data.Θ` — `New/Determinant/Chain/NormOfChain.lean:95` (abbrev) [OPENED]
- Lean: `abbrev Θ (ϑ : D.MFoldTwist) : D.targetForms →ₗ[ℂ] (D.levelPlaces ϑ.toTameChar).LevelForm (lastResidueLevel ϑ.toTameChar) (lastLevelChar ϑ.toTameChar) D.columnsY (D.lastEntry D.m) := D.lowerChainAtLevel ϑ ∘ₗ D.targetForms.subtype`
- Meaning: the chain of entry 119 with level, restricted to the target forms, for an $m$-fold twist.
- Write: "$\Theta_\vartheta$ (`D.Θ ϑ`)".

**122. target lattice** — `Data.targetLattice` — `New/Reduction/IntegralTargetForms.lean:64` (def) [PART: proof fields not read]
- Lean: `def targetLattice : TwistedLattice D.targetForms D.MFoldTwist where Space (ϑ : D.MFoldTwist) := (D.levelPlaces ϑ.toTameChar).LevelForm (lastResidueLevel ϑ.toTameChar) (lastLevelChar ϑ.toTameChar) D.columnsY (D.lastEntry D.m); lift := D.Θ; IsAllowed (l : ℕ) (ϑ : D.MFoldTwist) := l.Coprime ϑ.normQ; lattice (_ : D.MFoldTwist) (ι : PrimePadicIso) := integralForms ι.place; …`
- Meaning: the twisted lattice on the target forms whose twists are the $m$-fold twists, with $\vartheta$ allowed at $l$ when $l$ is prime to $\mathrm{Nm}\,Q$, and integral vectors the integral forms.
- Write: "the target lattice (`D.targetLattice`)".

**123. determinants** — `Data.liftDeterminant` :73, `Data.chainDeterminant` :103 — `New/Determinant/Chain/NormOfChain.lean` (def) [OPENED]
- Lean: `def liftDeterminant (ϑ : D.MFoldTwist) (j : ℕ) : ℂ := ((D.goodLift (ϑ.pow j) j).normDet : ℂ) ^ 2`; `def chainDeterminant (ϑ : D.MFoldTwist) : ℂ := ((D.Θ ϑ).normDet : ℂ) ^ 2`.
- Meaning: the squares of `normDet` (section 13) of the lift $W_j \to V_j$ on the good forms for the twist $\vartheta^j$, and of $\Theta_\vartheta$.
- Write: "$Z_j(\vartheta)$ (`D.liftDeterminant ϑ j`, formed with $\vartheta^j$)" and "$Z(\vartheta)$ (`D.chainDeterminant ϑ`)". The comments say "volume"; the word here is "determinant".

**124. single lift, good lift** — `Data.singleLift` (`New/Determinant/Norms/AdjointThetaLift.lean:256`), `Data.goodLift` (`New/Determinant/Twist/FitTwists.lean:108`) [OPENED]
- Lean: `noncomputable def Data.singleLift (j : ℕ) : D.principalForms (D.spaceW j) →ₗ[ℂ] (D.descentPair ϑ j).FormV := if hj : j ∈ D.LiftIndex then ((D.descentPair ϑ j).thetaLift (D.fitsParams_descentPair ϑ ⟨j, hj⟩)).domRestrict (D.principalForms (D.spaceW j)) else 0`; `noncomputable abbrev goodLift (ϑ : D.TameChar) (j : ℕ) : D.goodForms (D.spaceW j) →ₗ[ℂ] (D.descentPair ϑ j).FormV := D.singleLift ϑ j ∘ₗ (D.goodForms (D.spaceW j)).subtype`.
- Meaning: the lift $W_j \to V_j$ for ϑ on forms of principal level, zero for $j$ outside $1..m$; its restriction to the good forms.
- Write: "the lift $W_j \to V_j$ for $\vartheta$", "restricted to the good forms".

**125. Poincaré map** — `rieszMap` :50, `Data.besselPeriod` :155, `Data.poincareAt` :188 — `New/UpperBound/Objects/PoincareMap.lean`; `Data.poincare` :743, `Data.besselPoint` :733, `Data.besselForm` :737 — `New/Spanning/Unfolding/SeriesPeriod.lean` [OPENED; the last two are choices]
- Lean: `def rieszMap (B : M →ₗ[ℂ] F →ₗ⋆[ℂ] ℂ) : M →ₗ[ℂ] F := (LinearEquiv.ofBijective (innerₛₗ ℂ).flip bijective_flip_innerₛₗ).symm.toLinearMap ∘ₗ B`; `def besselPeriod : D.SourceForm →ₗ[ℂ] D.principalForms (D.spaceY 0) →ₗ⋆[ℂ] ℂ` (the integral $\int\mathcal{W}_\varphi(r)\,\overline{y(r\cdot(g,1))}\,dr$ over `(D.gradingY 0).besselGroup` with `besselMeasure`); `def poincareAt (g : GInf D.E (D.signsY 0)) (t : (WeylIndex (D.X 0) D.columnCount → ℂ) →ₗ[ℂ] ℂ) : D.SourceForm →ₗ[ℂ] D.principalForms (D.spaceY 0) := rieszMap (D.besselPeriod g t)`; `def poincare : D.SourceForm →ₗ[ℂ] D.principalForms (D.spaceY 0) := D.poincareAt D.besselPoint D.besselForm`.
- Meaning: the form on $Y_0$ that represents, for the Petersson product, the Bessel period of a source form; `poincare` is `poincareAt` at a chosen point and a chosen linear form.
- Write: "the Poincaré map $\mathcal{P}$ (`D.poincare`)"; "at the point $g$ and the linear form $t$" for `poincareAt`. Call it a Poincaré series only where a lemma you cite identifies it with one.

**126. normalised Poincaré map** — `Data.seesawConst` :170, `Data.projectedPoincare` :180, `Data.normalizedPoincare` :185 — `New/Reduction/ShortAndEnough.lean`; `Data.goodPoincare` — `New/Spanning/SecondMoment/SpanningTheorem.lean:120` [OPENED; `scaledInclusion`, `goodProjTranslate` not opened]
- Lean: `def seesawConst : ℂˣ := (D.seesaw_identity D.besselForm D.besselPoint).choose`; `noncomputable def goodPoincare (s : D.chosenGL) : D.SourceForm →ₗ[ℂ] D.targetForms := D.goodProjTranslate s ∘ₗ D.poincare`; `abbrev projectedPoincare (s : D.chosenGL) : D.ramifiedSourceForms →ₗ[ℂ] D.targetForms := D.goodPoincare s ∘ₗ D.scaledInclusion`; `def normalizedPoincare (s : D.chosenGL) : D.ramifiedSourceForms →ₗ[ℂ] D.targetForms := (D.invGainFactor : ℂ) • D.projectedPoincare s`.
- Meaning: $c_{ss}$ is a choice of the constant of the seesaw identity; the normalised map is $c_B$ times the projected map; by the docstrings it is $s\mathfrak{p}$ with $\mathfrak{p} = c_B\,c_{ss}^{-1}\,\#\bar G\cdot e_0\mathcal{P}$.
- Write: "the normalised Poincaré map $s\mathfrak{p}$ (`D.normalizedPoincare s`), $s \in \bar G$"; "$c_{ss}$ (a choice, `D.seesawConst`)".

**127. order of the product of GL(rt)** — `Data.chosenGroupOrder` — `New/UpperBound/Objects/LiftChains.lean:422` (def) [OPENED]
- Lean: `def chosenGroupOrder : ℕ := Nat.card (∀ x : (i : Fin 2) × D.ChosenPlace i, GL (Fin (D.r * D.t)) (ResField (D.chosenPlace x)))`
- Write: "`D.chosenGroupOrder`, the order of $\prod_w GL_{rt}(\mathbb{F}_w)$ over the chosen places". Do not write $N$ for it.

**128. objects of `New/UpperBound/Objects` located, definitions not glossed here** [PART: name, kind and line from the parser; open before use]
- `LabelsAndIndexTypes.lean`: `BlockIndex.firstBlock` :185, `BlockIndex.equivSum` :211, `Data.entrySign` :305.
- `Rows.lean`: `Shape.besselIndexEquiv` :44, `Data.chosenIdele` :128, `Data.ideleA` :147, `Data.piNIdele` :150, `Data.latticeScale` :166, `Data.indexEquivY` :171, `Data.inclY` :349 (`D.Y j ↪ D.Y (j + 1)`, first summand), `Data.levelY` :359 (`levelOf (n := D.Y j) (D.levelPlaces ϑ).placeAt ⊥`), `Data.LevelReductionsY` :370, `Data.pointDatumY` :377, `Data.thetaKernelY` :383, `Data.chainTamePart` :390 (`D.liftTamePart (TameChar.pow ϑ (j + 1)) (j + 1)`), `Data.descentCentres` :695.
- `RowChain.lean`: `blockNumber` :40, `Data.harmonicY` :69, `Data.datumY` :75, `Data.firstBlockLift` :411.
- `Columns.lean`: `Seesaw.poleColumn` :92, `Seesaw.poleRow` :98, `Seesaw.doubleLiftGluing` :118, `Space.vacuumProjFinPart` :126, `detCharAt` :134, `schrodingerOpAt` :140, `embedGL` :151, `Data.lastIndexEquiv` :653, `Data.IsBranchingMap` :675, `Data.branching` :744, `Data.borderU` :771, `Data.homX` :839, `Data.translateDatum` :871, `Data.chainCombination` :876, `Data.gluedDoubleLiftDatum` :914, `Data.admissibleTranslations` :922, `Data.ChainTensor` :926, `Data.ChainTensor.IsInvariant` :932, `Data.gluedVacuum` :938, `Data.plainTensor` :942, `Data.supportedTranslations` :951, `Data.restrictToYOfEq` :974, `Data.chainOfTensor` :986.
- `LiftChains.lean`: `doubleLiftChain` :146, `twoKernelAction` :152, `IsJointlyInvariant` :170, `classPoints` :177, `kernelProduct` :188, `Data.chosenEquiv` :382.
- `LiftLawsModuloN.lean`: `IsSplitLevel` :50 (class: `star_notMem`, `q_eq : ∀ w ∈ P, w.q = N`, `v_natCast`, `natCast_mem_iff`; here `P` is a finite set of places, not the parameters), `residueOverN` :62, `diagN` :83, `residueEquiv` :91, `reduction` :96, `psiN` :147, `lastRowColGL` :170, `upOperator` :200, `mirabolic` :206, `ramified` :222 (a set of vectors of a representation; not the ramified source forms), `lastRowDatum` :250, `lastColDatum` :255, `charDatum` :259, `gluedDatum` :275, `LiftLaw` :296, `gluedLift` :875.
- `Parameters.lean` (grids; not the structure `Parameters`): `Data.GridIndex` :52, `Data.gridNumber` :67, `Data.gridBlockEquiv` :75, `Data.gridSigns` :88, `Data.gridParam` :97, `Data.gridWeight` :154, `Data.gridHarmonic` :162, `Data.gridDiagEquiv` :235, `Data.gridCentres` :504, `Data.gridBlocks` :513.
- `Weights.lean`: `Data.liftDiagram` :186, `Data.sortedParamY` :399.
- `InsertBlock.lean`: `CentreSystem` :38 (fields `centres`, `centre`, `length`, `isUp`), `block` :57, `entries` :60, `rank` :63, `lowering` :67, `CountsFor` :70, `sign` :79, `IsSeparated` :83, `IsParam` :96.
- `AuxiliaryPair.lean`: `LevelPlaces.ChosenGL` :86, `firstBlockHom` :96, `descentResidueLevel` :112, `DescentPair.levelGroup` :210, `residueBlockDatum` :217, `columnCount` :225 and `detExp` :229 (of a descent pair; not `Data.columnCount`), `residueLevelChar` :235, `levelChar` :266, `FormV` :272, `chosenGLRep` :278, `formAction` :291, `tensorPoly` :301, `fockPoly` :325, `charW` :332, `charV` :337, `pairThetaKernel` :341, `blockDatum` :348, `fockDatum` :355, `conjKernel` :362, `normalizedDescent` :371, `heckePolyOnForms` :383, `rankDiff` :409, `liftHeckeRoot` :413, `HasLiftHeckePolynomial` :419, `LevelPlaces.TwistGL` :449, `LevelPlaces.twistResidue` :457, `LevelPlaces.twistResidueLift` :473, `DescentPair.identityBlockIndicator` :497, `paramV` :691, `fockRowSubst` :725, `productOfMinors` :824.
- `PoincareMap.lean`: `Form.levelTrace` :72.
- `CharactersAtLevel.lean`: no definitions (9 lemmas).

## 10. Words of the guide defined outside the named files

Each is located; the quoted text is the declaration's head. All [PART] unless marked: open the declaration before stating anything beyond the quoted lines.

**129. lift setting** — `Selmer.IsLiftSetting` (written `IsLiftSetting`) — `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean:583` (structure). First fields: `toLevelPlaces_eq : O.toLevelPlaces = D.levelPlaces ϑ`; `exists_tamePart_eq_chiMLocal_zpow_mul : ∃ j ∈ Icc 1 D.m, O.tamePart = D.chiMLocal ^ (j : ℤ) * ϑ.tamePart`. Write: "the descent pair $O$ with the labels $c$ is a lift setting for $\vartheta$".

**130. cut** — `Floors.PlaceData.IsCut` — `New/Spanning/Frames/Densities.lean:78` (structure, namespace `New.Floors`). `structure PlaceData.IsCut : Prop extends P.IsBessel W F.levelUnit⁻¹ where exists_mul_mem_box : ∀ {x : T.G}, W x ≠ 0 → ∃ u ∈ T.besselU, u * x ∈ F.boxSet`. Write: "$W$ is a cut Bessel function for the place datum".

**131. string** — `Grading` — `Lib/Weil/Periods/Grading.lean:100` (structure): `structure Grading (N : E) (X : Type _) [DecidableEq X] (s : ℕ)` with `indexEquiv : X ⊕ Fin s ≃ ι`, `gram_eq : V.J = gradedGram indexEquiv N`, …. `Selmer.HasLiftTrace` — `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean:611` (def) [OPENED]: `∀ g : AbsGal D, (u g).val.trace = ψ g * (R g).val.trace + ∑ e ∈ Finset.range t, cyclotomicInv ℓ D.E (PadicAlgCl ℓ) g ^ e`. Write: "a string of $s$ vectors" (grading); "the string $\sum_{e<t}\mathrm{cyc}^{-e}$" (traces). Say which.

**132. jet** — `jet` — `Lib/GLn/SchurModule/Basic.lean:88` (def) [OPENED]: `def jet : MvPolynomial σ R →ₗ[R] MvPowerSeries σ R →ₗ[R] R := (basisMonomials σ R).constr ℕ fun d ↦ (d.prod fun _ j ↦ j !) • MvPowerSeries.coeff d`. `schurJet` — `Lib/Weil/Construction/ThetaJets.lean:121`. Write: "the jet $P(\partial)F(0)$".

**133. seesaw identity** — `Data.seesaw_identity` (written `seesaw_identity`) — `New/UpperBound/Seesaw/SeesawIdentity.lean:624` (theorem) [statement OPENED]
- Lean: `theorem seesaw_identity {P : Parameters} {D : Data P} (t : (WeylIndex (D.X 0) D.columnCount → ℂ) →ₗ[ℂ] ℂ) (g : GInf D.E (D.signsY 0)) : ∃ c : ℂˣ, ∀ ϑ : D.Twist, ∃ Ψ : D.Translations →₀ ℂ, IsChainDatum ϑ Ψ ∧ ∀ φ : D.ramifiedSourceForms, lowerChain ϑ (D.poincareAt g t φ) = (c : ℂ) • compositeLift ϑ Ψ φ`
- Write: "the seesaw identity": one unit $c$ for all twists; for each twist a chain datum; the identity on ramified source forms.

**134. filling, spread** — `Filling` — `New/Spanning/Unfolding/Setup.lean:58` (structure; first fields `N : ℕ`, `levelPrime : Fin 2 → ℕ`, `piN : (𝔸f E)ˣ`). `IsSpread` — `New/Spanning/SecondMoment/FewTranslates.lean:41` (def) [OPENED]: `def IsSpread {W : Type*} [AddCommMonoid W] [Module ℂ W] (B : Θ → V →ₗ[ℂ] W) (η : ℝ) : Prop := ∀ F : Submodule ℂ W, let α : ℝ := finrank ℂ F / finrank ℂ W; ∃ s : Θ, finrank ℂ (comap (B s) F) ≤ ((1 + α) / 2 + η) * finrank ℂ V`. `Data.isSpread_goodPoincare` — `New/Spanning/SecondMoment/SpanningTheorem.lean:339`: `IsSpread D.goodPoincare (3 / 2 * (8 * D.b ^ 2)⁻¹)`. Write: "filling datum"; "the family $B$ is spread with defect $\eta$". (In `IsSpread`, Θ is an index type.)

**135. floor** — `Shape.Form.floorGroup` — `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:176` (def). Docstring: the isometries that fix every basis vector of floor below $l$. Write: "the floor group $H_l$".

**136. exchange** — `Exchange.exchange_identity` (written `exchange_identity`) — `New/Determinant/Exchange/TheoremForPartners.lean:1051` (theorem; statement runs past :1057, not read to the end). Write: "the exchange identity (`exchange_identity`)"; state it only from its Lean text.

**137. square** — `Exchange.one_square_identity_of_isEdgeFamily` — `New/Determinant/Exchange/OneSquare.lean:965` (lemma; statement not read to the end). Write: "the one-square identity".

**138. grid, path, turn** — `Data.gridSpace` — `New/Determinant/AuxiliaryForms/PathData.lean:152` (def) [OPENED]: by cases, `| 0, true, 0, 0 => ((D.spaceY 0).sum (signedSpace D.E 1)).reindex …`, `| 0, false, 0, j => D.spaceY j`, `| o + 1, z, 0, 0 => (gridSpace o z 0 0).neg`, `| o, z, i, j => signedSpace D.E (D.gridSigns z o i j)`. `TwoGridPath` — `New/Determinant/AuxiliaryForms/GridPaths.lean:155` (structure: `diagonalIndex : ℕ`, `half : Bool → GridPath 0 m diagonalIndex diagonalIndex`). `TwoGridPath.Turn` — same file :175 (inductive). `exists_transfersPeriods_first_last` — `New/Determinant/AuxiliaryForms/DiagonalTurns.lean:650`. Write: "the space at the node $(z,i,j)$ with offset $o$", "path through the two grids", "turn at $(i,j)$".

**139. auxiliary form** — `Data.IsAuxiliaryForm` — `New/Determinant/Twist/LongForms.lean:43` (structure). First field: `smul_lift_mem_integralForms (ι : PrimePadicIso) (ϑ : D.MFoldTwist) (hϑ : Nat.Coprime ι.1 ϑ.normQ) : γ ϑ • D.Θ ϑ y ∈ integralForms ι.place`; second (docstring): every conjugate of $\Theta_1y$ has squared norm at most $\exp(2x_1^2b^2)$. Write: "$y$ is an auxiliary form for the scalars $\gamma$".

**140. false lift** — `DescentPair.falseLiftsAt` — `New/OneLift/TestedForms.lean:373` (abbrev) [OPENED]: `noncomputable abbrev falseLiftsAt {w : FinPlace E} (hw : star w ≠ w) (hS : w ∉ O.places.conjClosure) (e₀ : MonoidAlgebra ℂ (O.ChosenGL r)) (Z : Submodule ℂ O.FormV) : Submodule ℂ O.FormV := (O.groupAlgAction e₀).range ⊓ (O.heckePolyOnForms hw hS (O.liftHeckeRoot w)).ker ⊓ Z`. Write: "false lift at $w$ in $Z$".

**141. type (local)** — `HasParahoricType` — `Lib/GaloisRep/LocalGlobal/LocalFormTypes.lean:223` (def). Write: "$f$ has a parahoric type at $w$". For the type at infinity see entry 99.

**142. denominator; regular family** — `Selmer.DenominatorLe` — `New/OneLift/TestedForms.lean:413` (def); `Data.ClearsProjection` :164, `Data.HasDenominatorsLe` :180, `Data.IsDenominatorBound` :197, `Data.HasSmallRatios` :218, `Data.IsRegularFamily` :229 — `New/Determinant/Twist/FitTwists.lean` [OPENED for the lines quoted]
- Lean: `def ClearsProjection {ℓ : ℕ} [Fact ℓ.Prime] (ι : ℂ ≃+* PadicAlgCl ℓ) (ϑ : D.Twist) (j : ℕ) (β : ℝ) : Prop := ∃ Λ : Module.End ℂ (D.goodLift ϑ j).range, Real.exp (-(Module.finrank ℂ (D.goodLift ϑ j).range * (D.r * β))) ≤ ‖ι Λ.det‖ ∧ ∀ y ∈ integralForms …, (D.descentPair ϑ j).IsOrthogonalToFalseLifts D.e₀ (D.goodLift ϑ j).rangeᗮ y → (Λ (… orthogonalProjectionOnto y) …) ∈ integralForms …`; `structure HasSmallRatios (θ : PrimePadicIso → D.MFoldTwist) : Prop where coprime (ι : PrimePadicIso) : Nat.Coprime ι.1 (θ ι).normQ; height_le (j : D.LiftIndex) (p : D.CriticalPair) (s : ℤˣ) (hp : p.IsRamified) : HeightLe (D.x₁) fun ι : PrimePadicIso ↦ (p.ratio ((θ ι).powTwist j) s)⁻¹`; `structure IsDenominatorBound (θ) (j : D.LiftIndex) (γ : ℕ → ℝ) : Prop where sum_le (T : Finset ℕ) (hT : ∀ ℓ ∈ T, ℓ.Prime) : ∑ ℓ ∈ T, γ ℓ ≤ D.denominatorBudget; hasDenominatorsLe (ι : PrimePadicIso) : D.HasDenominatorsLe ι.2 ((θ ι).powTwist j) j (γ ι.1)`; `structure IsRegularFamily (θ : PrimePadicIso → D.MFoldTwist) : Prop extends D.HasSmallRatios θ where exists_denominator_bound (j : D.LiftIndex) : ∃ γ : ℕ → ℝ, D.IsDenominatorBound θ j γ`.
- Write: "an operator $\Lambda$ with $\|\iota\det\Lambda\| \ge \exp(-\dim Z\cdot r\beta)$ clears the denominators of the projection to $Z$"; "the family $\theta$ of $m$-fold twists has small ratios"; "regular family of twists". The comments say "fit"; do not. Here Λ is an operator.

**143. pair, ramified pair, main pair, ratio** — `Data.CriticalPair` — `New/Derivatives/Field/ChosenPlaces.lean:272` (structure) [OPENED]; `Data.CriticalPair.IsRamified` :115, `Data.CriticalPair.IsMainPair` :124, `Data.CriticalPair.ratio` :78 — `New/Determinant/Twist/FitTwists.lean` [OPENED except the last fields of `IsMainPair`]
- Lean: `CriticalPair` fields `character : AutChar D.E`; `negWeight : D.Φ → ℕ`; `tamePart`; `z : ℕ`; `hasWeight : character.HasWeight (fun v : D.Φ ↦ -negWeight v) tamePart`; `tamePart_eq_one (w) (hw : ¬D.IsChosen w) : tamePart w = 1`; `z_mem : z ∈ Set.Icc 1 D.t`; `le_negWeight (v : D.Φ) : z ≤ negWeight v`; `negWeight_le (v : D.Φ) : negWeight v ≤ 4 * D.b`. `def CriticalPair.IsRamified {D : Data P} (p : D.CriticalPair) : Prop := ∀ w : FinPlace D.E, p.tamePart w ≠ 1 ↔ D.IsChosen w`. `IsMainPair p j`: `hasLiftRank`, `z_mem : p.z ∈ Ioc D.m D.r`, `j_mem : j ∈ D.LiftIndex`, `tamePart_eq : p.tamePart = D.chiMLocal ^ (j : ℤ)`, and a weight condition (docstring: $\kappa_j + r - t \le c \le \kappa_j$). `noncomputable def CriticalPair.ratio (p : D.CriticalPair) (ϑ : D.TameChar) (s : ℤˣ := 1) : ℂ := (‖(p.character * ϑ.toAutChar ^ (s : ℤ))⁻¹.L ({w : FinPlace D.E | D.IsChosen w} ∪ ϑ.Q) p.z‖ / ‖p.character⁻¹.L {w : FinPlace D.E | D.IsChosen w} p.z‖ : ℂ)`.
- Write: "pair $p = (\nu, z)$ with $\nu$ of weight $-c$"; "ramified pair"; "main pair for $j$"; "the ratio of $p$ at $\vartheta$ (sign $s$)". Here $p$ is a pair, not a prime; rename the prime where both occur.

**144. stably unramified** — `HasPrimitiveRoot5040` — `Lib/Adelic/Adeles/Basic.lean:414` (class) [OPENED]: `class HasPrimitiveRoot5040 [IsCMField E] : Prop where exists_primitive_root : ∃ ζ : E, IsPrimitiveRoot ζ 5040`. Write: "$E$ contains a primitive 5040-th root of unity". That $E/E^+$ is then unramified at the finite places is a consequence stated in docstrings, not the definition.

**145. polar** — `IsPolar` — `Lib/Analytic/EntireLFunction.lean:76` (def): `def IsPolar (E : ℝ → ℝ) (r : ℂ → ℂ) : Prop := Measurable E ∧ ∃ (C : ℝ) (Φ : ℂ → ℂ), Meromorphic Φ ∧ (∀ v ≥ (0 : ℝ), |E v| ≤ C * Real.exp v) ∧ …` (clauses after (a) not read). Write: "$E$ is polar with residues $r$". Here $E$ is a real function, not the field.

**146. rapid; height of a point** — `Space.IsRapid` :298, `Space.height` :289 — `Lib/Adelic/Reduction/FirstMinimumShortBases.lean` (def) [OPENED]: `def height (g : G E s) : ℝ := (V.move g).firstMinimum⁻¹`; `def IsRapid (F : G E s → ℂ) : Prop := ∀ B : ℕ, ∃ C : ℝ, ∀ g : G E s, ‖F g‖ * V.height g ^ B ≤ C`. Write: "$F$ has rapid decay"; "the cusp height $\mathrm{ht}(g)$" (to keep it apart from the height bound of entry 65).

**147. edge, arrow** — `IsEdge` :391, `IsArrow` :773 — `Lib/Weil/Lift.lean` [OPENED]: `structure IsEdge extends IsHalfEdge Ω e e' Φ where swapped : IsHalfEdge (Ω ·.swap) (Star.star e') (Star.star e) Φ`; `def IsArrow (φ : X) : Prop := ∀ y : S.Form e, y.val ∈ S.rapidFunctions ∧ T.IsForm e' (lift K φ y)`. Write: "$\Phi$ is an edge for $\Omega$ with kernels $e, e'$"; "$\varphi$ is an arrow $e \to e'$ for the kernel $K$".

**148. carrier** — `carrierForm` — `New/OneLift/ComparisonOperator/ExchangeData.lean:120` (def): a `Space.lift` of the constant function 1 (body :121–126). Write: "the carrier $\varphi^\circ$".

**149. tie** — `Selmer.tieRelations` (written `tieRelations`) — `New/Congruences/Selmer/AuxiliaryPrimes.lean:474` (def). Write: "the tie relations of datum $i$".

**150. even class, odd class** — `Selmer.evenClasses` (written `evenClasses`) — `New/Congruences/FirstOrder/EvenClasses.lean:56` (def); `shaOdd` — `Lib/GaloisRep/Main/SelmerModules.lean:183` (def) [carrier OPENED]: `{z | (∀ g ∈ shaLocalSet ℓ E e, z g = 0) ∧ (e ≠ 0 → ∀ g : Gal(Ω/E), z (conjGal g) = -z g) ∧ z ∈ selmerModule (tateTwist ℓ E Λ e) (placesDividing E ℓ) ∅ (QuotSpan (ℓ ^ ν : Λ))}`. Write: "even class of exponent $e$ for $S$"; "odd class (`shaOdd`)". Here Λ is a coefficient ring.

**151. most Frobenii** — `mostFrobenii` — `Lib/GaloisRep/Main/Defs.lean:209` (def): `def mostFrobenii : Filter (FrobeniusDatum E)`. Write: "for most Frobenii".

**152. main summand** — `Selmer.IsMainSummandLike` (written `IsMainSummandLike`) — `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean:434` (structure). Write: "main summand". The comments of `New/Congruences` also call it "row"; do not.

**153. attached representation** — `GaloisRep.Attached` (written `Attached`) — `Lib/GaloisRep/Main/AttachedRepresentations.lean:62` (structure; first fields `continuous`, `isTraceNondeg`). Write: "$\rho$ is attached to the system $P$ of polynomials (in the sense of `Attached`: for most Frobenii and up to each $\eta > 0$)". Here $P$ is a family of polynomials.

**154. classes that fix data** — `ThePrime` :59, `PadicIso` :69, `PadicPlace` :76 — `Lib/General/Algebra/AdicCompletion.lean`; `CMType` — `Lib/Adelic/Adeles/Basic.lean:82`; `WeilData` — `Lib/Weil/Construction/WeilData.lean:73` [OPENED except `WeilData`, PART]
- Lean: `class ThePrime (p : outParam ℕ) : Prop extends Fact p.Prime`; `class PadicIso (ℓ : outParam ℕ) [Fact ℓ.Prime] where ιℓ : ℂ ≃+* PadicAlgCl ℓ`; `class PadicPlace (p : outParam ℕ) [Fact p.Prime] where ιₚ : ℂ →+* ℂ_[p]`; `class CMType extends NumberField E, IsCMField E, PlaceEmbedding E`; `class WeilData extends HasPrimitiveRoot5040 E, SplittingChar E where j : E; star_j : star j = -j; …`.
- Write: "$p$ is the prime in scope"; "a fixed isomorphism $\mathbb{C} \cong \overline{\mathbb{Q}}_\ell$"; "a fixed homomorphism $\mathbb{C} \to \mathbb{C}_p$"; "$E$ is a CM field with a chosen embedding $\Phi_v$ at each infinite place $v$"; "Weil data on $E$". State each as a hypothesis of the statement.

**155. void** — `New.IsVoid` — `Lib/Speed.lean:72` (def) [OPENED]: `def New.IsVoid : Sort* → Prop := IsEmpty`. Write: "the type is empty".

**156. modulus (ideal)** — `Modulus` — `Lib/Weil/DualPair/Defs.lean:207` (structure): `ideal : Ideal (𝓞 E)`, `ne_bot : ideal ≠ ⊥`, and: no prime divides it together with its conjugate. Write: "modulus $\mathfrak{m}$ (a nonzero ideal prime to its conjugate)". The "modulus $Q$" of a tame character (entry 52) is a finite set of places.

## 11. The last step: statements

From the first table of `INDEX.md`; the Lean statements were read, the proofs were not.

**157. Theorem A (short forms)** — `Data.span_short_integralRamified_eq_top` — `New/Reduction/ShortAndEnough.lean:254`
- Lean: `span ℂ {φ ∈ D.integralRamified | ∀ (s : D.chosenGL) (σ : ℂ ≃+* ℂ), (D.Θ 1 (D.normalizedPoincare s φ)).normSqAt σ ≤ exp (D.mainAmount - D.m * D.totalRemainder + D.f * D.a * D.logB ^ 4)} = ⊤`

**158. Theorem A (index)** — `Data.indexLe_normalizedPoincare` — `New/Reduction/ShortAndEnough.lean:373`
- Lean: `(t : Finset D.chosenGL) {n : ℕ} {y : Fin n → D.targetForms} (hy : ∀ i : Fin n, ∃ s ∈ t, y i ∈ D.normalizedPoincare s '' D.integralRamified) : D.targetLattice.IndexLe y (#t * finrank ℂ D.ramifiedSourceForms * (2 * D.errorUnit))`

**159. Theorem B (enough forms)** — `Data.enough_forms` — `New/Reduction/ShortAndEnough.lean:448`
- Lean: `0 < D.targetDim ∧ ∃ t : Finset D.chosenGL, #t * finrank ℂ D.ramifiedSourceForms ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) ∧ (1 - 4 / D.b ^ 2) * D.targetDim ≤ finrank ℂ ↥(⨆ s ∈ t, (D.normalizedPoincare s).range)`

**160. covolume and index** — `TwistedLattice.covolume_add_index_nonneg` — `New/Reduction/Lattices/TwistedLattice.lean:477`
- Lean: `{n n' : ℕ} {y : Fin n → V} {z : Fin n' → V} (h_inj : ∀ ξ : T, Function.Injective (L.lift ξ)) (h_indep : LinearIndependent ℂ (Sum.elim y z)) (h_card : finrank ℂ V = n + n') {θ : PrimePadicIso → T} (hθ : ∀ ι : PrimePadicIso, L.IsAllowed ι.prime (θ ι)) {c δ b_volume b_short b_denom : ℝ} (hc : L.CovolumeLe y c) (hδ : L.IndexLe y δ) {γ : T → ℂ} (hγ_ne : ∀ ξ : T, γ ξ ≠ 0) (hz_int : ∀ (i : Fin n') (ι : PrimePadicIso) (ξ : T), L.IsAllowed ι.prime ξ → γ ξ • L.lift ξ (z i) ∈ L.lattice ξ ι) (hz_short : ∀ (i : Fin n') (σ : ℂ ≃+* ℂ), L.normSqAt (z i) σ ≤ exp b_short) (hγ : HeightLe b_denom fun ι : PrimePadicIso ↦ ((‖γ (θ ι)‖ : ℂ) ^ 2)⁻¹) (hZ : HeightLe b_volume fun ι : PrimePadicIso ↦ L.volume 1 / L.volume (θ ι)) : 0 ≤ c + 2 * δ + n' * (b_short + b_denom) + b_volume`

**161. Theorem C (integral forms are long)** — `Data.integral_forms_long` — `New/Determinant/Twist/LongForms.lean:214`
- Lean: `{n : ℕ} {y : Fin n → D.targetForms} {δ c : ℝ} (hy : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * D.targetDim ≤ n) (hδ : D.targetLattice.IndexLe y δ) (hc : D.targetLattice.CovolumeLe y c) : D.targetDim * (D.mainAmount - 3 * (D.f * D.a * D.logB ^ 4)) ≤ c + 2 * δ`

**162. the main inequality** — `star_inequality` — `New/Reduction/MainInequality.lean:87`
- Lean: `theorem star_inequality {P : Parameters} (D : Data P) : D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5`

**163. existence of data** — `eventually_exists_data` — `New/Reduction/Data/Existence.lean:898`
- Lean: `(P : Parameters) {ε : ℝ} (hε : 0 < ε) (hε_lt : ε < 1 / 100) : ∀ᶠ x : ℕ in atTop, ∃ D : Data P, D.natX = x ∧ D.natX₁ = ⌊exp ((x : ℝ) ^ (ε / 6))⌋₊ ∧ IsLeast {b : ℕ | D.q₁ * D.natX₁ ∣ b ∧ exp ((x : ℝ) ^ ε) < b} D.natB ∧ IsLeast {n : ℕ | (∃ j : ℕ, n = 2 ^ j) ∧ √x ≤ n} D.m ∧ IsLeast {n : ℕ | (∃ j : ℕ, n = 3 ^ j) ∧ (x : ℝ) ^ 5 ≤ n} D.r ∧ (x : ℝ) ^ (ε / 6) - 1 ≤ D.logX₁ ∧ D.logB ∈ Set.Icc ((x : ℝ) ^ ε) ((x : ℝ) ^ ε + 1)`
- Related structures in the same file: `Parameters.IsPrincipalLevelPrime` :290, `Parameters.IsAdmissibleData` :552, `Data.HasFields` :593, `Parameters.IsLargeScale` :621 [PART].

**164. the bound at integers** — `eventually_primeRemainder_natCast_le` — `New/Reduction/OneSidedBound.lean:125`
- Lean: `(P : Parameters) {ε : ℝ} (hε : 0 < ε) (hε_lt : ε < 1 / 100) : ∀ᶠ x : ℕ in atTop, primeRemainder P.d P.q₀ x ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * ε)`

**165. the one-sided bound** — `eventually_primeRemainder_le_rpow` — `New/Reduction/OneSidedBound.lean:200`
- Lean: `{q₀ : ℕ} [NeZero q₀] (hq₀ : 18480 ∣ q₀) {d : ℕ} [hd_prime : Fact d.Prime] (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) {ε : ℝ} (hε : 0 < ε) : ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ y ≤ y ^ (-1 / 2 + ε)`

**166. the criterion** — `LFunction_ne_zero_of_primeRemainder_le` — `New/Reduction/Zeros/Criterion.lean:37`
- Lean: `{q₀ : ℕ} [NeZero q₀] (hq₀ : 8 ∣ q₀) {d₀ : ℕ} (hd₀_mod : d₀ % 8 = 7) (hd₀_cop : d₀.Coprime q₀) {β : ℝ} (hβ : 1 / 2 < β) (h_bound : ∀ d : Primes, (d : ℕ) ≡ d₀ [MOD q₀] → ∀ᶠ x : ℝ in atTop, primeRemainder d q₀ x ≤ x ^ (β - 1)) (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ} (hρ_ne : ρ ≠ 1) (hρ_re : β < ρ.re) : ψ.LFunction ρ ≠ 0`

**167. the final statement** — `grh` — `New/Reduction/OneSidedBound.lean:239`; `DirichletLNonvanishingRightOfHalf` — `Statements.lean:6`
- Lean: `theorem grh : DirichletLNonvanishingRightOfHalf`, with `def DirichletLNonvanishingRightOfHalf : Prop := ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), 1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0`.
- Write: "the declaration `grh` has the type: for every $N \ne 0$, every Dirichlet character $\chi$ modulo $N$ and every complex $s$ with $\mathrm{Re}\,s > 1/2$ and ($\chi \ne 1$ or $s \ne 1$), $L(s,\chi) \ne 0$". Never state it in your own voice as proved. Other statements of `Statements.lean`: `RiemannZetaZerosOnLine` :3, `DirichletLZerosOnLine` :10, `PrimitiveDirichletLZerosOnLine` :14.

**168. other lemmas the guide names** — statements read
- `HeightLe.nonneg_of_one` — entry 65.
- `Parameters.thirteen_le_of_chiK_ne_one` — `New/Reduction/Data/FieldsAndPlaces.lean:162`: `{p : ℕ} (hp : p.Prime) (h_ne : chiK P.d p ≠ 1) : 13 ≤ p`.
- `Data.spaceY_gram_eq` — entry 96.
- `Data.finrank_goodForms_inf_eigenPart_eq` — `New/Spanning/Multiplicities/EqualMultiplicities.lean:372`: under two `HasGap` instance hypotheses, `finrank ℂ (D.goodForms V ⊓ D.eigenPart V q) = finrank ℂ (D.goodForms V' ⊓ D.eigenPart V' q)` for `q : FinPlace D.E × ℕ → ℂ` (binders of `V`, `V'`, `s`, `s'` not printed).
- `Data.heightLe_liftDeterminant_ratio` — `New/OneLift/LiftVolumeHeight.lean:729`: `{θ : PrimePadicIso → D.MFoldTwist} (hθ : D.IsRegularFamily θ) (j : D.LiftIndex) : HeightLe (D.targetDim * (D.k * (D.logB * D.denominatorBudget - D.directionAmount))) fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j`.
- `eventually_abs_primeRemainder_le` (`New/Reduction/Zeros/PrimeNumberTheorem`, INDEX) — not opened.

## 12. Differences between the guide and the Lean text

Readers follow the Lean text in every case. "Guide" is `GUIDE.md` sections 2 and 3.

1. **π_M.** The guide's table of letters gives `D.piM` for $\pi_M$. `Data` has no field `piM`: the field is `piMBar : 𝓞 P.K` (`AdmissibleData.lean:150`), and `D.piM` is defined in another file (`New/Derivatives/Field/ChosenPlaces.lean:64`) as the conjugate of the image of `piMBar` in $\mathcal{O}_E$. The guide says only of $\pi_N$ that it is an integer of $E$; $\pi_M$ comes from $K$.
2. **The scale inequalities.** The guide states the five bounds of `D.scale_inequalities` as $(\log b)^{100} \le x$, $x^{10^6} \le x_1$, $x_1^{10^6} \le b$, $(\log x_1)^6 \le \log b$, $\log\log b \ge 10^{12}c_P$. The Lean lemma (`Magnitudes.lean:77`) states them for the logarithms (entry 59). The power forms are separate lemmas of `Sizes.lean`.
3. **Comparison of exponents.** The guide says that `D.le_of_hasLogBound : F ≤ G` "compares" an upper exponent of $F$ and a lower exponent of $G$. In Lean the default argument is the strict inequality `l < l'` (entry 60).
4. **Height bound.** The guide writes "$\alpha + \sum h_\ell\log\ell \le c$". Lean asks $\alpha + \sum_{l\in T}h_l\log l \le c$ for every finite set $T$ of primes; $h$ is defined and non-negative on all natural numbers; the archimedean condition is $\|\sigma H\| \le e^\alpha$ for all ring automorphisms σ of $\mathbb{C}$ (entry 65). The same "every finite set of primes" form holds for the index (entry 69) and for `IsDenominatorBound.sum_le`.
5. **Index and "twists of modulus prime to ℓ".** In `TwistedLattice` the condition is an abstract relation `IsAllowed l ξ` on an index type $T$. "Modulus prime to ℓ" is its value only in `D.targetLattice` (`IsAllowed l ϑ := l.Coprime ϑ.normQ`), whose twists are the $m$-fold twists (`D.MFoldTwist`), not all twists (entries 67, 122).
6. **Weight of a source form.** The guide says: "of weight $(a, 0, \dots, 0)$ at the a-places and 0 elsewhere". The Lean weight is the pair (`D.columnCount`, `D.lastEntry 0`): `columnCount τ 1` is $a$ at the a-places and 0 elsewhere, `lastEntry 0 τ = 0`, and in addition `columnCount τ k = κ_1(τ) - (k+t+1)/2` (natural-number operations) at every place τ when $k \ne 1$, that is, columns of height $k$ = the rank of $X_0$ (entry 108). How columns of full height act (`weightRep`) was not opened; state the weight as the pair of Lean functions.
7. **Θ_ξ.** The guide's table gives "`D.lowerChain` (on the target forms `D.Θ`)". `D.lowerChain ϑ` takes a tame character and is defined on all forms of principal level on $Y_0$, with values in `AlgForm`; `D.Θ ϑ` takes an $m$-fold twist, is `D.lowerChainAtLevel ϑ` restricted to the target forms, and has values in `LevelForm` (entries 119, 121).
8. **Determinants.** The guide says "det(u*u)". Lean defines `chainDeterminant`, `liftDeterminant` and `TwistedLattice.volume` as `normDet ^ 2`; the equality with $\det(\Theta^*\Theta)$ is the lemma `volume_eq_det_adjoint_comp` under a finite-dimension hypothesis. Both determinants take an $m$-fold twist.
9. **l₀.** The guide says "least power of 3 above $27s$" without restriction. Lean: $l_0(s) = 3^{\lfloor\log_3 s\rfloor+4}$; this is the least power of 3 above $27s$ for $s \ge 1$ (as the docstring says), and $l_0(0) = 81$. The bound $l_0 \le 81s$ needs $s \ne 0$.
10. **Chosen place.** The guide says "prime dividing `D.piM`, half of those above $M = p_0p_1$" and lists it under the data. `D.IsChosen w` is `D.piM ∈ w.asIdeal` only (entry 49); "half of those above $M$" is not part of the definition, and the definition is in `New/Derivatives/Field/ChosenPlaces.lean`.
11. **Target form.** The guide says "parameter `D.targetParameter` at infinity". The Lean type uses the doubled parameter `D.paramW` $= 2\cdot$`targetParameter` on the numbering `D.basisNumber`, in a `typeKernel` (entries 94, 101). The guide's section 4 notes that `targetParameter` itself is not doubled.
12. **Prime sum.** The guide gives the sum over $1 \le \nu \le a$ of $\Lambda(\nu)(1-\chi_K(\nu))(y/\nu - \kappa(-\nu\sigma))_+$. Lean agrees and fixes one convention the guide omits: for ν not prime to $q_1$, $-\nu\sigma$ is σ itself, because `placeOfInt` is then the identity place (entry 76).
13. **Local prime sum and gain.** The guide describes `D.localPrimeSum` as "its part at $p$ divided by $2\log p$" and the gain as "the exponent of $p$ asked to divide the composite lift". Lean defines them by formulas (entry 81); the relation to `D.primeSum` is not part of the definition.
14. **c_B.** The guide writes $c_B = \prod\ell^{-g_\ell}$. Lean takes the product over the primes below $x_1$ with $\chi_K \ne 1$ and over $N$ only; the value is a rational number; `g_ℓ` uses an error term defined by choice (entry 82).
15. **Exceptional prime.** The guide: "an inert prime $p \not\equiv \pm1 \bmod m$ for which the place $-p^e$ is an a-place for some odd $e$ with $p^{e-1} < m$". Lean: four conditions on a natural number $p$ (not assumed prime) through the order $o_0$ and $\lceil\log_p m\rceil$ (entry 85). The equivalence of the two wordings for prime $p$ was not checked here.
16. **ϱ.** The guide gives $m = 2\varrho + 2$. Lean defines $\varrho = m/2 - 1$ with natural-number operations; $m = 2\varrho + 2$ is a lemma (entry 40).
17. **T and f.** The guide's size "$[x^{11}, x^{11}(\log b)^{1/5}]$" is the Lean bound for $T$ (`Magnitudes.lean:472`). The Lean upper bound for $f$ has the further factor $e^{c_P}$ (`hasLogBound_f`). The table at the head of `Sizes.lean` gives the rounded chain $x^{11} \le m^{22} = 2^s \le f \le q_1 \le x^{12}$.
18. **Label names.** The guide lists `Floors.PlaceData.IsCut`, `Selmer.clearingBound`, `Selmer.IsLiftSetting`, `Selmer.HasLiftTrace`, `Selmer.tieRelations`, `Selmer.evenClasses`, `Exchange.exchange_identity`. The scoping parser records the written names without these prefixes (`PlaceData.IsCut`, `clearingBound`, …). The namespace `New.Floors` was confirmed for `IsCut`; for the others take the namespace from `COV --list`.
19. **Weights "a/x₁" and "a/x".** The guide writes the weight at the b-places as $b = a/x$ and elsewhere $a/x_1$. Lean: `natB` and `natX * natB / natX₁` with natural-number division (exact by `dvd_natB`).
20. **Ω, q₂ carry `P`.** As the guide says, `P.q₂ s` and `P.bigOmega s` take the argument $s$; with data it is `D.towerExp`. No difference; recorded because the prefix misleads.

## 13. Mathlib names used often

Mathlib is not in the clone. Every entry here is "Mathlib, not opened": the meaning is the standard one as known to the writer of this glossary; a Statement that depends on a detail of one of these is marked INFERRED unless the reader is sure of it.

| Name | Standard meaning (Mathlib, not opened) |
|---|---|
| `ℕ`, `ℤ`, `ℚ`, `ℝ`, `ℂ`; `(x : ℝ)` | the number systems; a coercion written as a cast |
| natural-number `-`, `/` | truncated subtraction ($a - b = 0$ if $a < b$) and floor division |
| `⌊y⌋₊` (`Nat.floor`), `⌈y⌉₊` (`Nat.ceil`), `⌊y⌋` (`Int.floor`) | floor and ceiling as natural numbers (0 for negative $y$); integer floor |
| `Nat.log b n`, `Nat.clog b n` | $\lfloor\log_b n\rfloor$ and $\lceil\log_b n\rceil$ for $b \ge 2$, with value 0 in the degenerate cases ($b \le 1$, or $n = 0$ for `log`, $n \le 1$ for `clog`) |
| `Nat.Prime`, `Nat.Primes`, `Fact p.Prime` | primality; the subtype of primes; primality as an instance hypothesis |
| `NeZero n` | $n \ne 0$ as an instance hypothesis |
| `Nat.Coprime`, `a ≡ b [MOD n]` (`Nat.ModEq`), `∣` | coprimality, congruence, divisibility |
| `Nat.totient`, `φ` | Euler's function (the files open `Nat` to write `φ q`) |
| `ordCompl[ℓ] n` | $n$ divided by the largest power of ℓ dividing it |
| `padicValNat p n`, `padicNorm` | the $p$-adic valuation of a natural number; the $p$-adic norm on $\mathbb{Q}$ |
| `ZMod n`, `(ZMod n)ˣ`, `ZMod.unitsMap` | $\mathbb{Z}/n$, its units, and the reduction map of units for a divisor |
| `orderOf` | order of a group element (0 if infinite) |
| `Real.exp`, `Real.log`, `x ^ (t : ℝ)` (`Real.rpow`), `√` (`Real.sqrt`) | real exponential; logarithm with `log 0 = 0` and `log x = log |x|`; real power; square root (0 for negative arguments) |
| `1e12`, `1e6` | the numerals $10^{12}$, $10^6$ |
| `x⁺` (`posPart`) | $\max(x, 0)$ |
| `Set.Icc a b`, `Ioc`, `Ioo`; `Finset.Icc`, `Finset.range n` | closed, half-open, open intervals; finite intervals; $\{0,\dots,n-1\}$ |
| `∑ x ∈ s, f x`, `∏`, `∑' e, f e` (`tsum`) | finite sum, product; infinite sum (0 if not summable) |
| `IsLeast S a` | $a \in S$ and $a$ is a lower bound of $S$ |
| `∀ᶠ x in atTop, P x` (`Filter.Eventually`, `Filter.atTop`) | $P(x)$ for all sufficiently large $x$ |
| `Finset`, `#s` / `Finset.card`, `Fintype.card`, `Nat.card` | finite sets and cardinalities (`Nat.card` is 0 for infinite types) |
| `Classical.choose`, `Exists.choose`, `.choose_spec` | a chosen witness of an existence statement and its property |
| `NumberField K`, `𝓞 K` (`NumberField.RingOfIntegers`) | number field; its ring of integers |
| `NumberField.InfinitePlace K`, `InfinitePlace.mk` | infinite places of $K$; the place of a complex embedding |
| `IsTotallyComplex`, `IsCMField` | no real place; CM field |
| `NumberField.discr`, `rootDiscr` | discriminant; root discriminant $|\mathrm{disc}|^{1/[K:\mathbb{Q}]}$ (the project uses `rootDiscr_def`; not found as a definition in the clone, so taken to be Mathlib's or imported with it) |
| `classNumber` | class number |
| `differentIdeal`, `Ideal.absNorm` | the different; absolute norm of an ideal |
| `IsDedekindDomain.HeightOneSpectrum`, `.asIdeal` | nonzero prime ideals of a Dedekind domain; the underlying ideal |
| `CyclotomicField n K`, `IsCyclotomicExtension`, `IsCyclotomicExtension.zeta`, `Polynomial.cyclotomic`, `primitiveRoots`, `IsPrimitiveRoot ζ n` | the $n$-th cyclotomic extension of $K$; its characterisation; a chosen primitive root; cyclotomic polynomial; primitive roots; "ζ has exact order $n$" |
| `IsCyclotomicExtension.autEquivPow` | $\mathrm{Gal} \cong (\mathbb{Z}/n)^\times$ when the cyclotomic polynomial is irreducible |
| `IntermediateField ℚ ℂ`, `ℚ⟮a⟯` | subfields of $\mathbb{C}$; the subfield generated by $a$ |
| `Gal(L/K)` | the group of $K$-algebra automorphisms of $L$ |
| `DirichletCharacter R N`, `.changeLevel`, `.IsPrimitive`, `DirichletCharacter.LFunction`, `LFunctionTrivChar₁` | Dirichlet characters modulo $N$ with values in $R$; change of modulus; primitivity; the meromorphic $L$-function; the entire function $(s-1)L(s,\chi_0)$ extended to $s = 1$ |
| `riemannZeta` | the Riemann zeta function |
| `ArithmeticFunction.vonMangoldt` (`Λ`), `ArithmeticFunction.vonMangoldt.residueClass a` | von Mangoldt function; the function $n \mapsto \Lambda(n)$ if $n \equiv a \bmod q$ and 0 otherwise, real-valued |
| `quadraticChar`, `jacobiSym`, `legendreSym` | quadratic character of a finite field; Jacobi and Legendre symbols |
| `MulChar R S` | multiplicative characters of $R$ with values in $S$ (0 on non-units) |
| `logDeriv f` | $f'/f$ |
| `Real.eulerMascheroniConstant` | Euler's constant γ |
| `Padic`, `ℚ_[p]`, `ℤ_[p]`, `PadicAlgCl p`, `ℂ_[p]` (`PadicComplex`) | $p$-adic numbers and integers; the algebraic closure of $\mathbb{Q}_p$ with its norm; its completion $\mathbb{C}_p$ |
| `ValuationSubring`, `Valuation.comap`, `NormedField.valuation` | valuation subrings; pull-back of a valuation; the valuation of a normed field |
| `Matrix m n R`, `GL n R`, `det`, `ᴴ`, `⬝ᵥ`, `*ᵥ`, `Matrix.map`, `diagonal`, `fromBlocks`, `PosDef` | matrices, general linear group, determinant, conjugate transpose, dot product, matrix–vector product, entrywise map, diagonal and block matrices, positive definiteness |
| `Submodule R M`, `span`, `comap`, `map`, `⊓`, `⊔`, `⨅`, `⨆`, `⊤`, `⊥`, `.subtype`, `LinearMap.range`, `.ker` | submodules and their lattice operations; inclusion; image and kernel |
| `M →ₗ[R] N`, `→ₗ⋆[ℂ]`, `∘ₗ`, `≃ₗ`, `→*`, `≃*`, `→+*`, `≃+*`, `→ₐ[R]` | linear, conjugate-linear, composed linear maps; linear equivalences; monoid, ring and algebra homomorphisms and isomorphisms |
| `Module.finrank`, `LinearIndependent`, `Module.End`, `LinearMap.det`, `LinearMap.adjoint` | dimension (0 if infinite), linear independence, endomorphisms, determinant, adjoint |
| `InnerProductSpace ℂ V`, `⟪x, y⟫_ℂ`, `inner`, `ᗮ`, `orthogonalProjection` | complex inner product spaces (conjugate-linear in the first variable), orthogonal complement and projection |
| `LinearMap.normDet` | not found as a definition in the clone; by the head note of `Lib/General/LinearAlgebra/GramDeterminant.lean`, $(\mathrm{normDet}\,u)^2 = \det(u^*u)$. INFERRED |
| `MonoidAlgebra ℂ G`, `Representation k G V`, `.asAlgebraHom` | group algebra; representations; the action of the group algebra |
| `Subgroup G`, `.subgroupOf`, `.comap`, `.map`, `Subgroup.pi` | subgroups and their operations |
| `star`, `starRingEnd ℂ`, `starRingAut`, `unitary R` | the involution (complex conjugation on $\mathbb{C}$ and on a CM field as instanced by the project); the unitary elements |
| `Polynomial`, `k[X]`, `.Monic`, `Squarefree`, `Irreducible`, `.natDegree`, `.coeff`, `.IsRoot`, `aeval`, `MvPolynomial`, `MvPowerSeries` | polynomials and their predicates; multivariate polynomials and power series |
| `AlgebraicClosure k` | an algebraic closure of $k$ |
| `IsLocalRing.ResidueField` | residue field of a local ring |
| `Function.Embedding` (`↪`), `Equiv` (`≃`), `Sum` (`⊕`), `Sigma` (`Σ`, `(i : ι) × α i`), `Fin n`, `Unit`, `Bool` | injections, bijections, disjoint unions, dependent pairs, $\{0,\dots,n-1\}$, one-point type, two-point type |
| `ℤˣ` | $\{\pm1\}$ |
| `MeasureTheory.Integrable`, `∫ x, f x ∂μ` | integrability; the Bochner integral (0 if not integrable) |
| `Meromorphic`, `Measurable`, `Continuous`, `IsOpen` | the usual analytic and topological predicates |
| `Filter`, `cofinite` | filters; the cofinite filter ("for almost all") |
| `outParam`, `Prop`, `Type`, `Sort*` | elaboration marker for output parameters; universes |

## 14. Unresolved

- Entries marked [PART] or [DOC] (17, 51, 57, 84, 96, 97, 99, 105, 106, 113, 114, 117, 120, 122, the lists of entry 128, and section 10 except where marked) give the located declaration and quote only part of it. They fix the word and the place; the reader opens the rest.
- `D.exists_char_hasWeight`, `D.exists_space_isStd_of_le_and_gram_eq_of_lt`, `D.exists_err_gaugeLe_compositeLift`, `D.exists_poincareAt_eq_poincareMap_comp`: the existence statements behind the chosen objects `chiZero`, `chiM`, `spaceY`, `divisibilityError`, `besselPoint`, `besselForm` were not opened.
- `Data.gridParam` (`New/UpperBound/Objects/Parameters.lean:97`), behind `paramY`: `def gridParam (j : ℕ) (τ : D.Φ) : HCParam (D.gridSigns z o i j) := fun x : D.GridIndex z i j ↦ let y : ℤ := (D.gridBlockEquiv x).elim (Sum.elim (fun n : Fin (D.r + z.toNat) ↦ 2 * D.targetParameter τ n.val) fun (l, b) ↦ 2 * D.liftWeight (l + 1) τ + D.t - 1 - 2 * b) fun (l, b) ↦ D.t - 1 - 2 * (D.liftWeight (l + 1 + o) τ + z.toNat) - 2 * b; bif z then y + 1 else if (j + i) % 2 = 1 then y - 1 else y`. Quoted, not glossed: `gridBlockEquiv` and `gridSigns` were not opened.
- `weightRep`, `WeylIndex`, `stdSpace`, `stdForm`, `congruenceGL`, `dsKernel`, `formRep`, `levelRep`, `toAlgForm`, `formLift`, `integralAway`, `placeOfEmb`, `w.q`: used in quoted definitions, not opened.
- The hidden binders (section variables) of the entries from `Rows.lean`, `Columns.lean`, `RowChain.lean`, `ShortColumns.lean`, `MarkedPrimes.lean`, `TestedForms.lean` were read only as far as the `variable` lines at the top of their sections; take the binders from `COV --list`.
- `rootDiscr`, `PadicAlgCl`, `LinearMap.normDet`: no defining declaration was found in the clone by search; listed under Mathlib on that ground.
- Statements of the guide about `Lib` (section 1, last paragraph) and its words for objects of `New/Congruences`, `New/Spanning`, `New/Determinant` beyond those located in section 10 were not compared with Lean text.
- Section 12, items 6 and 15: the comparison stops at the definitions; the guide's wording may be equivalent through lemmas that were not opened.
