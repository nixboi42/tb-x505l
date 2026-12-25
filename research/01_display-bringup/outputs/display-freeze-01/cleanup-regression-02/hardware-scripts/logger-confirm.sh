#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
STATE=$ROOT/state
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf '<6>TBX505X_POST_PHY_SUBTRACT02_HOST_LOGGER_MARKER\n' > /dev/kmsg
date -Iseconds
