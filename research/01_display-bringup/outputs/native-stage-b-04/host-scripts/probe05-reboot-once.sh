#!/bin/sh
set -eu
[ "$(id -u)" = 0 ]
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
date -Iseconds
printf 'PROBE05_CLEAN_REBOOT_ONE_REQUEST\n'
sync
reboot
