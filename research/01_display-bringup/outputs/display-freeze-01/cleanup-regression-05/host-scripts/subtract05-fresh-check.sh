#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" != <UUID> ]
[ -s /root/tbx505x-cleanup-provider-05/state/reboot-authorized-once.flag ]
sh /root/tbx505x-cleanup-b1-04/tools/baseline-check.sh
