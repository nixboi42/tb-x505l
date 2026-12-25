#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
ROOT=/root/tbx505x-cleanup-b1-04
[ ! -e "$ROOT" ]
mkdir "$ROOT" "$ROOT/state"
(set -C; date -Iseconds > "$ROOT/state/reboot-authorized-once.flag")
printf 'CLEANUP_B1_04_ONE_REBOOT '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
sync
reboot
