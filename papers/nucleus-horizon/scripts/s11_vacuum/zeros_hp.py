# first NZ zero ordinates at 45 digits (mpmath zetazero), split in 4 chunks
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('out/', 's11_vacuum/out'), ('', 's11_vacuum')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import sys
from mpmath import mp, zetazero
mp.dps = 45
k = int(sys.argv[1]); NZ = 440
out = open(_P(f"zeros_hp_{k}.txt"), "w")
for n in range(1 + k, NZ + 1, 4):
    g = zetazero(n).imag
    out.write(f"{n} {mp.nstr(g, 42)}\n"); out.flush()
