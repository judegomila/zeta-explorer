"""Fetch one member of a remote zip using HTTP range requests (no full download)."""
import sys, io, zipfile, urllib.request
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
names = [n for n in z.namelist() if "U_238" in n or "U-238" in n]
print("members:", names, file=sys.stderr)
out = sys.argv[1]
for n in names:
    info = z.getinfo(n)
    data = z.read(n)
    open(out + "/" + n.split("/")[-1], "wb").write(data)
    print(n, info.file_size, info.date_time, file=sys.stderr)
