#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" != <UUID> ]
[ -s /root/tbx505x-cleanup-bisect-03/state/reboot-authorized-once.flag ]
sh /root/tbx505x-post-phy-subtract-02/tools/baseline-check.sh
