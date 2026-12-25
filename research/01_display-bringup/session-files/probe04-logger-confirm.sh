#!/bin/sh
set -eu
STATE=/root/tbx505x-display-probe-04-native-03/state/native-stage-b-03
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ ! -e "$STATE/logger-confirmed.flag" ]
printf '<6>TBX505X_STAGE_B_03_PROBE04_PRE_PROBE_MARKER\n' > /dev/kmsg
set -C
date -Iseconds > "$STATE/logger-confirmed.flag"
sync
