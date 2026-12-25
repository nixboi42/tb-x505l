#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" != <UUID> ]
[ -s /root/tbx505x-post-phy-subtract-02/state/reboot-authorized-once.flag ]
sh /root/tbx505x-display-probe-12-stock-phy/tools/baseline.sh
