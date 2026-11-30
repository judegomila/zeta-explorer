#!/bin/bash
# Laptop side: sync sources to the box, run one build through rhrun, wait, print the log.
# Usage: ./run.sh [name] [lake targets...]
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
BOX=${BOX:?set BOX to user@host of the build machine}
NAME=${1:-twin}; shift || true
SCRIPT=build.sh
if [ "${1:-}" = "--check" ]; then SCRIPT=check.sh; shift; fi
if [ "${1:-}" = "--cleancheck" ]; then SCRIPT=cleancheck.sh; shift; fi
rsync -a --delete --exclude .lake --exclude .marker --exclude .runlock --exclude sub "$HERE"/ $BOX:rh-push/grh-build/work/twin/
ssh $BOX "export XDG_RUNTIME_DIR=/run/user/\$(id -u); cd ~/rh-push/grh-build; [ -f work/twin/.marker ] || touch work/twin/.marker; \
u=\$(~/rh-push/bin/rhrun $NAME 32 16 -- podman run --rm --network none --security-opt no-new-privileges --cap-drop ALL -v \$HOME/rh-push/grh-build/work:/work:Z localhost/rh-lean-base bash /work/twin/$SCRIPT $*); echo UNIT \$u; \
while [ \"\$(systemctl --user is-active \$u)\" = active ] || [ \"\$(systemctl --user is-active \$u)\" = activating ]; do sleep 3; done; cat ~/rh-push/logs/\$u.log"
