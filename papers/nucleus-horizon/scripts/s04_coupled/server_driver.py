#!/usr/bin/env python
"""Runs cs_widths.py over (a, window) jobs in parallel. usage: server_driver.py ncores"""
import sys, subprocess, os
from concurrent.futures import ThreadPoolExecutor
nc = int(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__))
jobs = []
for a in [0.25, 0.5, 1.0]:
    for T0, L in [(1e8, 1000), (1e9, 900), (1e10, 800)]:
        jobs.append((a, T0, T0+L, 0.04))
jobs.sort(key=lambda j: j[1])
def run(j):
    a, T0, T1, h = j
    out = os.path.join(here, '..', '..', 'data', 's04_coupled', 'widths_a%g_T%g.json' % (a, T0))
    if os.path.exists(out): return
    r = subprocess.run([sys.executable, os.path.join(here, 'cs_widths.py'), str(a), repr(T0), repr(T1), str(h), out], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-300:], flush=True)
with ThreadPoolExecutor(nc) as ex: list(ex.map(run, jobs))
print('ALLDONE', flush=True)
