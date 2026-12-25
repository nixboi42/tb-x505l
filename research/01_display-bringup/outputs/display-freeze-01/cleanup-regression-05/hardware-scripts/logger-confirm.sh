#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-provider-05
STATE=$ROOT/state
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf '<6>TBX505X_CLEANUP_PROVIDER05_HOST_LOGGER_MARKER\n' > /dev/kmsg
date -Iseconds
