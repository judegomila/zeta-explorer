#!/usr/bin/env python
"""Tabulates Z(t) e^{pi t/4} and Z(-t) e^{pi t/4} on a real grid (mod-5 family, see cslib.py).
usage: cs_pencil_grid.py T delta nproc outprefix"""
import sys, math, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def chunk(args):
    i0, i1, d = args
    from cslib import Zc, arb, PI
    out = np.empty((i1-i0, 2))
    for k, i in enumerate(range(i0, i1)):
        t = i*d; f = (PI*arb(t)/4).exp()
        out[k, 0] = float((Zc(t)*f).real); out[k, 1] = float((Zc(-t)*f).real)
    return out
if __name__ == '__main__':
    T = float(sys.argv[1]); d = float(sys.argv[2]); nproc = int(sys.argv[3]); outp = sys.argv[4]
    n = int(round(T/d)) + 1; cs = 2000
    jobs = [(i, min(i+cs, n), d) for i in range(0, n, cs)]
    with Pool(nproc) as p: parts = p.map(chunk, jobs, chunksize=1)
    arr = np.vstack(parts); np.save(outp + '.npy', arr)
    print('done', arr.shape, flush=True)
