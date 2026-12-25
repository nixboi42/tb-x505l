#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ -d "$ROOT/package" ]
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
[ "$(sha256sum /home/user/display-clean-01-deployment.tar.gz | cut -d ' ' -f1)" = 3da41cd6d33a110a22c7e353f0467abff09f5e830c1f0cfada8d56e1fad5b4b0 ]
CONTROL=$ROOT/state/display-only-recheck-01-control
[ ! -e "$CONTROL" ]
mkdir "$CONTROL"
set -C
date -Iseconds > "$CONTROL/boot1-reboot-attempted"
cat /proc/sys/kernel/random/boot_id > "$CONTROL/boot1-previous-boot-id"
set +C
printf 'DISPLAY_RECHECK_ONE_REBOOT_START '; date -Iseconds; cat /proc/uptime
sync
reboot
