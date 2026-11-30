#!/bin/bash
# Test S2, second stage: line Re s = 0.90 (displacement above 0.40), step 0.2, blocks given as lo-hi; one process per call.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
for b in "$@"; do
  lo=${b%-*}; hi=${b#*-}
  $PY s2_dh_zeros.py $lo $hi 0.2 ../../data/s14_path/rev1129/s2/dh90_${lo}_${hi}.json 0.90 >> ../../data/s14_path/rev1129/logs_s2b.log 2>&1
done
