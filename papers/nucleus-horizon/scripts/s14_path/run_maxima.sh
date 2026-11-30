#!/bin/bash
# Further windows for the count of maxima of tau_a per zero (revision of 29 November 2026): t0 = 2e12 and 2.9e12 (both below the verified height 3e12).
# usage: run_maxima.sh NPROC ; set PYTHON to the interpreter (default: python).
cd "$(dirname "$0")"
PY=${PYTHON:-python}
mkdir -p ../../data/s14_path/rev1129/maxima ../../data/s14_path/rev1129/logs
cat <<J | xargs -P ${1:-3} -L 1 bash -c '$0 tau_grid2.py $1 $2 $3 $4 ../../data/s14_path/rev1129/maxima/tau_a$3_t$1.npz > ../../data/s14_path/rev1129/logs/max_a$3_t$1.log 2>&1' $PY
2900000000000 400 1 0.1
2900000000000 420 0.5 0.1
2900000000000 20 0.03 0.006
2000000000000 16 0.02 0.004
2000000000000 400 1 0.1
2000000000000 420 0.5 0.1
2000000000000 200 0.25 0.05
2000000000000 24 0.04 0.008
J
echo done
