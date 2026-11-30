"""Parse MF=2 MT=151 (resolved range, LRF=3 Reich-Moore) of an ENDF-6 file -> CSV. Usage: parse_mf2.py file.endf out.csv"""
import sys, re, math
def fl(s):
    s = s.strip()
    if not s: return 0.0
    m = re.match(r'^([+-]?\d*\.?\d+)([+-]\d+)$', s)
    return float(m.group(1) + 'e' + m.group(2)) if m else float(s)
def rec(line): return [line[i*11:(i+1)*11] for i in range(6)]
lines = [l for l in open(sys.argv[1]) if l[66:70] == '9237' and l[70:72] == ' 2' and l[72:75] == '151']
i = 0
h = rec(lines[i]); i += 1               # ZA, AWR, 0,0,NIS,0
h = rec(lines[i]); i += 1               # ZAI, ABN, 0, LFW, NER, 0
NER = int(h[4]); print("NER", NER, file=sys.stderr)
r = rec(lines[i]); i += 1               # EL, EH, LRU, LRF, NRO, NAPS
EL, EH, LRU, LRF = fl(r[0]), fl(r[1]), int(r[2]), int(r[3])
print("range", EL, EH, "LRU", LRU, "LRF", LRF, "NRO", r[4], "NAPS", r[5], file=sys.stderr)
r = rec(lines[i]); i += 1               # SPI, AP, LAD, 0, NLS, NLSC
SPI, AP, NLS = fl(r[0]), fl(r[1]), int(r[4])
print("SPI", SPI, "AP(1e-12cm)", AP, "NLS", NLS, file=sys.stderr)
rows = []
for _ in range(NLS):
    r = rec(lines[i]); i += 1           # AWRI, APL, L, 0, 6*NRS, NRS
    AWRI, APL, L, NRS = fl(r[0]), fl(r[1]), int(r[2]), int(r[5])
    print("L", L, "APL", APL, "NRS", NRS, "AWRI", AWRI, file=sys.stderr)
    for _ in range(NRS):
        r = [fl(x) for x in rec(lines[i])]; i += 1
        rows.append((r[0], L, r[1], r[2], r[3], r[4], r[5]))
print("next line (URR header):", lines[i][:66], file=sys.stderr)
print("remaining MF2 lines", len(lines) - i, file=sys.stderr)
for k in range(i, min(i + 12, len(lines))): print(lines[k][:66], file=sys.stderr)
rows.sort(key=lambda t: (t[1], t[0]))
with open(sys.argv[2], 'w') as f:
    f.write("# U-238 + n resolved resonance parameters (Reich-Moore, LRF=3), ENDF/B-VIII.0 MAT 9237 MF2 MT151\n")
    f.write("# Source: https://www.nndc.bnl.gov/endf-b8.0/zips/ENDF-B-VIII.0_neutrons.zip member ENDF-B-VIII.0_neutrons/n-092_U_238.endf\n")
    f.write("# sha256(n-092_U_238.endf)=2843e227f5cb23dc3294afe216442f42eecabfd90c2919dbf233b58da3107510 ; retrieved 2026-11-24\n")
    f.write("# Evaluation: IAEA consortium (CIELO), EVAL-DEC14 DIST-FEB18, Nucl. Data Sheets 148, 1 (2018); RRR from JRC-Geel/IRMM file 238U_H20-43 (Sirakov et al., JEFF-3.3 T2; Schillebeeckx et al. EPJ Web Conf. 146, 02011 (2017)), built on Derrien et al. ORNL/TM-2005/241\n")
    f.write(f"# Resolved range {EL} eV to {EH} eV; target spin I={SPI}; scattering radius AP={AP*10:.4f} fm; negative E = bound (external) levels\n")
    f.write("# gn0_eV_sqrt = Gamma_n / sqrt(|E|/1 eV) (s-wave reduced neutron width, eV); only meaningful for l=0\n")
    f.write("E_eV,l,J,Gamma_n_eV,Gamma_gamma_eV,Gamma_fA_eV,Gamma_fB_eV,gn0_eV\n")
    for E, L, J, gn, gg, fa, fb in rows:
        g0 = gn / math.sqrt(abs(E)) if L == 0 else float('nan')
        f.write(f"{E:.6e},{L},{J:.1f},{gn:.6e},{gg:.6e},{fa:.6e},{fb:.6e},{g0:.6e}\n")
print("wrote", len(rows), file=sys.stderr)
