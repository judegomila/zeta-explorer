#!/usr/bin/env python3
"""Lines and declarations: our development against the grh-lean files it replaces.
Usage: python3 count.py [path-to-grh-lean/grh/src]"""
import re, sys, os
GRH = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('GRH_SRC', '../grh-lean/grh/src')
HERE = os.path.dirname(os.path.abspath(__file__))
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*(theorem|lemma|def|abbrev|structure|instance)\b')

def stats(path, lo=None, hi=None):
    lines = open(path, encoding='utf-8').read().split('\n')
    if lo is not None:
        lines = lines[lo-1:hi]
    total = len(lines); code = 0; decls = 0; incomment = False
    for l in lines:
        s = l.strip()
        if incomment:
            if '-/' in s: incomment = False
            continue
        if s.startswith('/-'):
            if '-/' not in s: incomment = True
            continue
        if not s or s.startswith('--'): continue
        code += 1
        if DECL.match(l): decls += 1
    return total, code, decls

def table(title, rows):
    print(title)
    T = C = D = 0
    for name, path, lo, hi in rows:
        t, c, d = stats(path, lo, hi)
        T += t; C += c; D += d
        rng = f' (lines {lo}-{hi})' if lo else ''
        print(f'  {name+rng:<62} {t:>5} lines {c:>5} code {d:>3} decls')
    print(f'  {"TOTAL":<62} {T:>5} lines {C:>5} code {D:>3} decls')
    return T, C, D

ours = [(f'TwinLadder/{f}', os.path.join(HERE, 'TwinLadder', f), None, None)
        for f in sorted(os.listdir(os.path.join(HERE, 'TwinLadder'))) if f.endswith('.lean') and f != 'Setup.lean']
a = table('OUR DEVELOPMENT', ours)
g = lambda rel, lo=None, hi=None: (rel, os.path.join(GRH, rel), lo, hi)
theirs = [g('New/Reduction/MainInequality.lean'), g('New/Reduction/OneSidedBound.lean'),
          g('New/Reduction/Zeros/Criterion.lean'), g('Lib/Analytic/Landau.lean'),
          g('New/Main.lean'), g('Main.lean'), g('Lib/Analytic/ZeroSymmetry.lean'),
          g('New/Reduction/PrimeSums.lean', 36, 185),
          g('New/Reduction/Zeros/PrimeError.lean', 81, 445),
          g('Lib/General/LinearAlgebra/GramDeterminant.lean', 95, 124),
          g('Lib/General/LinearAlgebra/MinorProducts.lean', 238, 294),
          g('New/Reduction/Lattices/TwistedLattice.lean', 311, 320)]
extra = os.environ.get('EXTRA', '')
for e in extra.split(';'):
    if e:
        parts = e.split(':')
        theirs.append(g(parts[0], int(parts[1]), int(parts[2])) if len(parts) == 3 else g(parts[0]))
b = table('GRH-LEAN FILES AND PARTS REPLACED', theirs)
