#!/bin/bash
# Order of the SYK and control runs of Section 17.7 (exact diagonalisation on one graphics processor; cupy).
# Each line was one job of at most 29 minutes, 32 GB memory cap, 8 cores; a job was started only when the
# processor was idle and below 80 C. Interpreter from $PYTHON (default python). Output: out/*.npy (raw spectra, not stored).
# Recorded: the runs for N = 30, 32 and the Gaussian controls. The first two jobs (N = 20 to 28; 2000, 1500, 1000,
# 600 and 220 realisations) were started by hand and their seeds were not recorded.
PY=${PYTHON:-python}; mkdir -p out
$PY syk_ed.py 30 60 30 out/syk30a.npy
$PY syk_ed.py 30 60 31 out/syk30b.npy
$PY syk_ed.py 32 8 32 out/syk32a.npy
$PY syk_ed.py 32 8 33 out/syk32b.npy
$PY rmt_control.py 2 1024 600 1 out/gue1024.npy
$PY rmt_control.py 1 4096 150 2 out/goe4096.npy
$PY rmt_control.py 2 16384 10 3 out/gue16384.npy
$PY rmt_control.py 1 32768 4 4 out/goe32768.npy
# then, for each spectrum file (the two halves of N = 30 and of N = 32 concatenated first):
#   $PY syk_stats.py syk30 2 out/syk30.npy ../../data/sec_n_hawking/syk30_stats.json
