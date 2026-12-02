"""Parse the first resolved-resonance range of MF=2 MT=151 (LRF = 1, 2 or 3) from the .mf2 extracts -> CSV per nuclide.
Columns: E_eV, l, J, Gamma_n_eV, Gamma_gamma_eV (LRF 1/2: record ER, AJ, GT, GN, GG, GF; LRF 3: ER, AJ, GN, GG, GFA, GFB)."""
import sys, re, glob, os, json
def fl(s):
    s = s.strip()
    if not s: return 0.0
    m = re.match(r'^([+-]?\d*\.?\d+)([+-]\d+)$', s)
    return float(m.group(1) + 'e' + m.group(2)) if m else float(s)
def rec(line): return [line[i*11:(i+1)*11] for i in range(6)]
d = sys.argv[1]; meta = {}
for f in sorted(glob.glob(d + '/*.mf2')):
    L = [l for l in open(f) if l[72:75] == '151']; i = 2
    r = rec(L[i]); i += 1; EL, EH, LRU, LRF, NRO = fl(r[0]), fl(r[1]), int(r[2]), int(r[3]), int(r[4])
    assert LRU == 1 and LRF in (1, 2, 3) and NRO == 0, (f, LRU, LRF, NRO)
    r = rec(L[i]); i += 1; SPI, AP, NLS = fl(r[0]), fl(r[1]), int(r[4]); rows = []
    for _ in range(NLS):
        r = rec(L[i]); i += 1; ll, NRS = int(r[2]), int(r[5])
        for _ in range(NRS):
            v = [fl(x) for x in rec(L[i])]; i += 1
            rows.append((v[0], ll, v[1], v[2], v[3]) if LRF == 3 else (v[0], ll, v[1], v[3], v[4]))
    rows.sort(key=lambda t: (t[1], t[0])); name = os.path.basename(f).split('.')[0]
    with open(f"{d}/{name}.csv", 'w') as o:
        o.write(f"# {name} ENDF/B-VIII.0 MF2 MT151, resolved range {EL} to {EH} eV, LRF={LRF}, target spin {SPI}\nE_eV,l,J,Gamma_n_eV,Gamma_gamma_eV\n")
        for t in rows: o.write("%.6e,%d,%.1f,%.6e,%.6e\n" % t)
    ns = sum(1 for t in rows if t[1] == 0 and t[0] > 0)
    meta[name] = dict(EL=EL, EH=EH, LRF=LRF, SPI=SPI, n_rows=len(rows), n_swave_pos=ns, Js=sorted(set(t[2] for t in rows if t[1] == 0)))
    print(name, meta[name])
json.dump(meta, open(d + '/meta.json', 'w'), indent=1)
