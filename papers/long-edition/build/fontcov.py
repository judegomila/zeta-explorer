#!/usr/bin/env python3
"""Coverage (set of code points) of the fonts of the long edition, read with fc-query. Writes build/fontcov.json."""
import subprocess, json, os
T = subprocess.run(["kpsewhich", "-var-value", "TEXMFDIST"], capture_output=True, text=True).stdout.strip() + "/fonts/"
FONTS = {"text": "opentype/public/lm/lmroman10-regular.otf",
         "math": "opentype/public/newcomputermodern/NewCMMath-Regular.otf",
         "stix": "opentype/public/stix2-otf/STIXTwoMath-Regular.otf",
         "mono": "truetype/public/juliamono/JuliaMono-Regular.ttf"}
out = {}
for k, f in FONTS.items():
    r = subprocess.run(["fc-query", "--format", "%{charset}\n", T + f], capture_output=True, text=True).stdout.split("\n")[0]
    s = []
    for x in r.split():
        a, _, b = x.partition("-"); s.append([int(a, 16), int(b or a, 16)])
    assert s, f
    out[k] = s
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontcov.json"), "w"))
print({k: sum(b - a + 1 for a, b in v) for k, v in out.items()})
