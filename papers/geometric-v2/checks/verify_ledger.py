# verify_ledger.py -- second, independent comparison of the ledger with the Lean files.
# It does not reuse the extraction of make_ledger.py: it transliterates each whole Lean file with
# the same table and checks that every ledger entry (with the page wraps undone and white space
# normalised) occurs in the transliterated file as a contiguous text beginning at the stated line.
# Usage: python3 -I verify_ledger.py /path/to/grh-lean/grh/src
import sys, re, io
sys.path.insert(0, '.')
from make_ledger import translit
SRC = sys.argv[1]
tex = io.open('../sections/A-ledger-entries.tex', encoding='ascii').read()
ents = re.findall(r'\\noindent\\textbf\{(.*?)\.\} \\rpath\{src/(.*?)\}, line (\d+);.*?\n\\begin\{verbatim\}\n(.*?)\n\\end\{verbatim\}', tex, flags=re.S)
norm = lambda t: re.sub(r'\s+', ' ', t).strip()
bad = 0
for lab, path, line, body in ents:
    body = re.sub(r' \\\n\s*', ' ', body)            # undo page wraps
    L = io.open(SRC + '/' + path, encoding='utf8').read().split('\n')
    tail = norm(translit('\n'.join(L[int(line) - 1:int(line) + 80])))
    ok = tail.startswith(norm(body))
    bad += (not ok)
    print(('OK   ' if ok else 'DIFF ') + lab + '  ' + path + ':' + line)
print('entries', len(ents), 'differences', bad)
