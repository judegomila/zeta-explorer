#!/usr/bin/env python3
"""Copy the unit files of record into units/ and apply the verified corrections.
Run: scripts/memcap.sh 8 python3 -I build/apply_fixes.py
Each correction comes from the "To repair" list of the unit's check file and is verified here against the
Lean file (a text test written beside it). The files of the reading (ORIG) are not changed.
Writes FIXES.md and build/fixes.json."""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

if os.path.isdir(os.path.join(ORIG, "units")):
    for f in sorted(os.listdir(os.path.join(ORIG, "units"))):
        if re.match(r"G\d\d\d\.", f): shutil.copyfile(os.path.join(ORIG, "units", f), os.path.join(UNITS, f))
else: sys.exit("the units of the reading are not at " + ORIG + "; apply_fixes.py starts from them")

def lean(path): return open(os.path.join(SRC, path), encoding="utf-8").read().split("\n")
def norm(s): return re.sub(r"\s+", " ", s).strip()
log = []

class Unit:
    def __init__(s, uid): s.uid = uid; s.p = os.path.join(UNITS, uid + ".md"); s.L = open(s.p, encoding="utf-8").read().split("\n")
    def save(s): open(s.p, "w", encoding="utf-8").write("\n".join(s.L))
    def span(s, k):
        a = b = None
        for i, ln in enumerate(s.L):
            m = HEAD.match(ln)
            if m and int(m.group(1)) == k: a = i; s.h = m
            elif a is not None and b is None and (ln.startswith("#### ") or ln.startswith("### ") or ln.startswith("## ")): b = i
        return a, b if b is not None else len(s.L)
    def block(s, k):
        a, b = s.span(k); i = next(j for j in range(a, b) if s.L[j].startswith("```lean"))
        j = next(j for j in range(i + 1, b) if s.L[j].startswith("```"))
        return i + 1, j

def text_fix(uid, k, old, new, check, why, where=None):
    """Replace old by new once, inside entry k (or, k None, in the line range of the section `where`)."""
    U = Unit(uid)
    if k is not None: a, b = U.span(k); ref = "entry %d, `%s`, %s:%s" % (k, U.h.group(2), U.h.group(4), U.h.group(5))
    else:
        a = next(i for i, l in enumerate(U.L) if l.startswith(where)); b = next(i for i in range(a + 1, len(U.L)) if U.L[i].startswith("## ")); ref = where[3:]
    hits = [i for i in range(a, b) if old in U.L[i]]
    assert len(hits) == 1 and U.L[hits[0]].count(old) == 1, (uid, k, old, hits)
    path, test = check; src = "\n".join(lean(path)); assert test(src), (uid, k, "Lean test failed")
    U.L[hits[0]] = U.L[hits[0]].replace(old, new); U.save()
    log.append({"unit": uid, "entry": k, "where": ref, "kind": "wording", "old": old, "new": new, "verified": why, "lean_file": path})

def quote_fix(uid, k, last_line, why):
    """Replace the quoted Lean block of entry k by the file lines from the declaration line to last_line
    (the end of the statement). Test: the old block equals the new one with comment and docstring lines removed,
    or is a prefix of it (a quote cut inside the statement)."""
    U = Unit(uid); i, j = U.block(k); old = U.L[i:j]
    F = lean(U.h.group(4)); L0 = int(U.h.group(5)); S0 = L0
    if last_line is None:  # find the end (and a start up to 2 attribute lines above): file lines minus comment lines = old block
        found = False
        for S0 in (L0, L0 - 1, L0 - 2):
            for last_line in range(L0, L0 + 80):
                c = [x for x in F[S0 - 1:last_line] if not re.match(r"^\s*(/--.*-/|--.*)$", x)]
                if c: c[-1] = re.sub(r"\s*:=(\s*by)?\s*$", "", c[-1])
                if norm(" ".join(c)) == norm(" ".join(old)): found = True; break
            if found: break
        if not found: raise AssertionError((uid, k, "end of quote not found"))
    new = F[S0 - 1:last_line]
    new[-1] = re.sub(r"\s*:=(\s*by)?\s*$", "", new[-1])
    nn = norm(" ".join(new)); oo = norm(" ".join(old))
    dropped = [x for x in new if re.match(r"^\s*(/--.*-/|--.*)$", x)]
    kept = [x for x in new if x not in dropped]
    if oo == norm(" ".join(kept)) and dropped: mode = "restored %d comment or docstring line(s) that the quote had left out" % len(dropped)
    elif nn.startswith(oo) and len(nn) > len(oo): mode = "completed a quote that was cut inside the statement"
    else: raise AssertionError((uid, k, "block is neither a prefix nor the file minus comments"))
    U.L[i:j] = new; U.save()
    log.append({"unit": uid, "entry": k, "where": "entry %d, `%s`, %s:%s" % (k, U.h.group(2), U.h.group(4), U.h.group(5)),
                "kind": "Lean quote", "old": "\n".join(old), "new": "\n".join(new), "verified": mode + "; new block = file lines %d to %d (%s)" % (S0, last_line, why),
                "lean_file": U.h.group(4)})

# ---- quotes cut inside the statement (the cut fell on an inner `:=`)
quote_fix("G010", 118, 337, "check G010: the rest of `hA` and the conclusion")
quote_fix("G096", 134, 510, "check G096: the value of `F`, the hypotheses of (c) and its conclusion")
quote_fix("G128", 36, 437, "check G128: the structure-instance field")
quote_fix("G078", 92, 385, "check G078: the named argument `(Γ := ...)`")
quote_fix("G135", 211, 1023, "check G135: the value of `a` and the conclusion")
# ---- quotes that left out field docstrings or a comment line (end of the quote found by the test)
for uid, k, why in [("G037", 65, "check G037: three field docstrings"), ("G127", 43, "check G127: eleven field docstrings"),
                    ("G066", 64, "check G066: three field docstrings"), ("G105", 118, "check G105: four field docstrings"),
                    ("G106", 190, "check G106: one field docstring"), ("G101", 27, "check G101: comment line 31"),
                    ("G101", 164, "check G101: eight field docstrings")]:
    quote_fix(uid, k, None, why)

# ---- wording, one phrase each
N = "src/New/"; B = "src/Lib/"
text_fix("G021", 100, r"\Big(\prod_{a\in n'}\mu_v^{2(\varrho-e(a))}/N\Big)", r"\Big(\prod_{a\in n'}\big(\mu_v^{2(\varrho-e(a))}/N\big)\Big)",
         (N + "Spanning/Unfolding/Setup.lean", lambda s: "(∏ a : n, S.realM v ^ (2 * (𝔰.ϱ - e a)) / S.N : ℝ) *" in s),
         "Setup.lean:710 has `(∏ a : n, S.realM v ^ (2 * (𝔰.ϱ - e a)) / S.N : ℝ)`: the division by `S.N` is inside the product")
def eleven(s):
    a = s.index("class IsAdmissible : Prop where"); b = s.index("\n\n", a)
    return len(re.findall(r"^  [A-Za-z_][A-Za-z_0-9']*(?: \([^\n]*?\))? ?:(?: |$)", s[a:b], re.M)) == 11
text_fix("G028", None, "a class of ten conditions", "a class of eleven conditions", (N + "Spanning/Unfolding/Setup.lean", eleven),
         "the class `IsAdmissible` at Setup.lean:501 has eleven fields (counted by the script)", where="## Notation")
text_fix("G044", 77, r"\texttt{hookNumber}\ \varkappa_X\cdot", r"\texttt{hookNumber}\ \varkappa_X\ (\texttt{rankAt}\ \_\mapsto n)\cdot",
         (N + "OneLift/HeckeValues/CharacterLiftNorm.lean", lambda s: "hookNumber X.descentPair.columnCount (rankAt fun _ : NumberField.InfinitePlace E ↦ n) *" in s),
         "CharacterLiftNorm.lean:576 has `hookNumber X.descentPair.columnCount (rankAt fun _ : NumberField.InfinitePlace E ↦ n)`")
text_fix("G059", 205, "For a field $E$ with a `PlaceEmbedding`", "For a number field $E$ with a `PlaceEmbedding`",
         (B + "Adelic/Adeles/AdditiveCharacter.lean", lambda s: s.split("\n")[245].startswith("variable (E : Type*) [Field E] [PlaceEmbedding E] [NumberField E]")),
         "AdditiveCharacter.lean:246 `variable (E : Type*) [Field E] [PlaceEmbedding E] [NumberField E] ...` is in scope at line 253, and the type `𝔸 E` uses it")
text_fix("G074", 140, r"$n\ne0$ with `h_fix`,", r"$n\ne0$, and `cyclotomicCharMod Ω n g = 1` for all $g\in\Gamma$ (hypothesis `h_fix`),",
         (B + "ClassField/Global/ExistenceTheorem.lean", lambda s: "lemma mem_sup_of_kummerChar_artinMap_eq_one (h_fix : ∀ g : Γ, cyclotomicCharMod Ω n g = 1)" in s),
         "ExistenceTheorem.lean:585 has `(h_fix : ∀ g : Γ, cyclotomicCharMod Ω n g = 1)`")
text_fix("G022", 77, r"(b) there exists $\tau\in E$ with $\gamma=1+M\,\Gamma(x,u,s,\tau)$.", r"(b) there exists $\tau\in E$ with $\gamma=1+M\,\Gamma(x,u,s,\tau)$ for $J$ = `S.ratGram`.",
         (N + "Spanning/Unfolding/ReducedPoints.lean", lambda s: "(x * (uᴴ * S.ratGram) -\n                (u + x * (τ • (uᴴ * S.ratGram * u) - s)) * (xᴴ * S.ratGram))" in s),
         "ReducedPoints.lean:147 to 150: the matrix is written with `S.ratGram`")
text_fix("G048", 141, "[BQ] without `[Nonempty n]`, [T].", "[BQ] without `[Nonempty n]` (`omit [Nonempty n] in`), and with [T].",
         (N + "Congruences/FirstOrder/AuxiliaryPrimeTie.lean", lambda s: s.split("\n")[389] == "omit [Nonempty n] in"),
         "AuxiliaryPrimeTie.lean:390 is `omit [Nonempty n] in`; no other `omit` applies to line 397")
text_fix("G048", None, "- `four_mul_sq_dvd O e`: $4\\,", "- `four_mul_sq_dvd O e`, for every coefficient ring $O$ and every $e\\in\\mathrm{Fin}\\,t$ with $0<e$: $4\\,",
         (N + "Congruences/FirstOrder/EvenClasses.lean", lambda s: "four_mul_sq_dvd (O : CoeffRing ℓ) (e : {e : Fin t // 0 < (e : ℕ)}) :" in s),
         "EvenClasses.lean:122 has `four_mul_sq_dvd (O : CoeffRing ℓ) (e : {e : Fin t // 0 < (e : ℕ)})`", where="## Notation")
text_fix("G138", 143, r"\bar P\big](g^-,h).$$", r"\bar P\big](g^-,h).$$ Here $\bar\epsilon$ = `𝔪.normNegOne`, the image in the units of the residue ring of $\mathfrak m$ of the chosen element of norm $-1$ under `𝔪.reduction` (entry 141); it is not a complex conjugate.",
         (B + "Weil/DualPair/KernelLaws.lean", lambda s: "conj (Ψ (𝔪.normNegOne⁻¹ • x))" in s and "def Modulus.normNegOne : 𝔪.ResidueRingˣ := Weil.normNegOne.map 𝔪.reduction.toMonoidHom" in s),
         "KernelLaws.lean:396 has `conj (Ψ (𝔪.normNegOne⁻¹ • x))`; line 335 defines `Modulus.normNegOne` as `Weil.normNegOne.map 𝔪.reduction.toMonoidHom`")
text_fix("G050", 188, r"\le \sum_b v_O\big(\det(\rho((g_0)_b) - 1)\big).$$", r"\le \sum_b v_O\big(\det(\rho((g_0)_b) - 1)\big).$$ Here $\mathrm{Sel}(L')$ = `selmerModule ρ S L' (QuotSpan (ℓ ^ M : O))` and $\mathrm{ties}_i(\{P_0\})$ = `tieRelations {P₀} d i`.",
         (N + "Congruences/Selmer/Untied.lean", lambda s: "relLength (selmerModule ρ S L (QuotSpan (ℓ ^ M : O)))\n        (selmerModule ρ S (L ∪ tieRelations {P₀} d i) (QuotSpan (ℓ ^ M : O))) ≤" in s),
         "Untied.lean:548 to 549")
text_fix("G015", 65, r"For $j$, $v \in \mathcal{S}_j$, $\Psi$ and $\varphi \in \mathcal{F}_j$:",
         r"For a natural number $j$, $v \in \mathcal{S}_j$, a function $\Psi$ from the matrices with rows $X_{j+1}$ and columns $X_j$ over `LocProd D.nonInducedPlaces` to $\mathbb{C}$ (not a function on `D.Translations`), and $\varphi \in \mathcal{F}_j$:",
         (N + "UpperBound/Divisibility/ValuationAtLevel.lean", lambda s: "(Ψ : Matrix (D.X (j + 1)) (D.X j) (LocProd D.nonInducedPlaces) → ℂ) (φ : D.FormX j) :" in s),
         "ValuationAtLevel.lean:283 has `(Ψ : Matrix (D.X (j + 1)) (D.X j) (LocProd D.nonInducedPlaces) → ℂ)`")
text_fix("G036", 56, r"$0\le\rho$, $\rho\neq0$ near $1$,", r"`ρ : GInf E (t' ⊕ᵥ s) → ℝ` with $0\le\rho$ and $\rho(h)\ne0$ for all $h$ in a neighbourhood of $1$ in `GInf E (t' ⊕ᵥ s)`,",
         (N + "Determinant/Exchange/LargeTriple.lean", lambda s: "(hn : 2 ∣ card n) {ρ : GInf E (t' ⊕ᵥ s) → ℝ} (hρ₀ : 0 ≤ ρ)\n    (hρ_ne_near_one : ∀ᶠ h : GInf E (t' ⊕ᵥ s) in nhds 1, ρ h ≠ 0)" in s),
         "LargeTriple.lean:1166 to 1167")
chk82 = ("src/Lib/Cohomology/Hodge/GrothendieckSymbol.lean", lambda s: "(f i).snd j - ∑ l, N i l * (g l).snd j ∈ span (Set.range v))" in s and "(ha : N.det - algebraMap k c.baseAlg a * M.det ∈ span (Set.range v))" in s)
text_fix("G082", 139, r"\mathrm{snd}(g_l)_j\in\mathrm{span}\{v_i\}$;", r"\mathrm{snd}(g_l)_j\in\mathrm{span}(\texttt{Set.range}\ v)$, the ideal generated by all entries of $v$;", chk82,
         "the Lean hypothesis `hN` has `span (Set.range v)`")
text_fix("G082", 139, r"a\det M\in\mathrm{span}\{v_i\}$.", r"a\det M\in\mathrm{span}(\texttt{Set.range}\ v)$, the same ideal.", chk82, "the Lean hypothesis `ha` has `span (Set.range v)`")
chk124 = (B + "Shimura/GoodReduction/MultiplicativeNorm.lean", lambda s: s.split("\n")[66].strip() == "{β c d : R} [IsFullRankLattice L]" and "IsFullRankLattice" not in "\n".join(s.split("\n")[809:817]) and "full" not in "\n".join(s.split("\n")[809:817]).lower())
text_fix("G124", 113, "**Docstring.** agrees", "**Docstring.** differs (DD6)", chk124, "the docstring (lines 810 to 817) does not state `[IsFullRankLattice L]` (section variable, line 67)")
text_fix("G124", None, "98–102, 107–112 as well", "98–102, 107–113 as well", chk124, "entry 113 added to the list of DD6 (same omission)", where="## Docstring differences")

json.dump(log, open(os.path.join(LE, "build", "fixes.json"), "w"), ensure_ascii=False, indent=1)
W = ["# Corrections applied in long-edition/units/\n",
     "Generated by `build/apply_fixes.py`. The unit files of the reading are unchanged; the copies in `units/` differ from them in the %d places below and nowhere else. Each correction was asked for in the \"To repair\" list of the unit's check file and is verified by the script against the Lean file named. Items of the check files that are not listed here were not changed; they stand in the errata of the final volume.\n" % len(log)]
for i, x in enumerate(log, 1):
    W.append("## %d. %s, %s (%s)\n" % (i, x["unit"], x["where"], x["kind"]))
    if x["kind"] == "wording": W.append("- old: %s\n- new: %s" % (x["old"], x["new"]))
    else: W.append("Old block:\n\n```lean\n%s\n```\n\nNew block:\n\n```lean\n%s\n```" % (x["old"], x["new"]))
    W.append("- verified: %s (`%s`)\n" % (x["verified"], x["lean_file"]))
open(os.path.join(LE, "FIXES.md"), "w", encoding="utf-8").write("\n".join(W) + "\n")
print(len(log), "corrections applied")
