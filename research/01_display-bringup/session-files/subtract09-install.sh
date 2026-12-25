#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-counter-09
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-counter-09.tar.gz | cut -d' ' -f1)" = 81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1 ]
[ "$(sha256sum /home/user/cleanup-counter-09-tools.tar.gz | cut -d' ' -f1)" = 6bd0934525c4cbb2357f29c06df5548c858e9774e369495a90b093fb69260a2b ]
tar -xzf /home/user/cleanup-counter-09.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-counter-09-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
