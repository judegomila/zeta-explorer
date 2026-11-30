#!/bin/bash
# Test S2: scan of the line Re s = 0.87 for the Davenport-Heilbronn function in blocks; one process.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
for b in "$@"; do
  lo=${b%-*}; hi=${b#*-}
  $PY s2_dh_zeros.py $lo $hi 0.05 ../../data/s14_path/rev1129/s2/dh_${lo}_${hi}.json >> ../../data/s14_path/rev1129/logs_s2.log 2>&1
done
