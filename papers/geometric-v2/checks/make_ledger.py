# make_ledger.py -- writes ../sections/A-ledger.tex from the Lean files of grh-lean (read only).
# Each entry is the text of a declaration from its keyword up to (not including) the proof,
# transliterated to ASCII by the table MAP.  verify_ledger.py re-reads the Lean files and
# compares.  Usage: python3 -I make_ledger.py /path/to/grh-lean/grh/src
import sys, re, io
SRC = sys.argv[1]
MAP = {'ℂ':'C','ℝ':'R','ℕ':'N','ℤ':'Z','≤':'<=','≥':'>=','≠':'!=','∀':'forall ','∃':'exists ',
 '∈':' in ','∣':'|','→':'->','↦':'|->','∧':'/\\','∨':'\\/','¬':'not ','φ':'phi','ε':'eps','σ':'sigma',
 'τ':'tau','ι':'iota','δ':'delta','β':'beta','ξ':'xi','ψ':'psi','Θ':'Theta','ϑ':'theta','κ':'kappa',
 'λ':'lambda','Λ':'Lambda','χ':'chi','ρ':'rho','γ':'gamma','μ':'mu','ν':'nu','π':'pi','Φ':'Phi','α':'alpha',
 '₀':'_0','₁':'_1','₂':'_2','₊':'_+','⌊':'floor(','⌋':')','√':'sqrt ','∑':'sum ','⨆':'sup ','↥':'',
 '⁺':'^+','ˣ':'^x','ᶠ':'^f','≃':'~=','⟨':'<','⟩':'>','⁻':'^-','¹':'1','²':'^2','·':'.','×':'x','∘':' o ',
 '⬝':'.','ᵥ':'_v','↑':'^','𝓝':'nhds','∫':'int ','≡':'==','∏':'prod ','⊤':'top','⊥':'bot','∞':'oo','𝔭':'p','𝒪':'O',
 '≈':'~','−':'-','…':'...','’':"'",'‖':'||','ᵉ':'^e','⊆':' subset ','∩':' inter ','∪':' union ','∅':'empty','𝓞':'O','ζ':'zeta','ᾱ':'alpha-bar','β̄':'beta-bar','′':"'",'ö':'oe','é':'e'}
def translit(t):
    out = []
    for ch in t:
        if ord(ch) < 128: out.append(ch)
        elif ch in MAP: out.append(MAP[ch])
        else: out.append('<U+%04X>' % ord(ch))
    return ''.join(out)
# (label, file, keyword+name as it appears at line start, namespace note)
ENTRIES = [
 ('J1', 'New/Reduction/ShortAndEnough.lean', 'theorem span_short_integralRamified_eq_top', 'New.Data'),
 ('J2', 'New/Reduction/ShortAndEnough.lean', 'theorem indexLe_normalizedPoincare', 'New.Data'),
 ('J3', 'New/Reduction/ShortAndEnough.lean', 'theorem enough_forms', 'New.Data'),
 ('J4', 'New/Determinant/Twist/LongForms.lean', 'theorem integral_forms_long', 'New.Data'),
 ('J5', 'New/Reduction/Data/Existence.lean', 'theorem eventually_exists_data ', 'New'),
 ('J6', 'New/Reduction/Zeros/PrimeNumberTheorem.lean', 'theorem eventually_abs_primeRemainder_le', 'New'),
 ('J7', 'Lib/Analytic/QuadraticTwist.lean', 'lemma exists_entireL_quadTwist_ne_zero', 'New'),
 ('J8(a)', 'New/Reduction/Data/Magnitudes.lean', 'lemma scale_inequalities', 'New.Data'),
 ('J8(b)', 'New/Reduction/Data/Magnitudes.lean', 'lemma le_constantBound', 'New.Data'),
 ('J8(c)', 'New/Reduction/Data/Magnitudes.lean', 'lemma cast_a', 'New.Data'),
 ('J8(d)', 'New/Reduction/Data/Magnitudes.lean', 'lemma cast_weight', 'New.Data'),
 ('J8(e)', 'New/Reduction/PrimeSums.lean', 'lemma card_aPlaces', 'New.Data'),
 ('J8(f)', 'New/Reduction/PrimeSums.lean', 'lemma f_eq_card_aPlaces_mul', 'New.Data'),
 ('J8(g)', 'New/Reduction/PrimeSums.lean', 'lemma card_filter_mem_bPlaces', 'New.Data'),
 ('J8(h)', 'New/Reduction/PrimeSums.lean', 'lemma mainAmount_nonneg', 'New.Data'),
 ('J8(i)', 'New/Reduction/IntegralTargetForms.lean', 'lemma normSqAt_targetLattice', 'New.Data'),
 ('Def: weights', 'New/Reduction/Zeros/PrimeError.lean', 'def lambdaKResidueClass', 'New'),
 ('Def: partial sums', 'New/Reduction/Zeros/PrimeError.lean', 'def lambdaKSum', 'New'),
 ('Def: G', 'New/Reduction/Zeros/PrimeError.lean', 'def logDerivMean', 'New'),
 ('Def: remainder', 'New/Reduction/Zeros/PrimeError.lean', 'def primeRemainder', 'New'),
 ('Def: a', 'New/Reduction/Data/AdmissibleData.lean', 'def a ', 'New.Data'),
 ('Def: a-places', 'New/Reduction/Data/AdmissibleData.lean', 'def aPlaces', 'New.Data'),
 ('Def: prime sum', 'New/Reduction/Data/AdmissibleData.lean', 'def primeSum', 'New.Data'),
 ('Def: error unit', 'New/Reduction/Data/AdmissibleData.lean', 'abbrev errorUnit', 'New.Data'),
 ('Def: expected value', 'New/Reduction/PrimeSums.lean', 'def mainPrimeSum', 'New.Data'),
 ('Def: total remainder', 'New/Reduction/PrimeSums.lean', 'def totalRemainder', 'New.Data'),
 ('Def: squared norm', 'New/Reduction/Lattices/TwistedLattice.lean', 'def normSqAt', 'New.TwistedLattice'),
 ('Def: covolume', 'New/Reduction/Lattices/TwistedLattice.lean', 'def CovolumeLe', 'New.TwistedLattice'),
 ('Def: index', 'New/Reduction/Lattices/TwistedLattice.lean', 'def IndexLe', 'New.TwistedLattice'),
 ('Def: polar', 'Lib/Analytic/EntireLFunction.lean', 'def IsPolar', 'New'),
 ('Replaced: Landau', 'Lib/Analytic/Landau.lean', 'lemma IsPolar.landau', 'New'),
 ('Replaced: polar remainder', 'New/Reduction/Zeros/PrimeError.lean', 'lemma isPolar_primeRemainder', 'New'),
 ('Replaced: criterion', 'New/Reduction/Zeros/Criterion.lean', 'theorem New.LFunction_ne_zero_of_primeRemainder_le', '(root)'),
 ('Replaced: main inequality', 'New/Reduction/MainInequality.lean', 'theorem star_inequality', 'New'),
 ('Replaced: remainder identity', 'New/Reduction/PrimeSums.lean', 'lemma totalRemainder_eq', 'New.Data'),
 ('Replaced: one-sided bound', 'New/Reduction/OneSidedBound.lean', 'theorem eventually_primeRemainder_le_rpow', 'New'),
 ('Replaced: final statement', 'New/Reduction/OneSidedBound.lean', 'theorem grh', 'New'),
 ('Statement', 'Statements.lean', 'def DirichletLNonvanishingRightOfHalf', '(root)'),
]
def extract(path, head):
    """Declaration text from the line starting with `head`.  Definitions: up to the first blank
    line.  Lemmas and theorems: up to (not including) the first ' :=' (start of the proof)."""
    L = io.open(SRC + '/' + path, encoding='utf8').read().split('\n')
    for i, l in enumerate(L):
        if l.startswith(head):
            out = []
            for j in range(i, min(i + 60, len(L))):
                if L[j].strip() == '': break
                out.append(L[j])
            text = '\n'.join(out)
            if not (head.startswith('def ') or head.startswith('abbrev ')):
                k = text.find(' :=')
                if k >= 0: text = text[:k]
            return i + 1, text.split('\n')
    raise SystemExit('not found: %s in %s' % (head, path))
if __name__ == '__main__':
    tex = ['% generated by checks/make_ledger.py from grh-lean @72fead10; do not edit by hand', '']
    unknown = set()
    for lab, path, head, ns in ENTRIES:
        line, body = extract(path, head)
        t = translit('\n'.join(body)).rstrip()
        unknown |= set(re.findall(r'<U\+[0-9A-F]{4}>', t))
        tex.append(r'\noindent\textbf{%s.} \rpath{src/%s}, line %d; namespace \texttt{%s}.' % (lab, path, line, ns.replace('_', r'\_')))
        tex.append(r'\begin{verbatim}')
        # wrap long lines at 86 characters for the page; the wrap is marked by a trailing backslash
        for ln in t.split('\n'):
            while len(ln) > 86:
                cut = ln.rfind(" ", 0, 85)
                if cut < 40: cut = 85
                tex.append(ln[:cut] + ' \\')
                ln = '      ' + ln[cut:].lstrip()
            tex.append(ln)
        tex.append(r'\end{verbatim}')
        tex.append('')
    io.open('../sections/A-ledger-entries.tex', 'w', encoding='ascii').write('\n'.join(tex))
    print('entries:', len(ENTRIES), 'unknown characters:', sorted(unknown))
