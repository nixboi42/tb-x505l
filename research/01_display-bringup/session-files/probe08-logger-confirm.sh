#!/bin/sh
set -eu
STATE=/root/tbx505x-display-probe-08-native-07/state/native-stage-b-07
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ ! -e "$STATE/logger-confirmed.flag" ]
# Host invokes this only after seeing the separate pre-probe marker locally.
set -C
date -Iseconds > "$STATE/logger-confirmed.flag"
sync
