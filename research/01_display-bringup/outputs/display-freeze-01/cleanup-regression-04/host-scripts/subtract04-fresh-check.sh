#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" != <UUID> ]
[ -s /root/tbx505x-cleanup-b1-04/state/reboot-authorized-once.flag ]
sh /root/tbx505x-cleanup-bisect-03/tools/baseline-check.sh
