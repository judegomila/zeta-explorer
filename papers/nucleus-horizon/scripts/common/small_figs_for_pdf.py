"""Copies of the PNG figures for a smaller PDF (used for the released PDF of version 5; see README.md).
Usage: small_figs_for_pdf.py <figs dir> <output dir>

Each PNG figure is written with a palette of at most 256 colours (maximum-coverage quantisation, no dithering)
and recompressed with zopfli. The pixel dimensions are not changed. A figure with at most 256 colours is
unchanged; for the others the largest change of a colour channel in any pixel is printed (0 to 255 scale).
An alpha channel is dropped; the script stops if it is not opaque everywhere. Files of other types are copied.
Needs pillow, numpy and zopfli. The files in the input directory are not changed."""
import io, os, shutil, sys
import numpy as np
from PIL import Image
from zopfli.png import optimize
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True); a0 = a1 = 0; worst = 0
for name in sorted(os.listdir(src)):
    p = os.path.join(src, name); q = os.path.join(dst, name)
    if not name.endswith('.png'):
        shutil.copyfile(p, q); continue
    im = Image.open(p)
    if not (np.asarray(im.convert('RGBA'))[..., 3] == 255).all(): raise SystemExit('alpha channel in use: ' + name)
    rgb = im.convert('RGB'); pal = rgb.quantize(256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)
    b = io.BytesIO(); pal.save(b, 'PNG', optimize=True); data = optimize(b.getvalue())
    back = Image.open(io.BytesIO(data)).convert('RGB')
    if back.size != rgb.size: raise SystemExit('size changed: ' + name)
    err = int(np.abs(np.asarray(back).astype(int) - np.asarray(rgb).astype(int)).max()); worst = max(worst, err)
    open(q, 'wb').write(data); a0 += os.path.getsize(p); a1 += len(data)
    print('%-44s %4dx%-4d %7d -> %7d bytes, largest channel change %d' % (name, rgb.width, rgb.height, os.path.getsize(p), len(data), err))
print('total %d -> %d bytes; largest channel change %d of 255' % (a0, a1, worst))
