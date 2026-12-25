#!/bin/sh
set -u
printf 'CAPTURE_START '; date -Iseconds
printf 'BOOT_ID '; cat /proc/sys/kernel/random/boot_id
printf 'UPTIME '; cat /proc/uptime
uname -a
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ] || exit 88
printf '\nDMESG_BEGIN\n'; dmesg; printf '\nDMESG_END\n'
printf '\nKERNEL_JOURNAL_BEGIN\n'; journalctl -k --no-pager -o short-monotonic; printf '\nKERNEL_JOURNAL_END\n'
printf '\nMODULES_BEGIN\n'; cat /proc/modules; printf '\nMODULES_END\n'
printf '\nDRM_TOPOLOGY_BEGIN\n'; ls -la /dev/dri /dev/dri/by-path /sys/class/drm; printf '\nDRM_TOPOLOGY_END\n'
printf '\nINPUT_TOPOLOGY_BEGIN\n'; ls -la /dev/input /dev/input/by-path /sys/class/input; cat /proc/bus/input/devices; printf '\nINPUT_TOPOLOGY_END\n'
printf '\nINTERRUPTS_BEGIN\n'; cat /proc/interrupts; printf '\nINTERRUPTS_END\n'
printf 'CAPTURE_END '; date -Iseconds
printf 'CURRENT_BOOT_PRESERVATION_PASS\n'
