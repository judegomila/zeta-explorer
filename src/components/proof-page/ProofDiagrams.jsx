import React, { useId } from 'react';

/* Static inline SVG diagrams for /how-the-proof-works.
   No data imports, no animation, no libraries. Colours are the tokens of the
   editorial theme (src/styles/tokens.css), read through CSS variables, so the
   drawings follow the theme of the root they are placed in. Each diagram has a
   <title> and a <desc> (text alternative) and draws nothing that the page text
   does not state. */

const INK = 'var(--ink)';
const SOFT = 'var(--ink-soft)';
const FAINT = 'var(--ink-faint)';
const RULE = 'var(--rule)';
const ACCENT = 'var(--accent)';
const BRASS = 'var(--brass)';
const BLUE = 'var(--status-open)';
const TINT = 'var(--paper-3)';
const MONO = 'var(--ed-mono)';

function Svg({ w, h, title, desc, children }) {
  const id = useId();
  return (
    <svg
      className="hp-svg"
      viewBox={`0 0 ${w} ${h}`}
      role="img"
      aria-labelledby={`${id}-t ${id}-d`}
      style={{ width: '100%', maxWidth: w * 1.25, height: 'auto', display: 'block', margin: '0 auto' }}
    >
      <title id={`${id}-t`}>{title}</title>
      <desc id={`${id}-d`}>{desc}</desc>
      {children}
    </svg>
  );
}

/* "d_{T}" in a label string is drawn as d with a lowered, smaller T. */
function rich(str, size) {
  if (typeof str !== 'string' || !str.includes('_{')) return str;
  const parts = str.split(/_\{([^}]*)\}/);
  return parts.map((part, i) => {
    if (i % 2 === 1) return <tspan key={i} dy={size * 0.28} fontSize={size * 0.76}>{part}</tspan>;
    if (i === 0) return part;
    return part ? <tspan key={i} dy={-size * 0.28}>{part}</tspan> : null;
  });
}

function Txt({ x, y, children, size = 11, fill = SOFT, anchor = 'start', weight = 400, italic = false }) {
  return (
    <text x={x} y={y} fontFamily={MONO} fontSize={size} fill={fill} textAnchor={anchor} fontWeight={weight} fontStyle={italic ? 'italic' : 'normal'}>
      {rich(children, size)}
    </text>
  );
}

function ArrowDefs({ id, color = INK }) {
  return (
    <defs>
      <marker id={id} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0 0L10 5L0 10z" fill={color} />
      </marker>
    </defs>
  );
}

/* 0. The half-plane Re s > 1/2 of the final statement. */
export function HalfPlaneDiagram() {
  const X0 = 110; const XH = 180; const X1 = 250; const Y = 105;
  return (
    <Svg
      w={380} h={210}
      title="The half-plane of the final statement"
      desc="The complex plane with the vertical lines Re s = 0, Re s = 1/2 and Re s = 1. The region to the right of Re s = 1/2 is shaded and labelled: L(s, chi) is not zero here. The point s = 1 is marked as excluded when the character is trivial."
    >
      <rect x={XH} y={12} width={380 - XH - 8} height={186} fill={TINT} />
      <line x1={8} y1={Y} x2={372} y2={Y} stroke={RULE} strokeWidth="1" />
      <line x1={X0} y1={12} x2={X0} y2={198} stroke={RULE} strokeWidth="1" />
      <line x1={X1} y1={12} x2={X1} y2={198} stroke={RULE} strokeWidth="1" strokeDasharray="2 4" />
      <line x1={XH} y1={12} x2={XH} y2={198} stroke={ACCENT} strokeWidth="1.6" />
      <circle cx={X1} cy={Y} r="4" fill="var(--paper)" stroke={INK} strokeWidth="1.4" />
      <Txt x={X0} y={208} anchor="middle" size={10}>Re s = 0</Txt>
      <Txt x={XH} y={208} anchor="middle" size={10} fill={ACCENT}>Re s = 1/2</Txt>
      <Txt x={X1} y={208} anchor="middle" size={10}>Re s = 1</Txt>
      <Txt x={XH + 12} y={40} fill={INK} size={12}>L(s, χ) ≠ 0</Txt>
      <Txt x={XH + 12} y={56} size={10}>for Re s &gt; 1/2</Txt>
      <Txt x={X1 + 9} y={Y - 9} size={10}>s = 1: excluded</Txt>
      <Txt x={X1 + 9} y={Y + 18} size={10}>when χ is trivial</Txt>
      <Txt x={14} y={28} size={10}>no statement</Txt>
      <Txt x={14} y={42} size={10}>is made here</Txt>
    </Svg>
  );
}

/* 1. The weights Lambda(n) (1 - chi_d(n)) for d = 7, n <= 32, computed here. */
function legendre(n, p) {
  const r = ((n % p) + p) % p;
  if (r === 0) return 0;
  let acc = 1;
  for (let i = 0; i < (p - 1) / 2; i++) acc = (acc * r) % p;
  return acc === 1 ? 1 : -1;
}
function vonMangoldt(n) {
  if (n < 2) return 0;
  for (let p = 2; p <= n; p++) {
    if (n % p === 0) {
      let m = n;
      while (m % p === 0) m /= p;
      return m === 1 ? Math.log(p) : 0;
    }
  }
  return 0;
}
export function PrimeWeightsDiagram() {
  const D = 7; const NMAX = 32;
  const L = 34; const R = 372; const BASE = 150; const TOP = 22;
  const rows = [];
  for (let n = 2; n <= NMAX; n++) {
    const lam = vonMangoldt(n);
    if (lam > 0) rows.push({ n, w: lam * (1 - legendre(n, D)) });
  }
  const wmax = Math.max(...rows.map((r) => r.w));
  const x = (n) => L + ((n - 1) / (NMAX - 1)) * (R - L);
  const hgt = (w) => (w / wmax) * (BASE - TOP);
  return (
    <Svg
      w={380} h={212}
      title="The weights of the prime sum for d = 7"
      desc={`Bar chart of the weight Lambda(n) times (1 minus chi_7(n)) for the prime powers n up to ${NMAX}. Positive weights: ${rows.filter((r) => r.w > 0).map((r) => `n = ${r.n}: ${r.w.toFixed(2)}`).join('; ')}. Weight zero: ${rows.filter((r) => r.w === 0).map((r) => r.n).join(', ')}.`}
    >
      <line x1={L - 8} y1={BASE} x2={R + 6} y2={BASE} stroke={RULE} strokeWidth="1" />
      {rows.map((r) => (r.w > 0 ? (
        <g key={r.n}>
          <rect x={x(r.n) - 3.5} y={BASE - hgt(r.w)} width="7" height={hgt(r.w)} fill={ACCENT} />
          <Txt x={x(r.n)} y={BASE + 13} anchor="middle" size={10} fill={INK}>{r.n}</Txt>
        </g>
      ) : (
        <g key={r.n}>
          <circle cx={x(r.n)} cy={BASE} r="3" fill="var(--paper)" stroke={FAINT} strokeWidth="1.2" />
          <Txt x={x(r.n)} y={BASE + 27} anchor="middle" size={9} fill={FAINT}>{r.n}</Txt>
        </g>
      )))}
      <Txt x={L - 8} y={14} size={10}>weight Λ(n)(1 − χ₇(n))</Txt>
      <Txt x={R + 6} y={BASE + 13} anchor="end" size={10}>n</Txt>
      <rect x={L - 8} y={194} width="7" height="9" fill={ACCENT} />
      <Txt x={L + 4} y={202} size={10}>χ₇(n) = −1, or n = 7</Txt>
      <circle cx={210} cy={198.5} r="3" fill="var(--paper)" stroke={FAINT} strokeWidth="1.2" />
      <Txt x={218} y={202} size={10}>χ₇(n) = 1: weight 0</Txt>
    </Svg>
  );
}

/* 2. Source forms, the Poincare map, and the chain of theta lifts. */
export function ChainDiagram() {
  const box = (x, y, w, h, l1, l2, strong) => (
    <g>
      <rect x={x} y={y} width={w} height={h} rx="5" fill={strong ? TINT : 'var(--paper)'} stroke={strong ? INK : RULE} strokeWidth="1.2" />
      <Txt x={x + w / 2} y={y + (l2 ? h / 2 - 2 : h / 2 + 4)} anchor="middle" fill={INK} size={11}>{l1}</Txt>
      {l2 && <Txt x={x + w / 2} y={y + h / 2 + 12} anchor="middle" size={9}>{l2}</Txt>}
    </g>
  );
  const arrow = (x1, y1, x2, y2) => <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={INK} strokeWidth="1.2" markerEnd="url(#hp-arr-chain)" />;
  return (
    <Svg
      w={400} h={210}
      title="Source forms, target forms and the chain of theta lifts"
      desc="Top row: source forms on the unitary group of the definite space X0 are sent by the Poincare map, and its translates by a finite group, to target forms on the unitary group of Y0. Bottom row: a chain of m theta lifts carries forms on Y0 to Y1, Y2 and so on to Ym, which is definite; size and integrality are read on Ym. The number m lies between the square root of x and twice the square root of x."
    >
      <ArrowDefs id="hp-arr-chain" />
      {box(8, 14, 150, 42, 'source forms', 'on U(X₀), X₀ definite')}
      {box(242, 14, 150, 42, 'target forms', 'on U(Y₀)', true)}
      {arrow(160, 35, 239, 35)}
      <Txt x={200} y={28} anchor="middle" size={10}>Poincaré map</Txt>
      <Txt x={200} y={50} anchor="middle" size={9}>and translates</Txt>
      <line x1={317} y1={58} x2={317} y2={84} stroke={RULE} strokeWidth="1" strokeDasharray="3 3" />
      <line x1={317} y1={84} x2={36} y2={84} stroke={RULE} strokeWidth="1" strokeDasharray="3 3" />
      <line x1={36} y1={84} x2={36} y2={110} stroke={RULE} strokeWidth="1" strokeDasharray="3 3" />
      {box(8, 112, 56, 36, 'Y₀', null, true)}
      {box(98, 112, 56, 36, 'Y₁')}
      {box(188, 112, 56, 36, 'Y₂')}
      {box(336, 112, 56, 36, 'Yₘ', null, true)}
      {arrow(66, 130, 95, 130)}
      {arrow(156, 130, 185, 130)}
      {arrow(246, 130, 272, 130)}
      {arrow(306, 130, 333, 130)}
      <Txt x={289} y={134} anchor="middle" fill={INK} size={12}>…</Txt>
      <Txt x={80} y={124} anchor="middle" size={10}>θ</Txt>
      <Txt x={170} y={124} anchor="middle" size={10}>θ</Txt>
      <Txt x={259} y={124} anchor="middle" size={10}>θ</Txt>
      <Txt x={319} y={124} anchor="middle" size={10}>θ</Txt>
      <path d="M36 158 v8 h328 v-8" fill="none" stroke={FAINT} strokeWidth="1" />
      <Txt x={200} y={182} anchor="middle" size={10}>m theta lifts, √x ≤ m ≤ 2√x; rank of Yⱼ = r + j·t</Txt>
      <Txt x={200} y={198} anchor="middle" size={10}>Yₘ is definite: size and integrality are read there</Txt>
    </Svg>
  );
}

/* 3. The ramp weight (y/n - kappa)_+ against n (logarithmic axis), y/kappa = 40. */
export function RampDiagram() {
  const L = 44; const R = 372; const BASE = 150; const TOP = 22;
  const NMIN = 2; const NMAX = 80; const RATIO = 40; const VMAX = 20;
  const x = (n) => L + (Math.log(n / NMIN) / Math.log(NMAX / NMIN)) * (R - L);
  const val = (n) => Math.max(RATIO / n - 1, 0);
  const y = (v) => BASE - (Math.min(v, VMAX) / VMAX) * (BASE - TOP);
  const pts = [];
  for (let i = 0; i <= 120; i++) {
    const n = NMIN * Math.pow(RATIO / NMIN, i / 120);
    pts.push(`${x(n).toFixed(1)},${y(val(n)).toFixed(1)}`);
  }
  const ticks = [2, 3, 9, 27, 40, 80];
  return (
    <Svg
      w={380} h={198}
      title="The ramp weight against n"
      desc="Graph of the weight (y/n minus kappa), cut off at zero, against n on a logarithmic axis, with y/kappa = 40. The weight decreases and is zero for n at least 40. For a prime p = 3 taken inert, the odd powers 3 and 27 are marked as contributing, with values 12.3 kappa and 0.48 kappa; the even power 9 is marked as not counted."
    >
      <line x1={L} y1={BASE} x2={R + 4} y2={BASE} stroke={RULE} strokeWidth="1" />
      <line x1={L} y1={TOP - 6} x2={L} y2={BASE} stroke={RULE} strokeWidth="1" />
      <polyline points={pts.join(' ')} fill="none" stroke={INK} strokeWidth="1.5" />
      <line x1={x(RATIO)} y1={BASE} x2={x(NMAX)} y2={BASE} stroke={INK} strokeWidth="1.5" />
      {ticks.map((n) => (
        <g key={n}>
          <line x1={x(n)} y1={BASE} x2={x(n)} y2={BASE + 4} stroke={FAINT} strokeWidth="1" />
          <Txt x={x(n)} y={BASE + 15} anchor="middle" size={10} fill={n === 40 ? INK : SOFT}>{n}</Txt>
        </g>
      ))}
      {[3, 27].map((n) => (
        <g key={n}>
          <line x1={x(n)} y1={BASE} x2={x(n)} y2={y(val(n))} stroke={ACCENT} strokeWidth="2" />
          <circle cx={x(n)} cy={y(val(n))} r="3.4" fill={ACCENT} />
        </g>
      ))}
      <circle cx={x(9)} cy={y(val(9))} r="3.4" fill="var(--paper)" stroke={FAINT} strokeWidth="1.3" />
      <Txt x={x(3) + 8} y={y(val(3)) + 2} size={10} fill={INK}>n = 3: 12.3 κ</Txt>
      <Txt x={x(9) + 6} y={y(val(9)) - 30} size={10}>n = 9: even power,</Txt>
      <Txt x={x(9) + 6} y={y(val(9)) - 18} size={10}>not counted</Txt>
      <line x1={x(9) + 2} y1={y(val(9)) - 4} x2={x(9) + 8} y2={y(val(9)) - 14} stroke={FAINT} strokeWidth="1" />
      <Txt x={x(27) + 2} y={y(val(27)) - 24} size={10} fill={INK}>n = 27: 0.48 κ</Txt>
      <line x1={x(27)} y1={y(val(27)) - 5} x2={x(27) + 6} y2={y(val(27)) - 20} stroke={FAINT} strokeWidth="1" />
      <Txt x={L + 6} y={TOP - 8} size={10}>(y/n − κ)₊</Txt>
      <Txt x={x(40)} y={BASE + 28} anchor="middle" size={10} fill={INK}>= y/κ</Txt>
      <Txt x={L} y={BASE + 40} size={10}>n, logarithmic scale; the weight is 0 for n ≥ y/κ</Txt>
    </Svg>
  );
}

/* 4. The share of the target that the chosen translates span. Not to scale. */
export function ShareDiagram() {
  const L = 14; const R = 386; const CUT = 318;
  return (
    <Svg
      w={400} h={112}
      title="Share of the target forms spanned by the chosen translates"
      desc="A horizontal bar stands for the dimension of the space of target forms. A long left part is labelled: spanned by the images of the chosen translates, at least the share 1 minus 4 over b squared. A short right part is labelled: at most the share 4 over b squared. The drawing is not to scale."
    >
      <rect x={L} y={34} width={CUT - L} height={30} fill={TINT} stroke={INK} strokeWidth="1.2" />
      <rect x={CUT} y={34} width={R - CUT} height={30} fill="var(--paper)" stroke={INK} strokeWidth="1.2" strokeDasharray="4 3" />
      <Txt x={(L + CUT) / 2} y={53} anchor="middle" fill={INK} size={11}>span of the chosen translates</Txt>
      <Txt x={(L + CUT) / 2} y={82} anchor="middle" size={10}>{'dimension ≥ (1 − 4/b²)·d_{T}'}</Txt>
      <Txt x={(CUT + R) / 2} y={82} anchor="middle" size={10}>{'≤ (4/b²)·d_{T}'}</Txt>
      <path d={`M${L} 22 h${R - L}`} stroke={FAINT} strokeWidth="1" />
      <path d={`M${L} 18 v8 M${R} 18 v8`} stroke={FAINT} strokeWidth="1" />
      <Txt x={(L + R) / 2} y={14} anchor="middle" size={10}>{'target forms, dimension d_{T}'}</Txt>
      <Txt x={(L + R) / 2} y={104} anchor="middle" size={10} italic>not to scale: b is large, so the right part is far thinner</Txt>
    </Svg>
  );
}

/* 5. A lattice in the plane: covolume cell, two lattice vectors of index 2. */
export function LatticeDiagram() {
  const O = { x: 150, y: 172 };
  const e1 = { x: 44, y: 0 }; const e2 = { x: 16, y: -34 };
  const P = (i, j) => ({ x: O.x + i * e1.x + j * e2.x, y: O.y + i * e1.y + j * e2.y });
  const dots = [];
  for (let i = -4; i <= 6; i++) {
    for (let j = -2; j <= 4; j++) {
      const p = P(i, j);
      if (p.x > 10 && p.x < 390 && p.y > 62 && p.y < 210) dots.push({ ...p, k: `${i},${j}` });
    }
  }
  const y1 = P(1, 1); const y2 = P(-1, 1); const y12 = P(0, 2);
  const c1 = P(3, 0); const c2 = P(4, 0); const c3 = P(4, 1); const c4 = P(3, 1);
  const poly = (...ps) => ps.map((p) => `${p.x},${p.y}`).join(' ');
  return (
    <Svg
      w={400} h={218}
      title="A lattice in the plane, its covolume, and two lattice vectors"
      desc="Dots form a lattice in the plane. One fundamental cell is shaded; its area is the covolume. Two lattice vectors y1 and y2 are drawn from a common point; the parallelogram they span is outlined and has twice the area of the fundamental cell, so the index is 2. Its area is at most the product of the lengths of y1 and y2."
    >
      <ArrowDefs id="hp-arr-lat" color={ACCENT} />
      <polygon points={poly(c1, c2, c3, c4)} fill={TINT} stroke={BRASS} strokeWidth="1.2" />
      <polygon points={poly(O, y1, y12, y2)} fill="none" stroke={ACCENT} strokeWidth="1" strokeDasharray="4 3" />
      {dots.map((d) => <circle key={d.k} cx={d.x} cy={d.y} r="2.2" fill={SOFT} />)}
      <line x1={O.x} y1={O.y} x2={y1.x} y2={y1.y} stroke={ACCENT} strokeWidth="1.8" markerEnd="url(#hp-arr-lat)" />
      <line x1={O.x} y1={O.y} x2={y2.x} y2={y2.y} stroke={ACCENT} strokeWidth="1.8" markerEnd="url(#hp-arr-lat)" />
      <circle cx={O.x} cy={O.y} r="3" fill={INK} />
      <Txt x={y1.x + 7} y={y1.y + 4} fill={INK} size={12}>y₁</Txt>
      <Txt x={y2.x - 20} y={y2.y + 4} fill={INK} size={12}>y₂</Txt>
      <Txt x={14} y={20} size={10} fill={INK}>dashed cell of y₁, y₂:</Txt>
      <Txt x={14} y={34} size={10}>area = index × covolume</Txt>
      <Txt x={14} y={48} size={10}>(index 2 here) ≤ |y₁|·|y₂|</Txt>
      <Txt x={386} y={20} size={10} fill={INK} anchor="end">shaded cell:</Txt>
      <Txt x={386} y={34} size={10} anchor="end">area = covolume</Txt>
    </Svg>
  );
}

/* 6. Two bounds for the covolume exponent c of one family. Schematic. */
export function TwoBoundsDiagram() {
  const Y = 96; const XL = 118; const XU = 282;
  return (
    <Svg
      w={400} h={190}
      title="Two bounds for one quantity"
      desc="A horizontal axis for the logarithm of the absolute value of the Gram determinant of the family y, taken at the conjugate where it is largest. A mark on the left is the lower bound from Theorem C: d_T times (h_main minus 3 loss), minus 2 delta. A mark on the right is the upper bound from Theorem A and Hadamard's inequality: n times (h_main minus m rem plus loss). The lower bound is at most the upper bound. The positions are schematic."
    >
      <ArrowDefs id="hp-arr-two" color={INK} />
      <line x1={14} y1={Y} x2={386} y2={Y} stroke={RULE} strokeWidth="1.2" markerEnd="url(#hp-arr-two)" />
      <line x1={XL} y1={Y} x2={XU} y2={Y} stroke={ACCENT} strokeWidth="3" />
      <line x1={XL} y1={Y - 12} x2={XL} y2={Y + 12} stroke={INK} strokeWidth="1.6" />
      <line x1={XU} y1={Y - 12} x2={XU} y2={Y + 12} stroke={INK} strokeWidth="1.6" />
      <Txt x={XL} y={28} anchor="middle" fill={INK} size={11}>from below: Theorem C</Txt>
      <Txt x={XL} y={44} anchor="middle" size={10}>{'d_{T}·(h_{main} − 3·loss) − 2δ'}</Txt>
      <line x1={XL} y1={50} x2={XL} y2={Y - 15} stroke={FAINT} strokeWidth="1" strokeDasharray="3 3" />
      <Txt x={XU} y={150} anchor="middle" fill={INK} size={11}>from above: Theorem A, Hadamard</Txt>
      <Txt x={XU} y={166} anchor="middle" size={10}>{'n·(h_{main} − m·rem + loss)'}</Txt>
      <line x1={XU} y1={Y + 15} x2={XU} y2={138} stroke={FAINT} strokeWidth="1" strokeDasharray="3 3" />
      <Txt x={(XL + XU) / 2} y={Y - 8} anchor="middle" size={10} fill={ACCENT}>largest log |Gram det| of y</Txt>
      <Txt x={200} y={186} anchor="middle" size={10} italic>schematic: positions are not computed</Txt>
    </Svg>
  );
}

/* 7. The box of the non-vanishing input and the point rho. */
export function BoxDiagram() {
  const XB = 150; const YC = 104; const HH = 62; const XR = 250;
  return (
    <Svg
      w={380} h={212}
      title="The box in which the twisted L-functions have no zero"
      desc="The complex plane with the vertical lines Re s = 1/2 and Re s = beta, beta larger than 1/2. A box extends to the right of Re s = beta, between the heights minus the imaginary part of rho and plus the imaginary part of rho. It is labelled: no zero of L(s, psi chi_d) here, for the chosen prime d. The point rho lies on its upper edge. The real axis inside the box is marked: residues are non-negative here."
    >
      <line x1={8} y1={YC} x2={372} y2={YC} stroke={RULE} strokeWidth="1" />
      <line x1={66} y1={10} x2={66} y2={186} stroke={RULE} strokeWidth="1" strokeDasharray="2 4" />
      <rect x={XB} y={YC - HH} width={372 - XB} height={2 * HH} fill={TINT} stroke="none" />
      <path d={`M372 ${YC - HH} H${XB} V${YC + HH} H372`} fill="none" stroke={INK} strokeWidth="1.2" />
      <line x1={XB} y1={10} x2={XB} y2={186} stroke={ACCENT} strokeWidth="1.4" />
      <line x1={XB} y1={YC} x2={372} y2={YC} stroke={BLUE} strokeWidth="3" />
      <circle cx={XR} cy={YC - HH} r="4" fill={ACCENT} />
      <Txt x={XR + 8} y={YC - HH - 7} fill={INK} size={12}>ρ</Txt>
      <Txt x={XB + 10} y={YC - 30} size={10} fill={INK}>{'no zero of L(s, ψχ_{d}) in this box'}</Txt>
      <Txt x={XB + 10} y={YC - 16} size={10}>(for the prime d chosen for ρ)</Txt>
      <Txt x={XB + 10} y={YC + 18} size={10} fill={BLUE}>real points: residues ≥ 0</Txt>
      <Txt x={366} y={YC - HH - 7} anchor="end" size={10}>Im s = |Im ρ|</Txt>
      <Txt x={366} y={YC + HH + 14} anchor="end" size={10}>Im s = −|Im ρ|</Txt>
      <Txt x={66} y={202} anchor="middle" size={10}>Re s = 1/2</Txt>
      <Txt x={XB} y={202} anchor="middle" size={10} fill={ACCENT}>Re s = β</Txt>
    </Svg>
  );
}

/* 8. Lines of Lean by folder of src/New (figures of the reader's edition). */
export const NEW_FOLDERS = [
  { folder: 'Reduction', lines: 6256, files: 20, role: 'reduction', note: 'with Statements, Main, New/Main' },
  { folder: 'Derivatives', lines: 12391, files: 23, role: 'A, C', note: '' },
  { folder: 'UpperBound', lines: 35318, files: 55, role: 'A', note: '' },
  { folder: 'Spanning', lines: 59251, files: 91, role: 'B', note: '' },
  { folder: 'Determinant', lines: 21707, files: 33, role: 'C', note: '' },
  { folder: 'OneLift', lines: 17323, files: 24, role: 'C', note: '' },
  { folder: 'Congruences', lines: 34811, files: 53, role: 'C', note: '' },
  { folder: 'Appendix', lines: 4979, files: 9, role: 'B, C', note: '' },
];
export function FolderBarsDiagram() {
  const L = 104; const R = 330; const ROW = 21; const TOP = 10;
  const max = Math.max(...NEW_FOLDERS.map((f) => f.lines));
  const fmt = (n) => n.toLocaleString('en-US');
  return (
    <Svg
      w={400} h={TOP + ROW * NEW_FOLDERS.length + 22}
      title="Lines of Lean in the folders of the argument"
      desc={`Horizontal bars, one for each folder of src/New of grh-lean, with the number of lines and the theorem it serves: ${NEW_FOLDERS.map((f) => `${f.folder} ${fmt(f.lines)} lines (${f.role})`).join('; ')}.`}
    >
      {NEW_FOLDERS.map((f, i) => {
        const yy = TOP + i * ROW;
        const w = (f.lines / max) * (R - L);
        return (
          <g key={f.folder}>
            <Txt x={L - 8} y={yy + 13} anchor="end" size={10.5} fill={INK}>{f.folder}</Txt>
            <rect x={L} y={yy + 3} width={w} height={13} fill={f.role === 'reduction' ? ACCENT : SOFT} />
            <Txt x={L + w + 6} y={yy + 13} size={10}>{fmt(f.lines)} · {f.role}</Txt>
          </g>
        );
      })}
      <Txt x={L} y={TOP + ROW * NEW_FOLDERS.length + 15} size={10} italic>lines of Lean, comments and blank lines included</Txt>
    </Svg>
  );
}

/* 9. The share of the argument re-proved in the package TwinLadder, to scale. */
export function ShareOfArgumentDiagram() {
  const L = 14; const R = 386; const TOTAL = 191998; const PART = 816;
  const w = ((R - L) * PART) / TOTAL;
  return (
    <Svg
      w={400} h={104}
      title="The part of the argument re-proved by this project"
      desc="A bar stands for the 191,998 lines of the folder src/New of grh-lean. A sliver at its left end, drawn to scale, stands for the 816 lines whose statements this project re-proved and machine-checked: 0.42 percent. The rest is imported."
    >
      <rect x={L} y={40} width={R - L} height={26} fill={TINT} stroke={RULE} strokeWidth="1" />
      <rect x={L} y={40} width={Math.max(w, 1.4)} height={26} fill={ACCENT} />
      <path d={`M${L + 1} 38 V24 H30`} fill="none" stroke={ACCENT} strokeWidth="1" />
      <Txt x={34} y={28} size={10} fill={INK}>816 lines re-proved and machine-checked (0.42%)</Txt>
      <Txt x={(L + R) / 2} y={57} anchor="middle" size={10} fill={INK}>imported: Theorems A, B, C and their proofs</Txt>
      <Txt x={(L + R) / 2} y={84} anchor="middle" size={10}>src/New of grh-lean: 191,998 lines</Txt>
      <Txt x={(L + R) / 2} y={98} anchor="middle" size={10} italic>drawn to scale</Txt>
    </Svg>
  );
}
