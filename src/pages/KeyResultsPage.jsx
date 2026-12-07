import React from 'react';
import { Link } from 'react-router-dom';
import { EditorialHeader, GradeChip } from '../components/editorial/PostLayout.jsx';
import {
  ASSESSMENT_REPORT,
  KEY_RESULTS,
  KEY_RESULT_CRITERIA,
  KEY_RESULT_GROUPS,
  KEY_RESULT_SCALES,
  KEY_RESULT_STATUSES,
  KEY_RESULT_TIERS,
  REPO_BLOB_BASE,
  STRESS_TEST_REPORT,
  groupItems,
  hasRanking,
  importanceCounts,
  rankedSections,
} from '../data/key-results.js';
import { RH_FORMAL_PROOF_STATUS } from '../data/program-status-current.js';
import { LambdaAfterProofNote } from '../components/ProgramStatus.jsx';

/* /key-results — what the project has found as of 7 December 2026. Static and
   import-light: all content is in src/data/key-results.js.

   The page has three parts. (1) How the items were assessed: the two-stage
   review of 2026-11-21 for the 22 earlier items, the assessment of 2026-12-02
   for the later ones, and the importance scale. (2) The ranked list: every item
   by rank under the tier headings of KEY_RESULT_TIERS, every tier shown, an
   empty tier stated as empty. (3) The items in full, grouped by the five
   directions of the README (KEY_RESULT_GROUPS), in rank order inside a group. */

const H2 = { fontFamily: 'var(--ed-display)', fontWeight: 560, fontSize: 22, margin: '30px 0 4px', color: 'var(--ink)' };
const LBL = { fontSize: 10.5, color: 'var(--faint)', textTransform: 'uppercase', letterSpacing: '.08em' };
const BOX = { border: '1px solid var(--hairline)', borderRadius: 8, background: 'var(--paper2)', padding: '14px 16px' };
const SEP = <span style={{ color: 'var(--faint)' }}> · </span>;
const GROUP_HEADING = Object.fromEntries(KEY_RESULT_GROUPS.map((g) => [g.id, g.heading]));
const TIER_MEANING = Object.fromEntries(KEY_RESULT_TIERS.map((t) => [t.tier, t.meaning]));
const isScore = (v) => typeof v === 'number' && Number.isFinite(v);
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;

function StatusChip({ status }) {
  const s = KEY_RESULT_STATUSES[status];
  if (!s) return null;
  return <GradeChip grade={s.grade}>{s.label}</GradeChip>;
}

function Field({ label, children }) {
  return (
    <div style={{ marginTop: 6, fontSize: 13, color: 'var(--ink-soft)', lineHeight: 1.55, overflowWrap: 'anywhere' }}>
      <span className="ed-mono" style={LBL}>{label}</span>{' '}
      {children}
    </div>
  );
}

function ScoreLine({ r }) {
  const parts = [];
  if (isScore(r.importance)) parts.push(<span key="i">importance {r.importance} of 5</span>);
  if (isScore(r.arbitrariness)) parts.push(<span key="a">arbitrariness {r.arbitrariness} of 5</span>);
  if (r.verification) parts.push(<span key="v">{r.verification}</span>);
  if (r.novelty) parts.push(<span key="n">novelty: {r.novelty}</span>);
  return (
    <Field label="Assessment">
      {parts.map((el, i) => <React.Fragment key={el.key}>{i > 0 && SEP}{el}</React.Fragment>)}
    </Field>
  );
}

function ResultCard({ r }) {
  const links = [
    ...r.links.map((l) => <Link key={`i:${l.to}`} to={l.to}>{l.label} →</Link>),
    ...r.external.map((l) => <a key={`e:${l.href}`} href={l.href}>{l.label} →</a>),
  ];
  return (
    <div id={r.id} className="kr-item" style={BOX}>
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 10, flexWrap: 'wrap', marginBottom: 5 }}>
        {isScore(r.rank) && <span className="ed-mono kr-rank" style={{ fontSize: 12, color: 'var(--faint)' }}>{r.rank}</span>}
        <strong style={{ color: 'var(--ink)', fontSize: 15.5 }}>{r.title}</strong>
        <StatusChip status={r.status} />
        {r.inPreparation && <GradeChip grade="CONTRACT">in preparation</GradeChip>}
      </div>
      <div className="kr-statement" style={{ fontSize: 14.5, color: 'var(--ink)', lineHeight: 1.6, overflowWrap: 'anywhere' }}>{r.statement}</div>
      {r.evidence && <Field label="Evidence">{r.evidence}</Field>}
      {r.statusNote && <Field label="Limits">{r.statusNote}</Field>}
      {r.afterProof && <Field label="Beside the formal proof">{r.afterProof}</Field>}
      <ScoreLine r={r} />
      {r.why && <Field label="Why this score">{r.why}</Field>}
      {r.detail && (
        <details className="kr-detail" style={{ marginTop: 7, fontSize: 13, color: 'var(--ink-soft)', lineHeight: 1.55 }}>
          <summary style={{ cursor: 'pointer' }}>
            <span className="ed-mono" style={LBL}>Full statement as checked on 21 November 2026</span>
          </summary>
          <div style={{ marginTop: 5, overflowWrap: 'anywhere' }}>{r.detail}</div>
        </details>
      )}
      {(links.length > 0 || r.repo.length > 0 || r.review) && (
        <div style={{ marginTop: 9, paddingTop: 8, borderTop: '1px solid var(--hairline)' }}>
          {links.length > 0 && (
            <div className="kr-links" style={{ fontSize: 13, lineHeight: 1.7 }}>
              <span className="ed-mono" style={LBL}>On this site</span>{' '}
              {links.map((el, i) => <React.Fragment key={el.key}>{i > 0 && SEP}{el}</React.Fragment>)}
            </div>
          )}
          {r.repo.length > 0 && (
            <div className="kr-repo" style={{ fontSize: 13, lineHeight: 1.7, overflowWrap: 'anywhere' }}>
              <span className="ed-mono" style={LBL}>In the repository</span>{' '}
              {r.repo.map((f, i) => (
                <React.Fragment key={f.path}>
                  {i > 0 && SEP}
                  <a href={`${REPO_BLOB_BASE}${f.path}`} target="_blank" rel="noreferrer">{f.label} ↗</a>
                </React.Fragment>
              ))}
            </div>
          )}
          {r.review && (
            <div className="kr-review" style={{ fontSize: 13, lineHeight: 1.7 }}>
              <span className="ed-mono" style={LBL}>Review files</span>{' '}
              <a href={`${REPO_BLOB_BASE}${r.review.verdict}`} target="_blank" rel="noreferrer">first verdict ↗</a>
              {SEP}
              <a href={`${REPO_BLOB_BASE}${r.review.referee}`} target="_blank" rel="noreferrer">referee (final) ↗</a>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

function jumpTo(id) {
  const el = typeof document !== 'undefined' && document.getElementById(id);
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function RankedList() {
  return rankedSections(KEY_RESULTS, { withEmptyTiers: true }).map((sec, i) => (
    <section key={`${sec.tier || 'ranked'}-${i}`} className="kr-tier" data-tier={sec.tier || ''} style={{ marginTop: 14 }}>
      <div style={{ fontSize: 14, color: 'var(--ink)', lineHeight: 1.5 }}>
        <strong>{cap(sec.tier || 'ranked')}</strong>
        {sec.tier && TIER_MEANING[sec.tier] && (
          <span style={{ color: 'var(--ink-soft)' }}>
            {' '}· {TIER_MEANING[sec.tier]}
            {sec.items.length > 0 && <> {plural(sec.items.length, 'item', 'items')}.</>}
          </span>
        )}
      </div>
      {sec.items.length === 0 ? (
        <p className="kr-tier-empty" style={{ fontSize: 13.5, color: 'var(--ink)', margin: '4px 0 0' }}>
          No item is placed in this tier.
        </p>
      ) : (
        <ol style={{ listStyle: 'none', padding: 0, margin: '5px 0 0', display: 'grid', gap: 2 }}>
          {sec.items.map((r) => (
            <li key={r.id} className="kr-row" style={{ display: 'flex', alignItems: 'baseline', gap: 8, flexWrap: 'wrap', fontSize: 13.5, lineHeight: 1.5 }}>
              <span className="ed-mono" style={{ fontSize: 11.5, color: 'var(--faint)', minWidth: '1.6em', textAlign: 'right' }}>{r.rank}</span>
              <button
                type="button"
                onClick={() => jumpTo(r.id)}
                style={{ background: 'none', border: 0, padding: 0, font: 'inherit', color: 'var(--ink)', textAlign: 'left', cursor: 'pointer', textDecoration: 'underline', textDecorationColor: 'var(--hairline)', textUnderlineOffset: 3, flex: '0 1 auto', minWidth: 0 }}
              >
                {r.title}
              </button>
              <span className="ed-mono" style={{ fontSize: 11, color: 'var(--faint)' }}>
                {KEY_RESULT_STATUSES[r.status]?.label} · importance {r.importance} · {GROUP_HEADING[r.group]}
              </span>
            </li>
          ))}
        </ol>
      )}
    </section>
  ));
}

function GroupedView() {
  return KEY_RESULT_GROUPS.map((g) => {
    const items = groupItems(g.id);
    if (items.length === 0) return null;
    return (
      <section key={g.id} id={`group-${g.id}`} className="kr-group">
        <h2 style={H2}>{g.heading}</h2>
        <p style={{ fontSize: 14, color: 'var(--ink-soft)', margin: '0 0 10px', maxWidth: '54rem' }}>
          {g.blurb} {plural(items.length, 'item', 'items')}.
        </p>
        <div style={{ display: 'grid', gap: 12 }}>
          {items.map((r) => <ResultCard key={r.id} r={r} />)}
        </div>
      </section>
    );
  });
}

function HowToRead() {
  const earlier = KEY_RESULTS.filter((r) => r.assessed === 'stress-test').length;
  const later = KEY_RESULTS.length - earlier;
  const pending = KEY_RESULTS.filter((r) => r.inPreparation).length;
  const counts = importanceCounts().filter((c) => c.n > 0);
  return (
    <div className="kr-howto" style={{ ...BOX, margin: '16px 0 0', maxWidth: '54rem' }}>
      <div className="ed-mono" style={{ ...LBL, marginBottom: 5 }}>How to read this · how these were assessed</div>
      <p style={{ fontSize: 14.5, color: 'var(--ink)', lineHeight: 1.6, margin: 0 }}>
        {earlier} items come from the review of 21 November 2026, in which each was re-run and checked by two
        independent reviewers, both AI agents; their statements, limits and scores are those of that review.
        {' '}{later} items cover work released or written from 24 November to 2 December 2026. They were assessed
        on 2 December 2026 (one of them, the geometric form of the argument, on 3 December; the maxima law for the
        time delay was assessed again on 7 December 2026 after a literature search and has a lower score) by one AI agent from
        the documents each item links to, with the same scales, and were not re-run or given a second reviewer;
        {pending === 0
          ? ' the texts of all of them are in the repository, and no item is marked in preparation.'
          : ` ${pending} of them rest on texts that are not yet in the repository and are marked in preparation.`}
        {' '}None of this is external peer review.
      </p>
      <p style={{ fontSize: 14, color: 'var(--ink-soft)', lineHeight: 1.6, margin: '8px 0 0' }}>
        Each item gives one sentence saying what holds, the kind of result, the evidence, the limits and the links.
        Items are ranked by what was verified, then by how little the result depends on the project’s own choices,
        then by consequence. Two scores: arbitrariness ({KEY_RESULT_SCALES.arbitrariness}) and importance
        ({KEY_RESULT_SCALES.importance}).
      </p>
      <div style={{ display: 'grid', gap: 3, margin: '8px 0 0' }}>
        {KEY_RESULT_CRITERIA.map((c) => (
          <div key={c.score} className="kr-criterion" style={{ display: 'flex', gap: 8, alignItems: 'baseline', fontSize: 13, color: 'var(--ink-soft)', lineHeight: 1.5 }}>
            <span className="ed-mono" style={{ fontSize: 11.5, color: 'var(--faint)', flex: '0 0 auto' }}>{c.score}</span>
            <span>{c.test}</span>
          </div>
        ))}
      </div>
      <p className="kr-counts" style={{ fontSize: 14, color: 'var(--ink)', lineHeight: 1.6, margin: '8px 0 0' }}>
        Outcome: {counts.map((c, i) => (
          <React.Fragment key={c.score}>{i > 0 && ', '}{plural(c.n, 'item', 'items')} at importance {c.score}</React.Fragment>
        ))}; none at 4 or 5. No item gives new information on the location of zeros of ζ, and none changes a
        refereed bound on the de Bruijn-Newman constant.
      </p>
      <p style={{ fontSize: 13.5, margin: '8px 0 0' }}>
        <a href={`${REPO_BLOB_BASE}${STRESS_TEST_REPORT}`} target="_blank" rel="noreferrer">Ranking report of 21 November ↗</a>
        {SEP}
        <a href={`${REPO_BLOB_BASE}${ASSESSMENT_REPORT}`} target="_blank" rel="noreferrer">Assessment of 2 December ↗</a>
      </p>
    </div>
  );
}

export default function KeyResultsPage() {
  const ranked = hasRanking(KEY_RESULTS);
  return (
    <div className="ed-root">
      <EditorialHeader />
      <div className="ed-full kr-page" style={{ maxWidth: '72rem', padding: '28px clamp(16px, 4vw, 34px) 70px' }}>
        <div className="ed-lbl">summary · {KEY_RESULTS.length} items · 2 December 2026</div>
        <h1 style={{ fontFamily: 'var(--ed-display)', fontWeight: 560, fontSize: 38, lineHeight: 1.1, margin: '6px 0 10px', color: 'var(--ink)' }}>
          Key results
        </h1>
        <p style={{ fontSize: 16, color: 'var(--ink-soft)', lineHeight: 1.6, maxWidth: '54rem' }}>
          What the project has found, in five directions: alternative routes, compressed routes, understanding
          the zeta function, applying it, and results that stand independently of RH. Each item states what
          holds and how far, names its kind and its evidence, and links to the pages of this site and the files
          of the repository where the work is.
        </p>
        {ranked && <HowToRead />}
        <div className="ed-verdict" style={{ margin: '14px 0 0', maxWidth: '54rem' }}>
          None of the results is externally refereed. {RH_FORMAL_PROOF_STATUS} That proof is not a result of this
          project. The one item here whose final theorems have the type of Mathlib’s RiemannHypothesis is a
          reduction: it imports the main theorems of the Lean development it follows and proves only the
          last step.
        </div>
        <LambdaAfterProofNote style={{ margin: '14px 0 0', maxWidth: '54rem' }} />

        <h2 style={H2}>Kinds of result</h2>
        <div style={{ display: 'grid', gap: 7, marginTop: 8, maxWidth: '54rem' }}>
          {Object.entries(KEY_RESULT_STATUSES).map(([key, s]) => (
            <div key={key} style={{ display: 'flex', alignItems: 'baseline', gap: 10, flexWrap: 'wrap', fontSize: 13.5, color: 'var(--ink-soft)', lineHeight: 1.5 }}>
              <GradeChip grade={s.grade}>{s.label}</GradeChip>
              <span style={{ flex: '1 1 22rem' }}>{s.meaning}</span>
            </div>
          ))}
        </div>

        {ranked && (
          <section id="ranked-list" className="kr-ranked">
            <h2 style={H2}>Ranked list</h2>
            <p style={{ fontSize: 14, color: 'var(--ink-soft)', margin: '0 0 2px', maxWidth: '54rem' }}>
              All {KEY_RESULTS.length} items in rank order. A title opens the item below.
            </p>
            <RankedList />
          </section>
        )}

        <GroupedView />

        <div style={{ marginTop: 30, fontSize: 13.5 }}>
          <Link to="/how-the-proof-works">How the proof works →</Link>
          {SEP}
          <Link to="/results">Graded results →</Link>
          {SEP}
          <Link to="/what-we-know">What we know →</Link>
          {SEP}
          <Link to="/routes-roadmap">Fifty research routes →</Link>
          {SEP}
          <Link to="/rh-research-modules">RH research modules →</Link>
          {SEP}
          <Link to="/">← home</Link>
        </div>
      </div>
    </div>
  );
}
