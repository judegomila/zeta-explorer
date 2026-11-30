#!/bin/bash
# Serialises runs on the box: one run at a time. Usage: ./lockrun.sh <run.sh args>
HERE="$(cd "$(dirname "$0")" && pwd)"
BOX=${BOX:?set BOX to user@host of the build machine}
until ssh $BOX 'mkdir ~/rh-push/grh-build/work/twin/.runlock 2>/dev/null'; do sleep 5; done
trap "ssh $BOX 'rmdir ~/rh-push/grh-build/work/twin/.runlock'" EXIT
"$HERE/run.sh" "$@"
