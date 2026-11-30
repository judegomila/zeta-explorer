#!/bin/bash
cat /proc/self/cgroup; ls /sys/fs/cgroup | tr "\n" " "; echo; cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/memory.peak /sys/fs/cgroup/cpu.max 2>&1; ulimit -s; df -h /checkers | tail -1
