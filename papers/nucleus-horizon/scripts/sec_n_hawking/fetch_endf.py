"""Fetch members of the ENDF/B-VIII.0 neutron sublibrary zip by HTTP range requests and keep only MF=2 (resonance parameters).
Usage: fetch_endf.py outdir tag1 tag2 ...   (tag e.g. Th_232)"""
import sys, io, zipfile, urllib.request, hashlib
URL = "https://www.nndc.bnl.gov/endf-b8.0/zips/ENDF-B-VIII.0_neutrons.zip"
class R(io.RawIOBase):
    def __init__(s, url):
        s.url = url; s.pos = 0
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "research-client/1.0"})
        s.size = int(urllib.request.urlopen(req, timeout=60).headers["Content-Length"])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s, off, wh=0):
        s.pos = off if wh == 0 else (s.pos + off if wh == 1 else s.size + off); return s.pos
    def readinto(s, b):
        d = s.read(len(b)); b[:len(d)] = d; return len(d)
    def read(s, n=-1):
        if n < 0: n = s.size - s.pos
        if n == 0 or s.pos >= s.size: return b""
        end = min(s.pos + n, s.size) - 1
        req = urllib.request.Request(s.url, headers={"Range": f"bytes={s.pos}-{end}", "User-Agent": "research-client/1.0"})
        d = urllib.request.urlopen(req, timeout=120).read(); s.pos += len(d); return d
z = zipfile.ZipFile(io.BufferedReader(R(URL), buffer_size=1 << 20))
out = sys.argv[1]
for tag in sys.argv[2:]:
    for n in [m for m in z.namelist() if m.endswith('_' + tag + '.endf')]:
        data = z.read(n); txt = data.decode('latin-1').splitlines(keepends=True)
        head = txt[:60]; mf2 = [l for l in txt if l[70:72] == ' 2']
        open(f"{out}/{n.split('/')[-1]}.mf2", 'w').writelines(mf2)
        open(f"{out}/{n.split('/')[-1]}.head", 'w').writelines(head)
        print(n, len(data), 'sha256', hashlib.sha256(data).hexdigest(), 'MF2 lines', len(mf2))
