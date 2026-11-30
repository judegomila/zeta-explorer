#!/bin/bash
# Full clean build of work/twin (only our own build directory is removed), then all checks.
rm -rf /work/twin/.lake/build && echo "CLEAN: removed /work/twin/.lake/build"
exec bash /work/twin/check.sh
