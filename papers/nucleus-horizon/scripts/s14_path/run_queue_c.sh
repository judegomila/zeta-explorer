#!/bin/bash
# Queue C: waits for the S1 grids, analyses them, then runs the further windows for the maxima count with three processes.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
while pgrep -f run_s1.sh > /dev/null; do sleep 5; done
./run_maxima.sh 3
$PY s1_analyse.py > ../../data/s14_path/rev1129/s1_table.txt 2>&1
$PY maxima_analyse.py > ../../data/s14_path/rev1129/maxima_table.txt 2>&1
echo queue_c_done > ../../data/s14_path/rev1129/queue_c_done
