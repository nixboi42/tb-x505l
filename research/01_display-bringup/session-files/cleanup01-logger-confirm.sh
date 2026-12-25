#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-regression-control-01
STATE=$ROOT/state
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf '<6>TBX505X_EXACT_PROBE12_CONTROL_HOST_LOGGER_MARKER\n' > /dev/kmsg
date -Iseconds
