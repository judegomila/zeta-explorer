#!/bin/bash
# Driver: starts the listed job scripts on the GPU server through a job wrapper, at most two units at a time, one GPU only.
# Before each launch: fewer than two of the units of this study active; the GPU at or below 82 C (waits up to 20 min, then
# skips the job); if none of the units of this study is active, the GPU must be idle (below 500 MiB), otherwise the launch
# is skipped.  Log: data/sec_o_syk_open/queue.log
# Environment (no default; the values of the original runs are not stored):
#   SYK_HOST    ssh destination of the GPU server
#   SYK_DIR     working directory on the server (holds the job scripts open_<job>.sh and the python scripts of this directory)
#   SYK_RUNNER  job wrapper on the server: "<runner> <unit name> <memory GB> <cores> -- <command>" starts the command as a
#               systemd user unit with those limits and prints the unit name
#   SYK_GPU     index of the GPU (default 0)
# Usage: queue.sh "<already running units, space separated>" job1 job2 ...   (job = name of $SYK_DIR/open_<job>.sh)
H="${SYK_HOST:?set SYK_HOST}"; DIR="${SYK_DIR:?set SYK_DIR}"; RUNNER="${SYK_RUNNER:?set SYK_RUNNER}"; G="${SYK_GPU:-0}"
LOG="$(dirname "$0")/../../data/sec_o_syk_open/queue.log"
r() { ssh -n -o BatchMode=yes -o ConnectTimeout=15 "$H" "export XDG_RUNTIME_DIR=/run/user/\$(id -u); $1"; }
UNITS="$1"; shift
nactive() { c=0; for u in $UNITS; do s=$(r "systemctl --user is-active $u"); [ "$s" = "active" ] || [ "$s" = "activating" ] && c=$((c+1)); done; echo $c; }
gpu() { r "nvidia-smi --query-gpu=temperature.gpu,memory.used --format=csv,noheader,nounits -i $G"; }
for job in "$@"; do
  while [ "$(nactive)" -ge 2 ]; do sleep 30; done
  q=$(gpu); t=${q%%,*}; m=${q##*, }
  k=0; while [ "${t:-99}" -ge 83 ] && [ $k -lt 20 ]; do sleep 60; q=$(gpu); t=${q%%,*}; m=${q##*, }; k=$((k+1)); done
  na=$(nactive)
  if [ "${t:-99}" -ge 83 ] || { [ "$na" -eq 0 ] && [ "${m:-99999}" -gt 500 ]; }; then echo "$(date) NOT starting $job (temp $t, mem $m, active $na)" >> "$LOG"; continue; fi
  u=$(r "cd $DIR && $RUNNER sykopen-$job 32 8 -- timeout 2600 ./open_$job.sh"); UNITS="$UNITS $u"
  echo "$(date) started $u (GPU before launch: $t C, $m MiB, own units active: $na)" >> "$LOG"; sleep 15
done
while [ "$(nactive)" -ge 1 ]; do sleep 30; done
echo "$(date) queue done: $UNITS" >> "$LOG"
