#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ ! -e /root/tbx505x-cleanup-c2-07/state/msm-attempted.flag ]
cat /proc/sys/kernel/random/boot_id
wc -c /home/user/cleanup-c2-07.tar.gz /home/user/cleanup-c2-07-tools.tar.gz
sha256sum /home/user/cleanup-c2-07.tar.gz /home/user/cleanup-c2-07-tools.tar.gz
