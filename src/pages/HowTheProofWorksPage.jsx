import React from 'react';
import { Link } from 'react-router-dom';
import { EditorialHeader, InlineMath, BlockMath } from '../components/editorial/PostLayout.jsx';
import ConceptTerm from '../components/ConceptTerm.jsx';
import { RH_FORMAL_PROOF_STATUS } from '../data/program-status-current.js';
import { SecondClaimedRouteNote } from '../components/ProgramStatus.jsx';
import {
  HalfPlaneDiagram,
  PrimeWeightsDiagram,
  ChainDiagram,
  RampDiagram,
  ShareDiagram,
  LatticeDiagram,
  TwoBoundsDiagram,
  BoxDiagram,
  FolderBarsDiagram,
  ShareOfArgumentDiagram,
  NEW_FOLDERS,
} from '../components/proof-page/ProofDiagrams.jsx';
import '../styles/how-the-proof-works.css';

/* /how-the-proof-works — an exposition of how the Lean development grh-lean
   (commit 72fead10, readable edition) arrives at its final declaration, told
   through the lattice picture of its three theorems.

   Static and import-light: text, KaTeX and inline SVG only; no data bundle.

   Rules of the page:
   - every statement is taken from the documents under papers/ of this
     repository (reader's edition of grh-lean: the argument, geometric reduction,
     companion note, concordance, geometric form of the argument) and from the Lean files they cite; the list is at the end;
   - "Theorem" means: statement of a declaration of grh-lean accepted by the
     Lean kernel. The page does not state in its own voice that the Riemann
     Hypothesis, or any statement on zeros, is proved;
   - each step says what is theorem, what is this project's reading, and what
     is analogy; simplifications are marked "Simplified:". */

const r = String.raw;

const REPO = 'https://github.com/judegomila/zeta-explorer/blob/main/';
const GRH = 'https://github.com/lsernau/grh-lean';
const GRH_SRC = `${GRH}/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/`;
const PDF_SHORT = `${REPO}papers/short-proof/Short_Proof_Readers_Edition.pdf`;
const PDF_NOTE = `${REPO}papers/geometric-v2/Deduction_From_ABC_Standard_Notation.pdf`;
const PDF_GEO = `${REPO}papers/geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf`;
const PDF_FORM = `${REPO}papers/geometric-form/Geometric_Form_Of_The_Argument.pdf`;
const RUBINSTEIN = 'https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf';
const LIU = 'https://arxiv.org/abs/2611.38136v1';

const Ext = ({ href, children }) => <a href={href} target="_blank" rel="noreferrer">{children} ↗</a>;
const M = ({ children }) => <InlineMath tex={children} />;
const MB = ({ children }) => <div className="hp-math"><BlockMath tex={children} /></div>;
const Simp = () => <span className="hp-simp">Simplified:</span>;

/* A Lean declaration: name as plain text, and the file as a link where the path
   was read in the reader's edition and confirmed in the repository at 72fead10. */
function Lean({ name, file }) {
  return (
    <span className="hp-lean">
      Lean: <code>{name}</code>
      {file && <>; <a href={`${GRH_SRC}${file}`} target="_blank" rel="noreferrer">{file} ↗</a></>}
    </span>
  );
}

/* "h_main", "Y_m", "χ_d" in a plain string are set with a subscript. */
function subs(text) {
  if (typeof text !== 'string' || !text.includes('_')) return text;
  return text.split(/_([A-Za-z0-9ϑ]+)/).map((part, i) => (i % 2 === 1 ? <sub key={i}>{part}</sub> : part));
}

function Fig({ children, caption }) {
  return (
    <figure className="hp-fig">
      <div className="frame">{children}</div>
      <figcaption>{subs(caption)}</figcaption>
    </figure>
  );
}

function Precise({ children, label = 'Precise statement and Lean names' }) {
  return (
    <details className="hp-precise">
      <summary>{label}</summary>
      <div className="body">{children}</div>
    </details>
  );
}

function Kinds({ theorem, reading, analogy }) {
  return (
    <dl className="hp-kinds">
      <div><dt>Theorem</dt><dd>{subs(theorem)}</dd></div>
      <div><dt>Our reading</dt><dd>{subs(reading)}</dd></div>
      <div><dt>Analogy</dt><dd>{subs(analogy)}</dd></div>
    </dl>
  );
}

function More({ children }) {
  return (
    <div className="hp-more">
      <span className="lbl">Where to read more</span>
      <ul>{children}</ul>
    </div>
  );
}

const RubinsteinLine = ({ where }) => (
  <li>
    <Ext href={RUBINSTEIN}>M. O. Rubinstein, An outline of the shortened proof of the Riemann hypothesis</Ext>
    {where ? ` (${where})` : ''}: an outline in fifteen steps in classical language; each statement is tagged as
    proved, from the Lean, or heuristic.
  </li>
);
const LiuLine = ({ where }) => (
  <li>
    <Ext href={LIU}>B. Liu, On a complete written proof of the Riemann Hypothesis</Ext>
    {where ? ` (${where})` : ''}: a text with proofs in conventional language, for the zeta function; unrefereed
    preprint.
  </li>
);

function Step({ id, n, title, children }) {
  return (
    <section id={id} className="hp-step">
      <div className="hp-num">Step {n}</div>
      <h2>{title}</h2>
      {children}
    </section>
  );
}

const STEPS = [
  ['status', 'What is checked, and its status'],
  ['target', 'The target: a one-sided bound on a prime sum'],
  ['stage', 'The stage: integral forms, a norm, and a chain of theta lifts'],
  ['theorem-a', 'Theorem A: short vectors, from divisibility at every prime'],
  ['theorem-b', 'Theorem B: those vectors span almost everything'],
  ['theorem-c', 'Theorem C: integral forms cannot all be short'],
  ['collision', 'The collision: two bounds for one family'],
  ['zeros', 'From the bound to the zeros'],
  ['hard', 'What is hard, and where it sits'],
  ['contribution', 'What this project contributed, and what it did not'],
  ['glance', 'Sizes and checks at a glance; glossary'],
];

function jump(e, id) {
  const el = typeof document !== 'undefined' && document.getElementById(id);
  if (el) { e.preventDefault(); el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
}

const fmt = (n) => n.toLocaleString('en-US');

export default function HowTheProofWorksPage() {
  return (
    <div className="ed-root ed-prose">
      <EditorialHeader />
      <article className="ed-col hp-page">
        <div className="ed-artmeta">
          <span>exposition</span><span>· follows grh-lean, commit 72fead10, readable edition</span><span>· 2 December 2026</span>
        </div>
        <h1 className="ed-h1">How the proof works</h1>
        <div className="ed-dek">
          A walk through the Lean development <code>grh-lean</code>, whose final declaration states that no
          Dirichlet L-function vanishes for Re s &gt; 1/2: the inequality it aims at, the lattice of modular forms
          on which that inequality is obtained, the three theorems, and the step from the inequality to the zeros.
        </div>

        <div className="hp-note">
          <p>
            <strong>How to read this page.</strong> A statement labelled <em>Theorem</em> is the statement of a
            declaration of <code>grh-lean</code> that the Lean kernel accepted; the label means that and nothing
            more. <em>Our reading</em> is this project’s restatement or interpretation of such statements.
            {' '}<em>Analogy</em> marks a picture that is not a statement of the development. A sentence that begins
            with <Simp /> says less than the precise statement, which is in the collapsible block of the same step
            with its Lean name.
          </p>
          <p>
            The proof is L. Alpöge’s, with Claude. <code>grh-lean</code> is by L. Sernau and colleagues at
            Anthropic, with Claude. This page is an exposition and claims no novelty: other expositions exist,
            several of them earlier, and two are linked in the steps. It was prepared with Claude from the
            documents listed at the end; no person has refereed it. It does not state in its own voice that the
            Riemann Hypothesis is proved.
          </p>
        </div>

        <ol className="hp-toc" aria-label="Steps">
          {STEPS.map(([id, title], i) => (
            <li key={id}><span className="n">{i}</span><a href="#/how-the-proof-works" onClick={(e) => jump(e, id)}>{title}</a></li>
          ))}
        </ol>

        {/* ------------------------------------------------------------------ 0 */}
        <Step id="status" n={0} title="What is checked, and its status">
          <p>
            The final declaration of <code>grh-lean</code>, named <code>grh</code>, has this type: for every
            modulus N ≥ 1, every Dirichlet character χ modulo N and every complex number s with Re s &gt; 1/2, the
            value L(s, χ) is not zero; the point s = 1 is excluded when χ is trivial. The Riemann zeta function is
            the case N = 1, χ = 1, and the development has no separate argument for it. The statement that the
            zeros in the strip 0 &lt; Re s &lt; 1 lie on the line Re s = 1/2 is derived from this one with the
            reflection s ↦ 1 − s.
          </p>
          <p>
            Status. {RH_FORMAL_PROOF_STATUS} The shorter Lean development <code>grh-lean</code> (L. Sernau and
            colleagues at Anthropic, with Claude; after L. Alpöge) is one commit, <code>72fead10</code>, of
            25 November 2026, in a readable and a compact edition; this page follows the readable edition.
            Independent checker runs on it are recorded and are listed in <a href="#/how-the-proof-works" onClick={(e) => jump(e, 'glance')}>step 10</a>.
            The certification of 21 November names Alpöge’s release and Mathlib’s statement of the Riemann
            Hypothesis; it was issued before <code>grh-lean</code> existed and says nothing about it. The README
            of <code>grh-lean</code> says: “The proof has passed machine checks only ... No mathematician has read
            it through, and no paper comes with it”.
          </p>
          <SecondClaimedRouteNote />
          <p>
            The entry above concerns a different argument from the one this page describes. This page follows
            <code>grh-lean</code> only; no step of the December 2026 preprint is described or used here.
          </p>
          <Fig caption="The region of the final statement. For every Dirichlet character χ, the declaration grh states L(s, χ) ≠ 0 at every point of the shaded half-plane, the point s = 1 excepted when χ is trivial.">
            <HalfPlaneDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Theorem</strong> (<Lean name="grh" file="New/Reduction/OneSidedBound.lean" />; its type is
              named <code>DirichletLNonvanishingRightOfHalf</code>). For every natural number N ≠ 0, every
              Dirichlet character χ modulo N and every <M>{r`s\in\mathbb C`}</M> with{' '}
              <M>{r`\operatorname{Re}s>1/2`}</M> and (<M>{r`\chi\ne1`}</M> or <M>{r`s\ne1`}</M>):{' '}
              <M>{r`L(s,\chi)\ne0`}</M>.
            </p>
            <p>
              The file <a href={`${GRH_SRC}Main.lean`} target="_blank" rel="noreferrer">Main.lean ↗</a> has five
              final declarations: <code>riemannHypothesis</code>, of the type of Mathlib’s{' '}
              <code>RiemannHypothesis</code>, and <code>riemannZeta_eq_zero_re</code>,{' '}
              <code>LFunction_ne_zero_of_half_lt_re</code>, <code>LFunction_eq_zero_re</code>,{' '}
              <code>LFunction_eq_zero_re_of_isPrimitive</code>. All five are obtained from <code>grh</code>. The
              passage to the zeta function uses the functional equation of the completed zeta function as Mathlib
              has it, and applies <code>grh</code> with N = 1 and χ = 1.
            </p>
          </Precise>
          <Kinds
            theorem={<>the statement of <code>grh</code> and of the five final declarations, as accepted by the Lean kernel and by the checkers of step 10.</>}
            reading="none in this step."
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Reader’s edition of grh-lean: the argument (PDF, 386 pages; below, “argument edition”)</Ext>: Introduction; Section 1.1; Theorem 1.57 in Section 1.8.</li>
            <li><Ext href={`${REPO}papers/geometric-v2/lean/CHECKERS.md`}>Record of checker runs</Ext>: what each program accepted, on which input.</li>
            <RubinsteinLine />
            <LiuLine where="Theorem 1.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 1 */}
        <Step id="target" n={1} title="The target: a one-sided bound on a prime sum">
          <p>
            Fix a prime d and let <M>{r`\chi_d`}</M> be the Legendre symbol modulo d. Give every prime power n the
            weight <M>{r`\Lambda(n)\,(1-\chi_d(n))`}</M>, where Λ is the{' '}
            <ConceptTerm slug="von-mangoldt-function">von Mangoldt function</ConceptTerm>: the weight is 0,
            Λ(n) or 2Λ(n), never negative. The argument aims at an upper bound for the remainder of a smoothed sum
            of these weights over the n ≡ 1 modulo q:
          </p>
          <MB>{r`\begin{aligned}R_{d,q}(x)\;=\;&\sum_{\substack{1\le n\le x\\ n\equiv 1\ (q)}}\Lambda(n)\bigl(1-\chi_d(n)\bigr)\Bigl(\frac1n-\frac1x\Bigr)\\ &-\;\frac{\log x}{\varphi(q)}\;-\;c_{d,q}.\end{aligned}`}</MB>
          <p>
            “Remainder” means: the sum, less its main term <M>{r`\log x/\varphi(q)`}</M>, less a constant{' '}
            <M>{r`c_{d,q}`}</M> defined from logarithmic derivatives of L-functions at s = 1. For d odd and q prime
            to d, a form of the <ConceptTerm slug="prime-number-theorem">prime number theorem</ConceptTerm> says
            that <M>{r`R_{d,q}(x)\to0`}</M>. The target is the rate
          </p>
          <MB>{r`R_{d,q_0}(y)\;\le\;y^{-1/2+\varepsilon}`}</MB>
          <p>
            for all sufficiently large real y: for every ε &gt; 0, every multiple <M>{r`q_0`}</M> of 18480 and every prime d in one residue class
            modulo <M>{r`q_0`}</M>. The bound is one-sided: nothing is asserted from below.
          </p>
          <p>
            Why this suffices. The transform <M>{r`\int_1^\infty R_{d,q}(y)\,y^{-s}\,dy`}</M> continues to a
            meromorphic function whose poles in Re s &gt; 0, under the conditions on d and q of the precise
            statement, are at most simple and sit at zeros of the functions L(s, ψ) and L(s, ψ<M>{r`\chi_d`}</M>),
            ψ modulo q. Landau’s argument says that the transform of a
            non-negative function has its first singularity on the real axis; applied to{' '}
            <M>{r`C\,y^{\beta-1}-R_{d,q}(y)`}</M>, which the one-sided bound makes non-negative for large y, it
            shows that if the real points to the right of β cause no singularity, there is no pole with Re s &gt; β
            at all. <a href="#/how-the-proof-works" onClick={(e) => jump(e, 'zeros')}>Step 7</a> says how the real points and the
            twisted L-functions are handled.
          </p>
          <Fig caption="The weights Λ(n)(1 − χ_d(n)) for d = 7 and n ≤ 32, computed from the definition. Bars: prime powers with χ₇(n) = −1 (weight 2 log p) and n = 7 (weight log 7). Circles: prime powers with χ₇(n) = 1, weight 0. An illustration only: the primes d of the argument lie in a residue class modulo a multiple of 18480.">
            <PrimeWeightsDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Definition</strong> (<Lean name="primeRemainder" file="New/Reduction/Zeros/PrimeError.lean" />;
              also <code>lambdaKResidueClass</code>, <code>logDerivMean</code>). Let d be a prime and q ≥ 1. Put{' '}
              <M>{r`\lambda_{d,q}(n)=\Lambda(n)(1-\chi_d(n))`}</M> if n ≡ 1 modulo q and 0 otherwise. For a
              Dirichlet character ψ let <M>{r`L^{\circ}(s,\psi)`}</M> be the entire function L(s, ψ), multiplied
              by s − 1 if ψ is principal. Put
            </p>
            <MB>{r`G_{d,q}(s)=\frac1{\varphi(q)}\Bigl(\sum_{\psi\bmod q}\Bigl(\frac{L^{\circ}(\cdot,\psi\chi_d)'}{L^{\circ}(\cdot,\psi\chi_d)}(s)-\frac{L^{\circ}(\cdot,\psi)'}{L^{\circ}(\cdot,\psi)}(s)\Bigr)-1\Bigr),\qquad c_{d,q}=\operatorname{Re}G_{d,q}(1),`}</MB>
            <p>
              and for real x &gt; 0,{' '}
              <M>{r`R_{d,q}(x)=\sum_{1\le n\le x}\lambda_{d,q}(n)\bigl(\tfrac1n-\tfrac1x\bigr)-\tfrac{\log x}{\varphi(q)}-c_{d,q}`}</M>.
            </p>
            <p>
              <strong>Theorem</strong> (<Lean name="eventually_primeRemainder_le_rpow" file="New/Reduction/OneSidedBound.lean" />).
              Let <M>{r`q_0`}</M> be a multiple of 18480, d a prime with{' '}
              <M>{r`d\equiv q_0/2-1`}</M> modulo <M>{r`q_0`}</M>, and ε &gt; 0. Then{' '}
              <M>{r`R_{d,q_0}(y)\le y^{-1/2+\varepsilon}`}</M> for all sufficiently large real y.
            </p>
            <p>
              <strong>Theorem</strong> (<Lean name="eventually_abs_primeRemainder_le" file="New/Reduction/Zeros/PrimeNumberTheorem.lean" />).
              Let d ≠ 2 be a prime, q ≥ 1 coprime to d and B a natural number. Then{' '}
              <M>{r`|R_{d,q}(y)|\le(\log y)^{-B}`}</M> for all sufficiently large real y.
            </p>
            <p>
              <strong>Theorem</strong> (<Lean name="isPolar_primeRemainder" file="New/Reduction/Zeros/PrimeError.lean" />).
              Let d be a prime with d mod 8 = 7 and q ≥ 1 coprime to d. The transform of{' '}
              <M>{r`R_{d,q}`}</M> is meromorphic, with at most simple poles in Re s &gt; 0, and for ρ ≠ 1 with
              Re ρ &gt; 0 its residue at ρ is
            </p>
            <MB>{r`\frac{1}{\varphi(q)\,\rho\,(1-\rho)}\sum_{\psi\bmod q}\Bigl(\operatorname{ord}_\rho L^{\circ}(\cdot,\psi)-\operatorname{ord}_\rho L^{\circ}(\cdot,\psi\chi_d)\Bigr).`}</MB>
          </Precise>
          <Kinds
            theorem="the one-sided bound, the prime number theorem for the remainder, and the formula for the residues."
            reading={<><Simp /> “Landau’s argument” above is a two-sentence summary; the form used is in step 7.</>}
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Section 1.2 (Definition 1.6, Theorem 1.8) and Section 1.8 (Theorem 1.56).</li>
            <li><Ext href={PDF_NOTE}>Companion note in standard notation (PDF, 11 pages)</Ext>: Section 2 (notation) and Section 5 (the one-sided bound).</li>
            <RubinsteinLine />
            <LiuLine where="Proposition 47.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 2 */}
        <Step id="stage" n={2} title="The stage: integral forms, a norm, and a chain of theta lifts">
          <p>
            For every large integer x and every prime d of the class, <code>grh-lean</code> builds a set of data:
            a CM field E that contains K = Q(√−d), hermitian spaces over E, and spaces of automorphic forms on
            their unitary groups. The <em>target forms</em> are a finite-dimensional complex vector space of forms
            on the unitary group of a space Y₀. A chain of m theta lifts, with √x ≤ m ≤ 2√x, carries them to
            forms on a definite space Y<sub>m</sub>. There a form has a size at the real places (a hermitian norm, taken at
            every conjugate) and a notion of integrality at each prime.
          </p>
          <p>
            <Simp /> a theta lift is a linear map from automorphic forms on one unitary group to automorphic forms
            on another, defined by a kernel built from theta functions. Between definite spaces it is a finite sum
            whose terms are Taylor coefficients at the origin of theta functions of elliptic curves with complex
            multiplication.
          </p>
          <p>
            <Simp /> this page speaks of “the lattice of integral target forms”. In <code>grh-lean</code> there is
            no single lattice. There is, for every prime ℓ and every identification ι of the complex numbers with
            an algebraic closure of the ℓ-adic numbers, a module of forms integral at ι; and for every twist ϑ from
            a family of characters there is a variant Θ<sub>ϑ</sub> of the chain. A target form is integral at ι if its
            images under all chains whose twist is allowed at ℓ are integral. The structure is called a{' '}
            <em>twisted lattice</em>. Two numbers measure a finite family y of target forms: its{' '}
            <em>covolume</em> (at most c if the Gram determinant of the lifted family has absolute value at most{' '}
            <M>{r`e^{c}`}</M> at every conjugate) and its <em>index</em> (at most δ if, prime by prime, a matrix
            whose determinant has bounded valuation carries y into the integral forms, the valuations summing to
            at most δ).
          </p>
          <Fig caption="The objects of the construction. Source forms are algebraic modular forms on the unitary group of a definite space X₀; the Poincaré map and its translates send them to target forms. The chain of m theta lifts ends in the definite space Y_m, where size and integrality are read. Ranks: r + j·t for Y_j, with r about x⁵ and t = 5r.">
            <ChainDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Data</strong> (<Lean name="Data" file="New/Reduction/Data/AdmissibleData.lean" />, a
              structure with 42 fields; existence for every large integer x:{' '}
              <Lean name="eventually_exists_data" file="New/Reduction/Data/Existence.lean" />). Among the fields:
              three scales x, x₁, b with{' '}
              <M>{r`100\log\log b\le\log x,\ 10^{6}\log x\le\log x_1,\ 10^{6}\log x_1\le\log b`}</M>; the number
              a = x·b; a power of two m with <M>{r`\sqrt x\le m\le2\sqrt x`}</M>, the number of lifts; a power
              of three r with <M>{r`x^{5}\le r\le3x^{5}`}</M>; k = r + 1 − m and t = 5r; a CM field E = K(ζ) whose
              infinite places form a group Φ of order f; a weight κ on Φ that equals a/x = b on a sparse set{' '}
              <M>{r`\Phi_b`}</M> of places and <M>{r`a/x_1`}</M> elsewhere.
            </p>
            <p>
              <strong>Definition</strong> (<Lean name="HeightLe" file="New/Reduction/Lattices/Heights.lean" />).
              Let ι run over the pairs of a prime ℓ and a ring isomorphism of C with an algebraic closure of{' '}
              <M>{r`\mathbb Q_\ell`}</M>. A family <M>{r`(y_\iota)`}</M> of complex numbers has height at most c
              if there are H ≠ 0, α and h(ℓ) ≥ 0 with <M>{r`|\sigma H|\le e^{\alpha}`}</M> for all ring
              automorphisms σ of C, <M>{r`|\iota(Hy_\iota)|\le\ell^{h(\ell)}`}</M> for all ι over ℓ, and{' '}
              <M>{r`\alpha+\sum_{\ell\in T}h(\ell)\log\ell\le c`}</M> for every finite set T of primes. The
              product formula in this language (<code>HeightLe.nonneg_of_one</code>, same file): the constant
              family 1 has height at most c only if c ≥ 0.
            </p>
            <p>
              <strong>Definition</strong> (<Lean name="TwistedLattice" file="New/Reduction/Lattices/TwistedLattice.lean" />;
              in the same file <code>CovolumeLe</code>, <code>IndexLe</code>). A twisted lattice is a complex
              vector space with a family of linear maps <M>{r`\Theta_\xi`}</M> into spaces that carry, for every
              ι, a module of integral vectors; a vector is integral at ι over ℓ if its images under all{' '}
              <M>{r`\Theta_\xi`}</M> with ξ allowed at ℓ are integral. A finite family y has index at most δ if at
              every ι over ℓ a matrix over the valuation ring of ι, with determinant of valuation at most e(ℓ),
              carries y into the integral vectors, with <M>{r`\sum_{\ell\in U}e(\ell)\log\ell\le\delta`}</M> for
              all finite sets U of primes; it has covolume at most c if the Gram determinant of every conjugate of
              the family <M>{r`\Theta_1y`}</M> has absolute value at most <M>{r`e^{c}`}</M>.
            </p>
            <p>
              <strong>Definition</strong> (<Lean name="Data.targetLattice" file="New/Reduction/IntegralTargetForms.lean" />).
              The target lattice is the twisted lattice of the target forms with the maps{' '}
              <M>{r`\Theta_\vartheta`}</M>, ϑ an m-fold twist, allowed at ℓ when ℓ is coprime to the norm of the
              modulus of ϑ. The map <M>{r`\Theta_\vartheta`}</M> is a chain of m theta lifts Y₀ → Y₁ → … → Y<sub>m</sub>,
              restricted to the target forms, with characters built from ϑ; its determinant is{' '}
              <M>{r`Z(\vartheta)=(\operatorname{normDet}\Theta_\vartheta)^{2}`}</M>{' '}
              (<Lean name="Data.chainDeterminant" file="New/Determinant/Chain/NormOfChain.lean" />).
            </p>
          </Precise>
          <Kinds
            theorem="the existence of data for every large x, and the definitions above as Lean has them."
            reading="the words “lattice of integral target forms” for the twisted lattice; a single lattice over a number field would need a descent statement that the Lean text does not contain."
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Introduction (“The data and their scales”, “Forms, lifts and the target lattice”); Sections 1.3 and 1.4; Section 3 for the spaces and the chain.</li>
            <li><Ext href={PDF_NOTE}>Companion note</Ext>: Section 2, Definitions of twisted lattice, covolume, index and data.</li>
            <RubinsteinLine />
            <LiuLine where="Section 5; Proposition 23.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 3 */}
        <Step id="theorem-a" n={3} title="Theorem A: short vectors, from divisibility at every prime">
          <p>
            Theorem A is an upper bound. Part (a): the ramified source forms, a subspace of small codimension
            in the source forms, are spanned by integral forms whose images, under the normalised Poincaré maps followed by the chain, are short at every conjugate;
            the squared norm is at most <M>{r`\exp(h_{\mathrm{main}}-m\cdot\mathrm{rem}+\mathrm{loss})`}</M>. Part
            (b): such images are integral up to a small index. The number rem is the prime sum of step 1 in
            another form (step 7 gives the identity); among the three theorems it occurs in Theorem A(a) only.
          </p>
          <p>
            Where the primes enter. On these forms the chain is a constant times a combination of theta lifts
            between definite spaces (the seesaw identity), so it is a finite sum of Taylor coefficients of theta
            functions of CM elliptic curves. At a prime p that does not split in K, these Taylor coefficients are
            divisible by a power of p that grows with the order of differentiation (<Simp /> in the Lean statement
            the divisibility holds on a submodule of small colength and up to an error fixed at each prime). The exponent that is
            guaranteed at p is built from sums over the powers of p, of the form
          </p>
          <MB>{r`s_p(y,\sigma)\;=\;\varepsilon_p\sum_{e\in I_p}\Bigl(\frac{y}{p^{e}}-\kappa\bigl([-p^{e}]\cdot\sigma\bigr)\Bigr)_{+},`}</MB>
          <p>
            where y is the order of differentiation, κ the weight at a place, <M>{r`(t)_+=\max(t,0)`}</M>, and{' '}
            <M>{r`I_p`}</M> is the set of all e ≥ 1 if p = d, of the odd e if p is inert in K, and empty if p
            splits. A power <M>{r`p^{e}`}</M> contributes when the order of differentiation exceeds{' '}
            <M>{r`p^{e}`}</M> times the weight at a translated place. Summed over p with the factors 2 log p,
            these exponents are the prime sum with the weights of step 1:
          </p>
          <MB>{r`s_{\mathrm{fin}}(y,\sigma)\;=\;\sum_{1\le\nu\le a}\Lambda(\nu)\bigl(1-\chi_d(\nu)\bigr)\Bigl(\frac{y}{\nu}-\kappa\bigl([-\nu]\cdot\sigma\bigr)\Bigr)_{+}\;=\;2\sum_{p}s_p(y,\sigma)\log p .`}</MB>
          <p>
            The normalised Poincaré map divides by the guaranteed power of each prime. Divisibility is converted
            into smallness: the divided forms remain integral up to a bounded index (part b) and their size has
            dropped by the amount divided out (part a).
          </p>
          <Fig caption="The weight (y/n − κ)₊ against n, for y/κ = 40. It is zero for n ≥ y/κ. For p = 3 taken as inert in K, the odd powers 3 and 27 contribute to the exponent at p, the even power 9 does not, and 243 lies beyond y/κ. Simplified: κ is drawn as a constant; in s_p it is evaluated at a place that depends on the power of p.">
            <RampDiagram />
          </Fig>
          <Precise>
            <p>
              Notation: <M>{r`\mathrm{loss}=f\,a\,(\log b)^{4}`}</M>, <M>{r`u=f\,a\,(\log b)^{3}`}</M>; Ḡ is a
              finite group, a product of general linear groups over residue fields; for γ in Ḡ,{' '}
              <M>{r`\mathfrak p_\gamma`}</M> is the normalised Poincaré map from ramified source forms to target
              forms; σ runs over the ring automorphisms of C.
            </p>
            <p>
              <strong>Theorem A(a)</strong> (<Lean name="Data.span_short_integralRamified_eq_top" file="New/Reduction/ShortAndEnough.lean" />).
              The ramified source forms are spanned over C by the forms φ that are integral at every ι and
              satisfy, for all γ in Ḡ and all σ,
            </p>
            <MB>{r`\lVert\Theta_1(\mathfrak p_\gamma\varphi)\rVert_\sigma^{2}\;\le\;\exp\bigl(h_{\mathrm{main}}-m\cdot\mathrm{rem}+f\,a\,(\log b)^{4}\bigr).`}</MB>
            <p>
              <strong>Theorem A(b)</strong> (<Lean name="Data.indexLe_normalizedPoincare" file="New/Reduction/ShortAndEnough.lean" />).
              Let <M>{r`\mathcal G\subseteq\bar G`}</M> be finite and <M>{r`y_1,\dots,y_n`}</M> target forms, each
              the image under some <M>{r`\mathfrak p_\gamma`}</M>, <M>{r`\gamma\in\mathcal G`}</M>, of a ramified
              source form integral at every ι. Then y has index at most{' '}
              <M>{r`\#\mathcal G\cdot d_{\mathrm{ram}}\cdot 2u`}</M> in the target lattice, where{' '}
              <M>{r`d_{\mathrm{ram}}`}</M> is the dimension of the space of ramified source forms.
            </p>
            <p>
              <strong>Definitions</strong> (<Lean name="Data.primeSum, Data.jetSize" file="New/Reduction/Data/AdmissibleData.lean" />;{' '}
              <Lean name="Data.mainAmount, Data.totalRemainder" file="New/Reduction/PrimeSums.lean" />;{' '}
              <Lean name="Data.localPrimeSum, Data.gain" file="New/UpperBound/Size/ShortColumns.lean" />). The
              jet size is <M>{r`s_\infty(j)=\log j!+j\log(M/\Omega)`}</M>, with the real number{' '}
              <M>{r`\Omega=\exp\bigl(\gamma-\operatorname{Re}\tfrac{L'}{L}(1,\chi_d)\bigr)\cdot2\pi/\mathrm{rd}_E`}</M>{' '}
              (γ Euler’s constant, <M>{r`\mathrm{rd}_E`}</M> the root discriminant of E). Then
            </p>
            <MB>{r`h_{\mathrm{main}}=m\,k\sum_{\tau\in\Phi}\bigl(s_\infty(\kappa(\tau))-s_{\mathrm{fin}}(\kappa(\tau),\tau)\bigr),\qquad \mathrm{rem}=\sum_{\tau\in\Phi_a}\bigl(s_{\mathrm{fin}}(a,\tau)-s_{\mathrm{main}}\bigr),`}</MB>
            <p>
              with <M>{r`s_{\mathrm{main}}=a\bigl(\log a-\tfrac1f\sum_{\tau}\log\kappa(\tau)+c_{d,1}\bigr)`}</M>{' '}
              and <M>{r`\Phi_a`}</M> the places of class 1 modulo <M>{r`q_0`}</M>. In{' '}
              <M>{r`s_p`}</M>, <M>{r`\varepsilon_p=1/2`}</M> for p = d and 1 otherwise. The gain at p is{' '}
              <M>{r`\mathrm{gain}_p=m\bigl(\sum_{\tau\in\Phi_a}s_p(a,\tau)+k\sum_{\sigma}s_p(\kappa(\sigma),\sigma)\bigr)`}</M>.
              The identity <M>{r`s_{\mathrm{fin}}=2\sum_ps_p\log p`}</M> holds for y ≤ a, the sum over the primes
              below a bound at least x₁ (<Lean name="Data.primeSum_eq_sum_localPrimeSum" file="New/UpperBound/Size/Estimates.lean" />).
            </p>
            <p>
              <strong>The three statements behind Theorem A.</strong> The seesaw identity
              (<Lean name="Data.seesaw_identity" file="New/UpperBound/Seesaw/SeesawIdentity.lean" />): on
              ramified source forms the chain Y₀ → Y<sub>m</sub> applied to the Poincaré series is a constant times a
              composite lift, a finite combination of chains of m theta lifts between definite spaces. Divisibility
              (<Lean name="Data.exists_err_gaugeLe_compositeLift" file="New/UpperBound/Divisibility/LocalDivisibility.lean" />):
              composite lifts are divisible by <M>{r`\ell^{\,\mathrm{gain}_\ell-\mathrm{err}_\ell}`}</M> on a
              submodule of small colength, with an error <M>{r`\mathrm{err}_\ell\ge0`}</M> fixed by choice. Size
              (<Lean name="Data.weylNormSq_compositeLift_le" file="New/UpperBound/Size/ArchimedeanSize.lean" />):
              the archimedean size of the composite lift is{' '}
              <M>{r`\exp\bigl(h_{\mathrm{main}}-m\,\mathrm{rem}+2\sum_\ell\mathrm{gain}_\ell\log\ell\bigr)`}</M>{' '}
              up to errors. The normalised Poincaré map contains the rational factor{' '}
              <M>{r`\prod_\ell\ell^{-\lfloor\mathrm{gain}_\ell-\mathrm{err}_\ell\rfloor}`}</M>.
            </p>
          </Precise>
          <Kinds
            theorem="Theorems A(a) and A(b); the seesaw identity; the divisibility and the size of the composite lift; the identity between the prime sum and the local exponents."
            reading={<>“divisibility is converted into smallness” for the rational factor in the normalised Poincaré map. What is divisible is the Taylor coefficients, taken in the logarithmic coordinate of the formal group of the CM curve. It would be wrong to say that a section vanishes on the fibre at p: an integral theta function has integral values, some of them nonzero.</>}
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Section 1.6 (Theorems 1.46 and 1.48); Section 2 (Taylor coefficients of theta functions); Sections 3 and 4 (the seesaw identity, divisibility, size).</li>
            <li><Ext href={PDF_GEO}>The geometric reduction (PDF, 43 pages)</Ext>: Section 3 (Lemma 3.2, the ramp identity) and Section 8 (the exponent at one prime).</li>
            <RubinsteinLine />
            <LiuLine where="Proposition 5.1, first and second claims; Proposition 22.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 4 */}
        <Step id="theorem-b" n={4} title="Theorem B: those vectors span almost everything">
          <p>
            Theorem B says that the short vectors of Theorem A are enough. A small number of translates of the
            Poincaré map, by elements γ of the finite group Ḡ, have images that together span at least the share
            1 − 4/b² of the space of target forms. The number of translates is bounded, so that the index of
            Theorem A(b) stays small. Theorem B does not mention primes or L-functions.
          </p>
          <p>
            The method is a second moment. The translates form a <em>spread</em> family: for every subspace F of
            the target, of share α of its dimension, the preimage of F under one of the translates has dimension
            at most ((1 + α)/2 + η) times the dimension of the source. This is derived from a bound for a second
            moment, over γ in Ḡ, of the inner products of Poincaré series; the bound is close to the value that an
            isometry would give. A statement of linear algebra then selects few translates with a large span. The
            second moment is computed by unfolding: its main term comes from a sieve over finitely many chosen
            places, and the remaining terms are bounded through Bessel functions of discrete series.
          </p>
          <Fig caption="What Theorem B asserts about dimensions. The translates chosen by the theorem span all of the target except a share of at most 4/b².">
            <ShareDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Theorem B</strong> (<Lean name="Data.enough_forms" file="New/Reduction/ShortAndEnough.lean" />).
              The dimension <M>{r`d_T`}</M> of the space of target forms is positive, and there is a finite set{' '}
              <M>{r`\mathcal G\subseteq\bar G`}</M> with
            </p>
            <MB>{r`\#\mathcal G\cdot d_{\mathrm{ram}}\le5\,d_T\log(1+2b^{2})\qquad\text{and}\qquad(1-4/b^{2})\,d_T\le\dim_{\mathbb C}\sum_{\gamma\in\mathcal G}\operatorname{range}(\mathfrak p_\gamma).`}</MB>
            <p>
              <strong>The statements behind it.</strong> The translates are spread
              (<Lean name="Data.isSpread_goodPoincare" file="New/Spanning/SecondMoment/SpanningTheorem.lean" />);
              spread families follow from a second-moment bound, and few translates of a spread family have a
              large span (<Lean name="isSpread_of_second_moment, IsSpread.exists_few_le_finrank_iSup_range" file="New/Spanning/SecondMoment/FewTranslates.lean" />).
            </p>
            <p>
              <strong>Our reading, not a declaration of grh-lean and not machine-checked.</strong> Let{' '}
              <M>{r`\mathcal F`}</M> be the average over γ in Ḡ of <M>{r`P_\gamma P_\gamma^{*}`}</M>, for the
              translates <M>{r`P_\gamma`}</M> of the scaled Poincaré map (the frame operator of the orbit). The
              inputs of Theorem B imply that a multiple of <M>{r`\mathcal F`}</M> differs from the projection onto
              the target by at most <M>{r`\sqrt{19}\,b^{-2}\sqrt{d_T}`}</M> in Hilbert–Schmidt norm: the orbit is
              a tight frame up to that error, and the eigenvalues of the frame operator on the target have
              relative variance of order <M>{r`b^{-4}`}</M>.
            </p>
          </Precise>
          <Kinds
            theorem="Theorem B; the spread property of the translates; the two statements of linear algebra."
            reading="the frame picture in the collapsible block. It is a consequence of the inputs of Theorem B and is not equivalent to Theorem B: a map of rank one can have an exactly tight orbit and still need as many translates as the dimension of the target."
            analogy="“variance”: the second moment controls how unevenly the translates cover the target, as a variance controls the spread of a distribution."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Section 1.6 (Theorem 1.49); Section 5 (the second moment and its unfolding); Section 6 (the remaining terms, the main term); Section 10 (discrete series).</li>
            <RubinsteinLine />
            <LiuLine where="Proposition 5.1, third claim; Proposition 16.2" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 5 */}
        <Step id="theorem-c" n={5} title="Theorem C: integral forms cannot all be short">
          <p>
            Theorem C is a lower bound. Take any linearly independent family of target forms whose number is at
            least the share 1 − 4/b² of the dimension, with index at most δ and covolume at most c. Then c + 2δ is
            at least <M>{r`d_T\,(h_{\mathrm{main}}-3\,\mathrm{loss})`}</M>. Integral forms that nearly span cannot
            all be short.
          </p>
          <p>
            The mechanism is the product formula, applied to one number. The Gram determinant of a basis, computed
            after the chain <M>{r`\Theta_1`}</M>, is a nonzero complex number; it is nonzero because the chain is
            injective. At the real places its conjugates are bounded through the covolume. At each prime ℓ it is
            rewritten with a twisted chain <M>{r`\Theta_\theta`}</M>, chosen for that prime (precisely: for each
            identification ι over ℓ), where integrality is known: it equals a Gram determinant that is integral up to the index, times the ratio Z(1)/Z(θ) of the
            determinants of the two chains. The product formula does not allow all these bounds to be small
            together. If the ratios Z(1)/Z(θ) have height at most about{' '}
            <M>{r`-d_T\cdot h_{\mathrm{main}}`}</M>, the lower bound for c + 2δ follows.
          </p>
          <p>
            Where L-values enter. The determinant of the chain is the product of the determinants of the m single
            lifts, times ratios of values of Hecke L-functions; this rests on an exchange identity of Siegel–Weil
            type. The determinant of one lift is compared with Hecke L-values written as squared norms of lifts of
            characters from the unitary group of rank one. The comparison uses that the divisibility bound of
            step 3 is attained: for orders of differentiation near the weights, some Taylor coefficient has p-adic
            norm as large as the bound permits. This is how the number <M>{r`h_{\mathrm{main}}`}</M> of Theorem A
            appears a second time, now from below.
          </p>
          <p>
            Where Galois representations and Selmer groups enter. The comparison at a prime ℓ also needs the
            projection from the integral forms onto the space of lifts to have small denominators at ℓ.{' '}
            <code>grh-lean</code> obtains this for a twist chosen separately for each prime ℓ (an anticyclotomic
            twist of modulus prime to ℓ), for which certain Selmer groups are small. That existence statement is
            the content of the folder <code>New/Congruences</code> ({fmt(34811)} lines). By the reader’s edition
            its proof uses congruences between the lifts and other forms, Galois representations attached to
            eigenforms, a bound for odd classes over cyclotomic fields, and a lifting statement for crystalline
            classes in large weight; the Galois representations, class field theory and p-adic Hodge theory are
            taken from the library <code>src/Lib</code>. This page does not describe that proof.
          </p>
          <Fig caption="A picture in the plane. Dots: a lattice. Shaded: one fundamental cell, whose area is the covolume. Two lattice vectors span a cell whose area is the index times the covolume, and at most the product of their lengths. So lattice vectors that span cannot all be shorter than the covolume allows. In the argument the lattice has about d_T dimensions and is read at every prime and every conjugate.">
            <LatticeDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Theorem C</strong> (<Lean name="Data.integral_forms_long" file="New/Determinant/Twist/LongForms.lean" />).
              Let <M>{r`y_1,\dots,y_n`}</M> be target forms, linearly independent over C, with{' '}
              <M>{r`(1-4/b^{2})\,d_T\le n`}</M>, of index at most δ and covolume at most c in the target lattice.
              Then
            </p>
            <MB>{r`d_T\cdot\bigl(h_{\mathrm{main}}-3\,f\,a\,(\log b)^{4}\bigr)\;\le\;c+2\,\delta .`}</MB>
            <p>
              <strong>Theorem (a twist for each prime)</strong>{' '}
              (<Lean name="TwistedLattice.covolume_add_index_nonneg" file="New/Reduction/Lattices/TwistedLattice.lean" />).
              Let L be a twisted lattice on V with every <M>{r`\Theta_\xi`}</M> injective, and let{' '}
              <M>{r`y_1,\dots,y_n,z_1,\dots,z_{n'}`}</M> be linearly independent with{' '}
              <M>{r`\dim V=n+n'`}</M>. For every ι over ℓ let <M>{r`\theta_\iota`}</M> be a twist allowed at ℓ.
              Suppose: y has covolume at most c and index at most δ; there are numbers γ(ξ) ≠ 0 with{' '}
              <M>{r`\gamma(\xi)\Theta_\xi z_i`}</M> integral at ι for every ξ allowed at ℓ;{' '}
              <M>{r`\lVert\Theta_1z_i\rVert_\sigma^{2}\le e^{b_{\mathrm{short}}}`}</M> for all σ; the family{' '}
              <M>{r`\iota\mapsto|\gamma(\theta_\iota)|^{-2}`}</M> has height at most{' '}
              <M>{r`b_{\mathrm{denom}}`}</M>; and the family{' '}
              <M>{r`\iota\mapsto Z(1)/Z(\theta_\iota)`}</M> has height at most <M>{r`b_{\mathrm{volume}}`}</M>.
              Then
            </p>
            <MB>{r`0\;\le\;c+2\delta+n'\,(b_{\mathrm{short}}+b_{\mathrm{denom}})+b_{\mathrm{volume}} .`}</MB>
            <p>
              <strong>The inputs of Theorem C.</strong> Injectivity of the chain
              (<Lean name="Data.lowerChainAtLevel_injective" file="New/Determinant/Chain/ChainNorms.lean" />)
              and auxiliary forms that complete a family to a basis
              (<Lean name="Data.exists_span_isAuxiliaryForm_eq_top" file="New/Determinant/Twist/LongForms.lean" />).
              The exchange identity (<Lean name="Exchange.exchange_identity" file="New/Determinant/Exchange/TheoremForPartners.lean" />)
              and the factorisation of Z(ϑ)/Z(1) into the ratios of the m single lifts and ratios of Hecke
              L-values. For a regular family θ of twists, the family{' '}
              <M>{r`\iota\mapsto Z_j(1)/Z_j(\theta_\iota)`}</M> of one lift has height at most{' '}
              <M>{r`d_T\bigl(f\,a\,(\log b)^{4}/m-k\,h_{\mathrm{dir}}\bigr)`}</M>, where{' '}
              <M>{r`h_{\mathrm{main}}=m\,k\,h_{\mathrm{dir}}`}</M>{' '}
              (<Lean name="Data.heightLe_liftDeterminant_ratio" file="New/OneLift/LiftVolumeHeight.lean" />);
              summed over the m lifts this is <M>{r`d_T\bigl(f\,a\,(\log b)^{4}-h_{\mathrm{main}}\bigr)`}</M>.
              The divisibility bound is attained
              (<Lean name="exists_rpow_neg_localPrimeSumTotal_le_norm_coeff" file="New/Derivatives/Sharpness/BoundAttained.lean" />).
              Regular families exist
              (<Lean name="exists_isRegularFamily" file="New/Congruences/FitTwistsExist.lean" />).
            </p>
          </Precise>
          <Kinds
            theorem="Theorem C; the inequality with a twist for each prime; the inputs listed in the collapsible block."
            reading="the description of the mechanism as the product formula for one Gram determinant, read at every place. It is not Bost’s slope inequality: no maximal slope, no filtration and no operator norm occurs in grh-lean."
            analogy="the picture in the plane. A lattice in the plane has one norm and one notion of integrality; the target lattice has a norm at every conjugate and integrality at every prime, with a twist that may change from prime to prime."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Section 1.3 (Theorem 1.23); Section 7 (Theorem 7.12, the determinant); Section 8 (one lift); Section 9 (congruences, Selmer groups); Section 0 for the statements taken from the library.</li>
            <RubinsteinLine />
            <LiuLine where="Proposition 5.2, with its proof in Section 45; Proposition 23.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 6 */}
        <Step id="collision" n={6} title="The collision: two bounds for one family">
          <p>
            One family of target forms is measured twice. Theorem B gives a set of translates. By Theorem A(a) the
            images of the short integral forms under these translates span the same space as all images; choose a
            basis <M>{r`y_1,\dots,y_n`}</M> of that span among them. Then{' '}
            <M>{r`(1-4/b^{2})\,d_T\le n\le d_T`}</M>.
          </p>
          <p>
            From above: every <M>{r`y_i`}</M> is short at every conjugate, so by Hadamard’s inequality the family
            has covolume at most <M>{r`n\,(h_{\mathrm{main}}-m\,\mathrm{rem}+\mathrm{loss})`}</M>; by Theorems
            A(b) and B its index is at most <M>{r`d_T\cdot10\log(1+2b^{2})\cdot u`}</M>. From below: Theorem C
            applies to the same family. Together:
          </p>
          <MB>{r`d_T\,(h_{\mathrm{main}}-3\,\mathrm{loss})\;\le\;n\,(h_{\mathrm{main}}-m\,\mathrm{rem}+\mathrm{loss})\;+\;2\,d_T\cdot10\log(1+2b^{2})\cdot u .`}</MB>
          <p>
            Since n ≤ <M>{r`d_T`}</M> and <M>{r`h_{\mathrm{main}}+\mathrm{loss}\ge0`}</M>, the term{' '}
            <M>{r`n\,(h_{\mathrm{main}}+\mathrm{loss})`}</M> is at most{' '}
            <M>{r`d_T\,(h_{\mathrm{main}}+\mathrm{loss})`}</M>, and the main amount{' '}
            <M>{r`d_T\cdot h_{\mathrm{main}}`}</M> cancels between the two sides. What remains, after{' '}
            <M>{r`d_T\le2n`}</M> and a comparison of sizes, is the main inequality:
          </p>
          <MB>{r`m\cdot\mathrm{rem}\;\le\;f\cdot a\cdot(\log b)^{5}.`}</MB>
          <p>
            The main amount is of size at least <M>{r`x^{4}fa`}</M> and the errors are of size{' '}
            <M>{r`fa(\log b)^{5}`}</M>. The quantity that is bounded, m · rem, carries the factor m ≥ √x; none of
            the errors does. This is the source of the exponent −1/2 in step 1. The number{' '}
            <M>{r`h_{\mathrm{main}}`}</M> is never evaluated.
          </p>
          <Fig caption="The two bounds, for the logarithm of the Gram determinant of the family y at the conjugate where it is largest. Theorem A with Hadamard’s inequality bounds it from above; Theorem C, with the index δ from Theorems A(b) and B, bounds it from below. The terms in h_main cancel and the prime sum rem is what is left.">
            <TwoBoundsDiagram />
          </Fig>
          <Precise>
            <p>
              <strong>Main inequality</strong> (<Lean name="star_inequality" file="New/Reduction/MainInequality.lean" />).
              For all parameters and all data: <M>{r`m\cdot\mathrm{rem}\le f\cdot a\cdot(\log b)^{5}`}</M>.
            </p>
            <p>
              <strong>The exponent of Theorem A as size minus divisibility</strong>{' '}
              (<Lean name="Data.mainAmount_sub_add_two_mul_sum_gain, Data.two_mul_sum_gain_mul_log" file="New/UpperBound/Size/ArchimedeanSize.lean" />).
            </p>
            <MB>{r`h_{\mathrm{main}}-m\,\mathrm{rem}+2\sum_p\mathrm{gain}_p\log p\;=\;m\,\#\Phi_a\,s_{\mathrm{main}}+m\,k\sum_{\tau}s_\infty(\kappa(\tau)),`}</MB>
            <MB>{r`2\sum_p\mathrm{gain}_p\log p\;=\;m\sum_{\tau\in\Phi_a}s_{\mathrm{fin}}(a,\tau)+m\,k\sum_{\tau}s_{\mathrm{fin}}(\kappa(\tau),\tau),`}</MB>
            <p>
              the sums over the primes p below x₁ that do not split in K. Hence{' '}
              <M>{r`m\,\mathrm{rem}=2\sum_p\mathrm{gain}_p\log p-\bigl(m\,\#\Phi_a\,s_{\mathrm{main}}+m\,k\sum_\tau s_{\mathrm{fin}}(\kappa(\tau),\tau)\bigr)`}</M>:
              the quantity that the main inequality bounds from above is twice the total divisibility guaranteed
              in step 3, less an explicit amount.
            </p>
            <p>
              A proof of the main inequality from Theorems A, B, C, in six steps and in standard notation, is in
              the companion note (Section 4); it is machine-checked there as{' '}
              <code>TwinLadder.main_inequality</code>, in a Lean package that does not import the file of{' '}
              <code>star_inequality</code>.
            </p>
          </Precise>
          <Kinds
            theorem="the main inequality, and the two identities of the collapsible block."
            reading={<>why the main terms cancel. In the Lean text the upper bound (A) and the lower bound (C) are separate theorems that contain the same number h<sub>main</sub>. Our reading is that both come from the same Taylor coefficients of theta functions: Theorem A bounds their divisibility and size, and Theorem C uses that the bound is attained. This reading is an identity (above) together with the statements of declarations whose proofs this project did not read; it is not an independent explanation of the cancellation.</>}
            analogy="the picture of step 5: in a lattice of covolume V, n independent lattice vectors satisfy V ≤ |det(y)| ≤ |y₁|···|yₙ|, so an upper bound for the lengths and a lower bound for V collide."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Introduction (“The main inequality: how the main terms cancel”); Section 1.7 (Theorem 1.51).</li>
            <li><Ext href={PDF_NOTE}>Companion note</Ext>: Section 4, with the Lean declaration of each step.</li>
            <RubinsteinLine where="Sections 9 and 10 for the deduction from Theorems A, B, C" />
            <LiuLine where="Proposition 5.3" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 7 */}
        <Step id="zeros" n={7} title="From the bound to the zeros">
          <p>
            First, back to the prime sum of step 1. Because the weight κ takes one value on a sparse set of places
            of class −1 and another value elsewhere, rem separates the prime powers ν ≡ 1 modulo{' '}
            <M>{r`q_0`}</M> with cut-off x from all prime powers with the much larger cut-off x₁, and the main
            terms cancel:
          </p>
          <MB>{r`\mathrm{rem}\;=\;a\Bigl(\#\Phi_b\cdot\bigl(R_{d,q_0}(x)-R_{d,q_0}(x_1)\bigr)+\#\Phi_a\cdot R_{d,1}(x_1)\Bigr).`}</MB>
          <p>
            Dividing the main inequality by <M>{r`m\,a\,\#\Phi_b`}</M> bounds{' '}
            <M>{r`R_{d,q_0}(x)`}</M> by <M>{r`\varphi(q_0)(\log b)^{6}/m`}</M> plus two terms at the cut-off x₁,
            which the prime number theorem for the remainder makes negligible. With m ≥ √x and log b ≤ 2x<sup>ε</sup> this
            gives the one-sided bound of step 1, first at large integers and then at real arguments.
          </p>
          <p>
            Then the zeros. Let χ be a character modulo q and ρ ≠ 1 a point with Re ρ &gt; 1/2. Choose β with
            1/2 &lt; β &lt; Re ρ and put <M>{r`q_0=18480\,q`}</M>. The one-sided bound holds for every prime d of
            the class <M>{r`9240\,q-1`}</M> modulo <M>{r`q_0`}</M>. An input from the library supplies, among
            these primes, one for which no twisted function L(s, ψ<M>{r`\chi_d`}</M>), ψ modulo{' '}
            <M>{r`q_0`}</M>, vanishes in the box Re s ≥ β, |Im s| ≤ |Im ρ|. For this d the residues of the
            transform at the real points to the right of β are non-negative, and a form of Landau’s lemma turns
            the upper bound into the vanishing of the residue at ρ. So no L(s, ψ) with ψ modulo{' '}
            <M>{r`q_0`}</M> vanishes at ρ; and L(s, χ) differs from such a function by finitely many Euler
            factors.
          </p>
          <p>
            The role of the quadratic field K = Q(√−d) is threefold. Its character gives the weights{' '}
            <M>{r`1-\chi_d(n)\ge0`}</M>, which is the sign that Landau’s argument needs; the price is that the
            transform sees the zeros of L(s, ψ) minus those of the twists, so the twists have to be removed by the
            choice of d. The same field is the field of complex multiplication in the geometry: a prime
            contributes to the divisibility of step 3 exactly when it does not split in K, that is when{' '}
            <M>{r`1-\chi_d(p)\ne0`}</M>. And since the prime d supplied by the library depends on the height of ρ,
            the one-sided bound is needed for every prime d of the class: the fields, unitary groups and forms of
            steps 2 to 6 are constructed for every such d and every large x.
          </p>
          <Fig caption="The passage to the zeros, for a point ρ with Re ρ > β > 1/2. The library supplies a prime d for which the twisted functions L(s, ψχ_d) have no zero in the box. On the real axis inside the box the residues of the transform are then non-negative, which is the hypothesis of the criterion of Landau’s type.">
            <BoxDiagram />
          </Fig>
          <p>
            Other ways to see the last step. In <code>grh-lean</code> it is a statement on the abscissa of
            convergence of the transform of a non-negative function. In this project’s Lean package it is proved
            in a second form: for the transform of a positive measure, the Taylor coefficients at a complex centre
            σ + iω are bounded in absolute value by those at the real centre σ, so the radius of convergence at
            the complex centre is at least that at the real one. A third description: the weights{' '}
            <M>{r`\Lambda(n)(1-\chi_d(n))`}</M> are the Dirichlet coefficients of{' '}
            <M>{r`\tfrac{L'}{L}(s,\chi_d)-\tfrac{\zeta'}{\zeta}(s)`}</M>, the logarithmic derivative of the
            quotient <M>{r`L(s,\chi_d)/\zeta(s)`}</M>. The three descriptions concern the same classical step;
            none of them touches Theorems A, B, C.
          </p>
          <Precise>
            <p>
              <strong>Remainder identity</strong> (<Lean name="Data.totalRemainder_eq" file="New/Reduction/PrimeSums.lean" />):
              the displayed formula for rem. <strong>One datum</strong>{' '}
              (<Lean name="Data.primeRemainder_le" file="New/Reduction/OneSidedBound.lean" />): for all data,
            </p>
            <MB>{r`R_{d,q_0}(x)\;\le\;\frac{\varphi(q_0)\,(\log b)^{6}}{m}+\bigl|R_{d,q_0}(x_1)\bigr|+\log b\cdot\bigl|R_{d,1}(x_1)\bigr| .`}</MB>
            <p>
              <strong>One-sided criterion</strong>{' '}
              (<Lean name="LFunction_ne_zero_of_primeRemainder_le" file="New/Reduction/Zeros/Criterion.lean" />).
              Let <M>{r`q_0\ne0`}</M> with <M>{r`8\mid q_0`}</M>, let <M>{r`d_0`}</M> be coprime to{' '}
              <M>{r`q_0`}</M> with <M>{r`d_0\bmod8=7`}</M>, and let β &gt; 1/2. Suppose that for every prime{' '}
              <M>{r`d\equiv d_0`}</M> modulo <M>{r`q_0`}</M> the remainder formed with d satisfies{' '}
              <M>{r`R_{d,q_0}(x)\le x^{\beta-1}`}</M> for all sufficiently large real x. Then{' '}
              <M>{r`L(\rho,\psi)\ne0`}</M> for every Dirichlet character ψ modulo <M>{r`q_0`}</M> and every ρ ≠ 1
              with Re ρ &gt; β.
            </p>
            <p>
              <strong>Choice of the prime</strong>{' '}
              (<Lean name="exists_entireL_quadTwist_ne_zero" file="Lib/Analytic/QuadraticTwist.lean" />). Let
              N ≥ 1, β &gt; 1/2 and H be real, and α a unit of Z/N such that every prime d ≡ α modulo N has
              d mod 8 = 7 and is prime to N. Then there is a prime d ≡ α modulo N with{' '}
              <M>{r`L^{\circ}(s,\xi\chi_d)\ne0`}</M> for every Dirichlet character ξ modulo N and every s with
              Re s ≥ β and |Im s| ≤ H.
            </p>
            <p>
              <strong>Landau’s lemma</strong> in the library:{' '}
              <Lean name="IsPolar.landau" file="Lib/Analytic/Landau.lean" />. In the proof of <code>grh</code>:{' '}
              <M>{r`q_0=18480\,q`}</M>, <M>{r`d_0=9240\,q-1`}</M>, ε = β − 1/2; the case ρ = 1 is a statement of
              Mathlib.
            </p>
          </Precise>
          <Kinds
            theorem="the remainder identity, the bound for one datum, the criterion, the choice of the prime, and Landau’s lemma in the library."
            reading="the three roles of the quadratic field, collected from those statements; the paragraph “Other ways to see the last step”."
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Section 1.2 (Theorem 1.8); Section 1.5 (Lemma 1.38); Section 1.8 (Theorems 1.56 and 1.57); Input 0.3.</li>
            <li><Ext href={PDF_NOTE}>Companion note</Ext>: Sections 5, 6 and 7, each statement with its machine-checked declaration.</li>
            <li><Ext href={PDF_GEO}>The geometric reduction</Ext>: Section 6 (Theorem 6.2) for the second form of the criterion.</li>
            <RubinsteinLine where="Section 3 for the criterion" />
            <LiuLine where="Lemma 46.1, Proposition 46.2, Proposition 47.1" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 8 */}
        <Step id="hard" n={8} title="What is hard, and where it sits">
          <p>
            Steps 6 and 7 are the top of the development. The folder that contains them, with the definitions of
            the data and of the twisted lattices, has {fmt(6256)} of the {fmt(192036)} lines of the argument. The
            rest is the proofs of Theorems A, B and C. Beneath the argument lies the library{' '}
            <code>src/Lib</code>, {fmt(285088)} lines in 495 files, which the argument assumes.
          </p>
          <Fig caption="Lines of Lean in the folders of src/New, with the theorem each serves, from the table of the argument edition. Reduction includes the files Statements, Main and New/Main. The total is 192,036 lines in 308 files; src/New alone has 191,998 lines in 306 files.">
            <FolderBarsDiagram />
          </Fig>
          <h3>The inputs under each theorem</h3>
          <p>
            <strong>Under Theorem A</strong> (Derivatives, UpperBound): the integrality, divisibility and
            conjugates of Taylor coefficients of theta functions of CM elliptic curves, at the primes that do not
            split in K, where the formal group has height two; their size at the real places, with a period of
            Chowla–Selberg type; the seesaw identity; and the elementary divisors of a Hecke operator at an
            auxiliary prime, which control the colength of the submodule on which the divisibility holds.
          </p>
          <p>
            <strong>Under Theorem B</strong> (Spanning, Appendix): the unfolding of the second moment of Poincaré
            series; a sieve over the chosen places for its main term; bounds for the remaining terms through
            Bessel functions of discrete series with a large gap between consecutive weights, by Laplace’s method;
            and a comparison of traces, from the library, for the equality of multiplicities between forms on Y₀
            and on spaces with other signatures at the real places.
          </p>
          <p>
            <strong>Under Theorem C</strong> (Determinant, OneLift, Congruences): the exchange identity and the
            factorisation of the determinant of the chain through a path of m² turns; the comparison of one lift
            with Hecke L-values; the attainment of the divisibility bound; and the existence of a regular family
            of twists, with Selmer groups, Galois representations and crystalline classes.
          </p>
          <h3>What has a published counterpart</h3>
          <p>
            The repository of <code>grh-lean</code> classes the library as results known in the literature and
            missing from Mathlib. The reader’s edition records that the Lean statements of the library are often
            weaker than the published theorems of the same name, use the library’s own definitions, and were not
            compared with the literature. For the argument itself, the README of <code>grh-lean</code> says that
            no paper comes with it. Written accounts in conventional language have been posted since: B. Liu’s
            text for the zeta function has 603 pages, and its companion for Dirichlet L-functions 698 pages; both
            are unrefereed preprints.
          </p>
          <p>
            Our reading, made from statements and without a literature search by a specialist: we did not find a
            published statement that could be cited in place of the Lean proof for the existence of regular
            families of twists (bounds for Selmer groups that are uniform in the rank, which is about x⁵, and at
            primes that do not split in K), nor for the factorisation of the determinant of the chain. This is an
            assessment, not a result, and it may be wrong.
          </p>
          <Precise label="The library by folder">
            <p>
              Lines of all files of each folder of <code>src/Lib</code>, comments and blank lines included, from
              Section 0 of the argument edition: Analytic 3,545; General 28,299; Adelic 27,345; Weil 34,175;
              SiegelWeil 14,943; DiscreteSeries 24,620; GLn 8,353; LocalGL 9,565; CM 8,818; ClassField 23,657;
              Cyclotomic 3,760; GaloisRep 19,133; PadicHodge 17,003; Cohomology 20,590; PadicComparison 11,766;
              Shimura 29,422. These sum to 284,994; two further files have 94 lines.
            </p>
            <p>
              Of the 285,088 lines, 177,492 are neither blank nor comment; the same count gives 122,410 for the
              308 files of the argument.
            </p>
          </Precise>
          <Kinds
            theorem="none stated in this step; the figures are counts of lines."
            reading="the assignment of folders to theorems, after the leitfaden of the reader’s edition (the folders are not layers: files of different folders import each other); the paragraph on published counterparts."
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_SHORT}>Argument edition</Ext>: Leitfaden (dependence of the main statements; table of folders); Section 0 (inputs from the library, table of theories).</li>
            <li><Ext href={`${REPO}papers/concordance-liu/README.md`}>Concordance</Ext>: 66 passages of B. Liu’s text set beside the Lean declarations and the reader’s edition; a reading aid, not a review.</li>
            <RubinsteinLine />
            <LiuLine where="603 pages; six parts and five appendices" />
          </More>
        </Step>

        {/* ------------------------------------------------------------------ 9 */}
        <Step id="contribution" n={9} title="What this project contributed, and what it did not">
          <p>
            <strong>Reader’s editions.</strong> Two expositions of the readable edition of <code>grh-lean</code>,
            prepared by machine reading with Claude: the reader’s edition of grh-lean: the argument, a text of 386
            pages with 541 numbered statements, each tied to its Lean declaration, and the reader’s edition of
            grh-lean: declaration by declaration, twelve volumes with an entry for every declaration. They add no mathematics
            and no verification beyond comparison with the Lean text.
          </p>
          <p>
            <strong>The last step, proved again and machine-checked.</strong> The Lean package{' '}
            <code>TwinLadder</code> (2,226 lines, 103 declarations) imports eight statements of{' '}
            <code>grh-lean</code>, among them Theorems A, B and C, and proves steps 6 and 7 from them by a
            separately written argument. The statements it proves again stand for 816 of the 191,998 lines of the argument: 0.42
            percent of the lines, 0.28 percent of the declarations. The package is longer than the part of{' '}
            <code>grh-lean</code> it stands for; it is not a shortening. On the{' '}
            <Link to="/key-results">key-results page</Link> this item is scored 2 of 5 for importance.
          </p>
          <p>
            <strong>A geometric form of the argument.</strong> The manuscript{' '}
            <Ext href={PDF_FORM}>A geometric form of the argument of grh-lean: degrees, frames and the theta chain</Ext>{' '}
            (31 pages) restates Theorems A, B, C and the main inequality in the language of lattices and their
            degrees, and proves Theorems B and C and the main inequality by hand from named lower declarations of{' '}
            <code>grh-lean</code>. Measured on the Lean text and reproduced by its referee, a second AI pass:
            with it, 0.98 percent of the lines of the argument are proved by hand, 1.24 percent with the
            restatements, and 0.41 percent of the three blocks that prove the theorems. The proofs given are the
            Lean proofs retold; this is not machine-checked, and it is counted apart from the 816 lines above.
            This page, and Section 9 of the geometric reduction, use the same description. It reaches the proofs
            of the three theorems at the level of statements only. No proof is shortened by it.
          </p>
          <Fig caption="The measured share. Of the 191,998 lines of src/New, the statements proved again and machine-checked by this project stand for 816 lines.">
            <ShareOfArgumentDiagram />
          </Fig>
          <p>
            <strong>What it did not do.</strong> It did not prove the Riemann Hypothesis or any statement on
            zeros: the proof is L. Alpöge’s, with Claude, and <code>grh-lean</code> is the work of L. Sernau and
            colleagues at Anthropic, with Claude. It did not read or check the proofs of Theorems A, B, C; they are
            used as theorems of <code>grh-lean</code>. No human referee has read the package or the reader’s
            editions. The deduction that it proved again is also proved by hand in
            M. O. Rubinstein’s outline (Sections 9, 10 and 3), in the expositions of D. Wei and J. Adriazola, and,
            for the zeta function, in B. Liu’s text; the mathematics does not differ.
          </p>
          <Kinds
            theorem={<>the five final declarations of <code>TwinLadder</code>, accepted by the Lean kernel from the imported statements, with the axioms propext, Classical.choice and Quot.sound only.</>}
            reading="the counts of lines (a text count, not a computation on the dependency graph of the compiled development)."
            analogy="none in this step."
          />
          <More>
            <li><Ext href={PDF_GEO}>The geometric reduction</Ext>: Section 9 (“What the geometry does and does not do”; Section 9.2, the measured share).</li>
            <li><Ext href={`${REPO}papers/geometric-v2/lean/README.md`}>The Lean package</Ext>: what is proved, what is imported, the checks.</li>
            <li><Ext href={`${REPO}papers/geometric-form/README.md`}>The geometric form of the argument, README</Ext>, with its <Ext href={`${REPO}papers/geometric-form/SUMMARY.md`}>summary</Ext> and the <Ext href={`${REPO}papers/geometric-form/REFEREE.md`}>referee report</Ext> (an AI pass): what was achieved, what was not, the measured reach.</li>
            <li><Ext href={`${REPO}papers/short-proof/README.md`}>Reader’s edition of grh-lean: the argument, README</Ext>: how it was produced and checked, and its limits.</li>
            <li><Link to="/key-results">Key results</Link>: the assessment of each item, with its limits.</li>
          </More>
        </Step>

        {/* ----------------------------------------------------------------- 10 */}
        <Step id="glance" n={10} title="Sizes and checks at a glance; glossary">
          <div className="hp-tablewrap">
            <table className="hp-table">
              <thead>
                <tr><th>Item</th><th>Figure</th><th>Source of the figure</th></tr>
              </thead>
              <tbody>
                <tr><td>Alpöge’s release (L. Alpöge, with Claude), 20 November 2026</td><td className="num">175,187 files</td><td>verification record of the papers</td></tr>
                <tr><td>Certification by the Lean FRO and the Mathlib Initiative</td><td className="num">21 November 2026</td><td>their joint statement; it names Mathlib’s RiemannHypothesis and Alpöge’s release</td></tr>
                <tr><td><code>grh-lean</code>, readable edition, commit 72fead10</td><td className="num">25 November 2026</td><td>repository of grh-lean</td></tr>
                <tr><td>The argument, <code>src/New</code></td><td className="num">306 files · 191,998 lines</td><td>argument edition; 9,190 declarations by a text count</td></tr>
                <tr><td>The library, <code>src/Lib</code></td><td className="num">495 files · 285,088 lines</td><td>argument edition</td></tr>
                <tr><td>Number of theta lifts in the chain</td><td className="num">√x ≤ m ≤ 2√x</td><td>field of the data</td></tr>
                <tr><td>Share of the target spanned (Theorem B)</td><td className="num">≥ 1 − 4/b²</td><td>statement of Theorem B</td></tr>
                <tr><td>Checks of <code>grh-lean</code> by A. V. Sutherland (both editions)</td><td>compilation; axioms propext, Classical.choice, Quot.sound only; kernel replay; Comparator; lean4lean on the readable edition</td><td>verification record (his page, as read on 30 November 2026)</td></tr>
                <tr><td>Check of <code>grh-lean</code> by M. O. Rubinstein (compact edition)</td><td>Comparator</td><td>verification record (his page of 26 November 2026)</td></tr>
                <tr><td>This project’s runs on <code>grh-lean</code> and <code>TwinLadder</code>, 30 November 2026</td><td>accepted by leanchecker, nanoda, con-leche, con-ron; lean4lean gave no verdict; Comparator not run</td><td>CHECKERS.md</td></tr>
                <tr><td>Package <code>TwinLadder</code></td><td className="num">2,226 lines · 103 declarations</td><td>README of the package</td></tr>
                <tr><td>Share of the argument that <code>TwinLadder</code> proves again</td><td className="num">816 lines · 0.42%</td><td>geometric reduction, Section 9.2</td></tr>
                <tr><td>Reader’s edition of grh-lean: the argument</td><td className="num">386 pages · 541 statements</td><td>its README</td></tr>
                <tr><td>Written proof in conventional language (B. Liu, zeta function)</td><td className="num">603 pages</td><td>arXiv:2611.38136v1; unrefereed</td></tr>
                <tr><td>Human referee report on the mathematics</td><td>none published</td><td>verification record</td></tr>
              </tbody>
            </table>
          </div>

          <h3>Lines by folder of the argument</h3>
          <div className="hp-tablewrap">
            <table className="hp-table">
              <thead><tr><th>Folder of src/New</th><th>Files</th><th>Lines</th><th>Serves</th></tr></thead>
              <tbody>
                {NEW_FOLDERS.map((f) => (
                  <tr key={f.folder}>
                    <td>{f.folder}{f.note ? ` (${f.note})` : ''}</td>
                    <td className="num">{f.files}</td>
                    <td className="num">{fmt(f.lines)}</td>
                    <td>{f.role}</td>
                  </tr>
                ))}
                <tr><td>Total</td><td className="num">308</td><td className="num">192,036</td><td /></tr>
              </tbody>
            </table>
          </div>

          <h3>Glossary</h3>
          <p style={{ fontSize: 15, color: 'var(--ink-faint)' }}>
            Short descriptions for orientation. <code>grh-lean</code> uses its own definitions of several of these
            objects; the descriptions below are the usual ones and are simplified.
          </p>
          <dl className="hp-gloss">
            <div>
              <dt><ConceptTerm slug="dirichlet-l-function">Dirichlet L-function</ConceptTerm></dt>
              <dd>The function L(s, χ) = Σ χ(n) n<sup>−s</sup> attached to a Dirichlet character χ, continued to the complex plane. For the trivial character modulo 1 it is the Riemann zeta function.</dd>
            </div>
            <div>
              <dt><ConceptTerm slug="von-mangoldt-function">Von Mangoldt function</ConceptTerm></dt>
              <dd>Λ(n) = log p if n is a power of the prime p, and 0 otherwise. Sums of Λ count primes with logarithmic weights.</dd>
            </div>
            <div>
              <dt>Legendre symbol, quadratic character</dt>
              <dd>For a prime d, <M>{r`\chi_d(n)`}</M> is 1 if n is a nonzero square modulo d, −1 if it is not a square, and 0 if d divides n. For d ≡ 3 modulo 4 it is the character of the field K = Q(√−d): a prime p splits in K when <M>{r`\chi_d(p)=1`}</M> and is inert when <M>{r`\chi_d(p)=-1`}</M>.</dd>
            </div>
            <div>
              <dt>Landau’s lemma</dt>
              <dd>A Dirichlet series or Laplace transform with non-negative coefficients has a singularity at the real point of its abscissa of convergence. See also <ConceptTerm slug="pole">pole</ConceptTerm> and <ConceptTerm slug="residue">residue</ConceptTerm>.</dd>
            </div>
            <div>
              <dt>CM elliptic curve, CM point</dt>
              <dd>An elliptic curve whose endomorphism ring is larger than the integers; here a curve C/Λ with multiplication by the integers of K. As a point of the moduli space of elliptic curves it is called a CM point.</dd>
            </div>
            <div>
              <dt>Hermitian space, unitary group</dt>
              <dd>A vector space over the CM field E with a hermitian form, and the group of linear maps that preserve the form. The space is definite if the form is positive at every real place; then automorphic forms on its unitary group are functions on a finite set (algebraic modular forms).</dd>
            </div>
            <div>
              <dt>Theta lift</dt>
              <dd>A linear map from automorphic forms on one group to automorphic forms on another, defined by a kernel built from theta functions. The chain of step 2 is a composition of m theta lifts.</dd>
            </div>
            <div>
              <dt>Poincaré series, Poincaré map</dt>
              <dd>A form obtained by summing a function over a group, and the linear map that sends a source form to such a series. In step 2 it carries source forms to forms on the unitary group of Y₀.</dd>
            </div>
            <div>
              <dt>Lattice, twisted lattice</dt>
              <dd>A lattice is a discrete subgroup of full rank in a real or complex vector space with a norm. The twisted lattice of step 2 replaces the single lattice by a module of integral vectors at each prime and a norm at each conjugate.</dd>
            </div>
            <div>
              <dt>Covolume</dt>
              <dd>For a lattice, the volume of a fundamental cell. In step 2, a family has covolume at most c if the Gram determinant of the lifted family has absolute value at most e<sup>c</sup> at every conjugate; a Gram determinant is the square of a volume.</dd>
            </div>
            <div>
              <dt>Index</dt>
              <dd>For a sublattice, the number of cosets of the sublattice in the lattice. In step 2 it is measured prime by prime, on a logarithmic scale, by how far a family is from being integral.</dd>
            </div>
            <div>
              <dt>Height, product formula</dt>
              <dd>The height of step 2 adds a bound for the size of a number at the real places to bounds for its size at every prime. The product formula says that a nonzero rational number has the product of its absolute values at all places equal to 1; in the language of heights, the number 1 cannot have negative height.</dd>
            </div>
            <div>
              <dt>Hecke L-value</dt>
              <dd>A value, at a particular point, of the L-function of a Hecke character of a number field. In step 5 such values occur as squared norms of lifts of characters from the unitary group of rank one.</dd>
            </div>
            <div>
              <dt>Period</dt>
              <dd>Here: the real number Ω of step 3, defined by a formula with Euler’s constant, the logarithmic derivative of L(s, χ<sub>d</sub>) at s = 1 and the root discriminant of E. It sets the scale for the size of Taylor coefficients at the real places. The reader’s edition calls it a period of Chowla–Selberg type.</dd>
            </div>
            <div>
              <dt>Selmer group</dt>
              <dd>A group of Galois cohomology classes that satisfy a local condition at every place. In step 5, bounds for such groups control the denominators of the projection onto the lifts.</dd>
            </div>
            <div>
              <dt>Galois representation</dt>
              <dd>A linear representation of the Galois group of a number field. The library attaches such representations to eigenforms; step 5 uses them through the folder New/Congruences.</dd>
            </div>
            <div>
              <dt><ConceptTerm slug="lean-formalization">Lean, kernel, checker</ConceptTerm></dt>
              <dd>Lean 4 is a proof assistant. Its kernel accepts a declaration only if the proof term has the stated type. Independent checkers are separate programs that re-check exported proofs. Acceptance says that the proof terms type-check for the statements as written; it does not replace a reading of the mathematics.</dd>
            </div>
          </dl>
        </Step>

        {/* ------------------------------------------------------------ sources */}
        <section id="sources" className="hp-step">
          <h2>Sources</h2>
          <ol className="hp-sources">
            <li>
              <Ext href={GRH}>grh-lean</Ext>, L. Sernau and colleagues at Anthropic, with Claude; after
              L. Alpöge. Commit 72fead10 of 25 November 2026, readable edition (folder grh). Copyright 2026
              Anthropic, PBC; Apache License 2.0. Lean names and file names on this page are from it.
            </li>
            <li>
              <Ext href={PDF_SHORT}>Reader’s edition of grh-lean: the argument</Ext>{' '}
              (386 pages, version 2, 1 December 2026; formerly called the short edition, and its title page still
              carries the earlier wording), with its <Ext href={`${REPO}papers/short-proof/README.md`}>README</Ext>.
              Source of the statements, statement numbers, the leitfaden and the line counts.
            </li>
            <li>
              <Ext href={PDF_NOTE}>The deduction of the zero-free half-plane from Theorems A, B, C of grh-lean, in standard notation</Ext>{' '}
              (11 pages). Source of steps 6 and 7.
            </li>
            <li>
              <Ext href={PDF_GEO}>The twin ladder: a geometric reduction to stated theorems of grh-lean</Ext>{' '}
              (43 pages), with its <Ext href={`${REPO}papers/geometric-v2/README.md`}>README</Ext>, the{' '}
              <Ext href={`${REPO}papers/geometric-v2/lean/README.md`}>Lean package</Ext> and the{' '}
              <Ext href={`${REPO}papers/geometric-v2/lean/CHECKERS.md`}>record of checker runs</Ext>. Source of the
              ramp identity, the second form of the criterion, the measured share and the verification record.
            </li>
            <li>
              <Ext href={`${REPO}papers/concordance-liu/README.md`}>Concordance: B. Liu’s written proof, grh-lean, and the reader’s edition of grh-lean: the argument</Ext>.
              Source of the references to statements of B. Liu’s text.
            </li>
            <li>
              <Ext href={RUBINSTEIN}>M. O. Rubinstein, An outline of the shortened proof of the Riemann hypothesis</Ext>,
              version 1.5.7 of 29 November 2026, 49 pages. Follows grh-lean with the constants of the readable
              edition.
            </li>
            <li>
              <Ext href={LIU}>Baiying Liu, On a complete written proof of the Riemann Hypothesis</Ext>,
              arXiv:2611.38136v1, 27 November 2026, 603 pages; unrefereed preprint. Its companion on Dirichlet
              L-functions (698 pages) has been version 2 of the same arXiv identifier since 1 December 2026 and was
              not read for this page.
            </li>
            <li>
              <Ext href={PDF_FORM}>A geometric form of the argument of grh-lean: degrees, frames and the theta chain (after Alpöge)</Ext>{' '}
              (31 pages, 2 December 2026, released 3 December 2026), with its{' '}
              <Ext href={`${REPO}papers/geometric-form/README.md`}>README</Ext> and the{' '}
              <Ext href={`${REPO}papers/geometric-form/REFEREE.md`}>report of its internal check</Ext> of
              2 December 2026 (a second AI pass, not a person). Source of the frame picture in step 4, of the wording on Taylor
              coefficients in step 3, and of the sentences that say what the description is not (steps 5 and 6).
            </li>
          </ol>
          <div style={{ marginTop: 22, fontSize: 14.5 }}>
            <Link to="/key-results">Key results →</Link>
            <span style={{ color: 'var(--ink-faint)' }}> · </span>
            <Link to="/guide">Guide to the Riemann Hypothesis →</Link>
            <span style={{ color: 'var(--ink-faint)' }}> · </span>
            <Link to="/what-we-know">What we know →</Link>
            <span style={{ color: 'var(--ink-faint)' }}> · </span>
            <Link to="/">← home</Link>
          </div>
        </section>
      </article>
    </div>
  );
}
