#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
sh /root/tbx505x-cleanup-counter-09/tools/support-companions.sh
