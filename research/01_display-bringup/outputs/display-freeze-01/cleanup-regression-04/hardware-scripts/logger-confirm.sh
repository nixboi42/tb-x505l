#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-b1-04
STATE=$ROOT/state
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf '<6>TBX505X_CLEANUP_B1_04_HOST_LOGGER_MARKER\n' > /dev/kmsg
date -Iseconds
