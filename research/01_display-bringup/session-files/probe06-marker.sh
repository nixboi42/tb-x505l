#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
printf '<6>TBX505X_STAGE_B_05_PROBE06_PRE_PROBE_MARKER\n' > /dev/kmsg
date -Iseconds
cat /proc/uptime
