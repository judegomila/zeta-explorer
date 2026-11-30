#!/bin/bash
# Inside the container. Usage: run1.sh LABEL CWD "COMMAND STRING"
export HOME=/work/home
export PATH=/work/home/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/work/home/.elan/bin:$PATH
label=$1; cwd=$2; cmd=$3
out=/checkers/logs/$label.log
cd "$cwd" || exit 9
{ echo "LABEL $label"; echo "CWD $cwd"; echo "CMD $cmd"; echo "ENV LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-unset} stack=$(ulimit -s)"; echo "START $(date -u +%FT%TZ)"; echo "----- output"; } > "$out"
s=$(date +%s.%N)
setsid bash -c "$cmd" >> "$out" 2>&1 &
pid=$!
# watchdog: stop our own child if anonymous memory of this container passes 60 GiB
( while kill -0 $pid 2>/dev/null; do a=$(awk "/^anon /{print \$2}" /sys/fs/cgroup/memory.stat); if [ "${a:-0}" -gt 64424509440 ]; then echo "WATCHDOG anon=$a > 60GiB, stopping child" >> "$out"; kill -TERM -$pid; fi; sleep 5; done ) &
wait $pid; rc=$?
e=$(date +%s.%N)
{ echo "----- end"; echo "EXIT $rc"; echo "END $(date -u +%FT%TZ)"; echo "WALL_SECONDS $(echo "$e $s" | awk "{printf \"%.1f\", \$1-\$2}")"; echo "CGROUP_MEMORY_PEAK_BYTES $(cat /sys/fs/cgroup/memory.peak)"; awk "/^(anon|file) /{print \"CGROUP_FINAL_\" \$1, \$2}" /sys/fs/cgroup/memory.stat; echo "CPU_USAGE $(grep -E "usage_usec" /sys/fs/cgroup/cpu.stat)"; } >> "$out"
exit $rc
