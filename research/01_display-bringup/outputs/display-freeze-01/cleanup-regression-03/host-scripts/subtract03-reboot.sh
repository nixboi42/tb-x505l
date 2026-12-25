#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
ROOT=/root/tbx505x-cleanup-bisect-03
[ ! -e "$ROOT" ]
mkdir "$ROOT" "$ROOT/state"
(set -C; date -Iseconds > "$ROOT/state/reboot-authorized-once.flag")
printf 'CLEANUP_BISECT03_ONE_REBOOT '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
sync
reboot
