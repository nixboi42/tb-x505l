#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
ROOT=/root/tbx505x-post-phy-subtract-02
[ ! -e "$ROOT" ]
mkdir "$ROOT" "$ROOT/state"
(set -C; date -Iseconds > "$ROOT/state/reboot-authorized-once.flag")
printf 'POST_PHY_SUBTRACT02_ONE_REBOOT '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
sync
reboot
