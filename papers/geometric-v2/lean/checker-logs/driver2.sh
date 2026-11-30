#!/bin/bash
# Host side: runs the steps of one queue file one after another, each as one rhrun unit.
# Queue line: label|memGB|cores|cwd|command
export XDG_RUNTIME_DIR=/run/user/$(id -u)
q=$1; C=$HOME/rh-push/grh-build
while IFS="|" read -r label mem cores cwd cmd; do
  [ -z "$label" ] && continue
  [ -f $C/checkers/STOP ] && { echo "STOP file, leaving" ; exit 0; }
  u=$($HOME/rh-push/bin/rhrun $label $mem $cores -- podman run --rm --network none --security-opt no-new-privileges --cap-drop ALL --memory ${mem}g --memory-swap ${mem}g --cpus $cores -e LEAN_NUM_THREADS=$cores -v $C/work:/work:Z -v $C/checkers:/checkers:Z localhost/rh-lean-base bash /checkers/run1.sh "$label" "$cwd" "$cmd") || { echo "$(date -u +%FT%TZ) $label RHRUN-FAILED $u"; sleep 60; continue; }
  echo "$(date -u +%FT%TZ) $label UNIT $u"
  peak=""
  while s=$(systemctl --user is-active $u); [ "$s" = active ] || [ "$s" = activating ]; do
    p=$(systemctl --user show $u -p MemoryPeak --value 2>/dev/null); [ -n "$p" ] && [ "$p" != "[not set]" ] && peak=$p
    sleep 5
  done
  echo "$(date -u +%FT%TZ) $label DONE unit=$u systemd_MemoryPeak=$peak $(grep -E "^(EXIT|WALL_SECONDS|CGROUP_MEMORY_PEAK_BYTES)" $C/checkers/logs/$label.log | tr "\n" " ")"
  echo "UNIT $u systemd_MemoryPeak=$peak" >> $C/checkers/logs/$label.log
done < "$q"
echo "$(date -u +%FT%TZ) QUEUE-DONE $q"
