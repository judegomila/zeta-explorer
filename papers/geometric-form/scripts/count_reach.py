"""count_reach.py -- which Lean declarations the slope formulation of 01-slopes.md touches.
Reads grh-lean as text only (nothing is built or run).
Usage: python3 -I count_reach.py /path/to/grh-lean/grh/src
A declaration runs from its docstring to the line before the next declaration (same rule as
geometric-v2/notes/scripts/count_lines.py)."""
import sys, re, os
SRC = sys.argv[1]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |nonrec )*(lemma|theorem|def|abbrev|instance|structure|class|inductive)\b\s*([^\s:({\[]*)')
def decls(path):
    L = open(path, encoding='utf-8').read().split('\n')
    starts = []
    for i, ln in enumerate(L):
        m = KW.match(ln)
        if m:
            s = i
            while s > 0 and (L[s-1].startswith('omit ') or L[s-1].startswith('@[')): s -= 1
            if s > 0 and L[s-1].rstrip().endswith('-/'):
                t = s - 1
                while t >= 0 and not L[t].startswith('/--'): t -= 1
                if t >= 0: s = t
            starts.append((s, i, m.group(2)))
    out = []
    for j, (s, i, name) in enumerate(starts):
        e = starts[j+1][0] if j + 1 < len(starts) else len(L)
        while e > i + 1 and (L[e-1].strip() == '' or L[e-1].startswith(('/-!', 'end ', 'section', 'namespace', 'variable', 'open '))):
            e -= 1
        body = '\n'.join(L[i:e])
        k = body.find(':=')
        sig = body if k < 0 else body[:k]
        out.append((name, e - s, sig, body))
    return out, len(L)

def walk(sub):
    for root, _, files in os.walk(os.path.join(SRC, sub)):
        for f in sorted(files):
            if f.endswith('.lean'): yield os.path.join(root, f)

tot_lines = {}; tot_decl = {}
for sub in ('New', 'Lib'):
    tl = td = 0
    for p in walk(sub):
        d, nl = decls(p); tl += nl; td += len(d)
    tot_lines[sub], tot_decl[sub] = tl, td
    print("src/%s: %d lines, %d declarations" % (sub, tl, td))
ALL = tot_lines['New'] + tot_lines['Lib']

print("\n== 1. the combination layer: files restated by Section 2-5 of 01-slopes.md")
LAYER = ['New/Reduction/Lattices/Colength.lean', 'New/Reduction/Lattices/Heights.lean',
         'New/Reduction/Lattices/TwistedLattice.lean', 'New/Reduction/IntegralTargetForms.lean',
         'New/Reduction/ShortAndEnough.lean', 'New/Reduction/MainInequality.lean',
         'New/Determinant/Twist/LongForms.lean']
s = sd = 0
for f in LAYER:
    d, nl = decls(os.path.join(SRC, f)); s += nl; sd += len(d)
    print("   %-48s %5d lines %4d declarations" % (f, nl, len(d)))
print("   total %d lines, %d declarations = %.2f%% of src/New, %.2f%% of src" % (s, sd, 100.0 * s / tot_lines['New'], 100.0 * s / ALL))

print("\n== 2. the declarations that Theorem 3.1-3.3 of 01-slopes.md prove in bundle language")
PICK = [('New/Reduction/Lattices/Heights.lean', ['nonneg_of_one', 'neg_le_of_norm_map_le']),
        ('New/Reduction/Lattices/TwistedLattice.lean', ['norm_det_mul_det_gram_le_one', 'exists_matrix_elim_mem_lattice',
              'norm_pow_mul_det_gram_le', 'heightLe_pow_mul_det_gram', 'covolumeLe_of_normSqAt_le', 'CovolumeLe.sumElim',
              'covolume_add_index_nonneg']),
        ('New/Determinant/Twist/LongForms.lean', ['mul_completion_cost_le', 'integral_forms_long']),
        ('New/Reduction/MainInequality.lean', ['star_inequality'])]
s2 = n2 = 0
for f, names in PICK:
    d, nl = decls(os.path.join(SRC, f))
    idx = {}
    for (nm, k, sig, body) in d: idx.setdefault(nm.split('.')[-1], k); idx.setdefault(nm, k)
    for nm in names:
        key = nm if nm in idx else nm.split('.')[-1]
        if key not in idx: print("   MISSING", f, nm); continue
        s2 += idx[key]; n2 += 1
        print("   %-48s %-40s %4d" % (f.replace('New/', ''), nm, idx[key]))
print("   total %d declarations, %d lines = %.3f%% of src/New" % (n2, s2, 100.0 * s2 / tot_lines['New']))

print("\n== 3. declarations of src/New whose STATEMENT uses the vocabulary of lattices and heights")
VOC = ['HeightLe', 'IndexLe', 'CovolumeLe', 'ColengthDvd', 'IsOntoUpToColength', 'GaugeLe', 'normSqAt', 'relLength', 'Carries']
cnt = {v: [0, 0] for v in VOC}; anyc = [0, 0]; byfolder = {}
for p in walk('New'):
    d, nl = decls(p)
    folder = os.path.relpath(p, os.path.join(SRC, 'New')).split(os.sep)[0]
    for (nm, k, sig, body) in d:
        hit = False
        for v in VOC:
            if re.search(r'\b' + v + r'\b', sig):
                cnt[v][0] += 1; cnt[v][1] += k; hit = True
        if hit:
            anyc[0] += 1; anyc[1] += k
            b = byfolder.setdefault(folder, [0, 0]); b[0] += 1; b[1] += k
for v in VOC: print("   %-22s %5d declarations %6d lines" % (v, cnt[v][0], cnt[v][1]))
print("   any of them            %5d declarations %6d lines = %.2f%% of src/New" % (anyc[0], anyc[1], 100.0 * anyc[1] / tot_lines['New']))
for f in sorted(byfolder): print("      %-14s %5d declarations %6d lines" % (f, byfolder[f][0], byfolder[f][1]))
