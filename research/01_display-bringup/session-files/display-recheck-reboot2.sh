#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
CONTROL=$ROOT/state/display-only-recheck-01-control
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ -s "$ROOT/state/display-only-recheck-01-boot1/user-authorized-restore40-result.json" ]
[ ! -e "$CONTROL/boot2-reboot-attempted" ]
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
set -C
date -Iseconds > "$CONTROL/boot2-reboot-attempted"
cat /proc/sys/kernel/random/boot_id > "$CONTROL/boot2-previous-boot-id"
set +C
printf 'USER_AUTHORIZED_ADDITIONAL_REBOOT_START '; date -Iseconds; cat /proc/uptime
sync
reboot
