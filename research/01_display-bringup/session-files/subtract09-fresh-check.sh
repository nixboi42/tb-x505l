#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" != <UUID> ]
[ -s /root/tbx505x-cleanup-counter-09/state/reboot-authorized-once.flag ]
sh /root/tbx505x-cleanup-c2-07/tools/baseline-check.sh
