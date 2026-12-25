#!/bin/sh
set -eu
STATE=/root/tbx505x-display-probe-05-native-04-v2/state/native-stage-b-04
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ ! -e "$STATE/logger-confirmed.flag" ]
printf '<6>TBX505X_STAGE_B_04_PROBE05_PRE_PROBE_MARKER\n' > /dev/kmsg
set -C
date -Iseconds > "$STATE/logger-confirmed.flag"
sync
