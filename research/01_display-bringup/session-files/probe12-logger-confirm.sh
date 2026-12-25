#!/bin/sh
set -eu
STATE=/root/tbx505x-display-probe-12-stock-phy/state/native-probe12-stock-phy
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ ! -e "$STATE/logger-confirmed.flag" ]
# Host invokes this only after seeing the separate pre-probe marker locally.
set -C
date -Iseconds > "$STATE/logger-confirmed.flag"
sync
