#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-c2-07
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-c2-07.tar.gz | cut -d' ' -f1)" = 1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4 ]
[ "$(sha256sum /home/user/cleanup-c2-07-tools.tar.gz | cut -d' ' -f1)" = 92b37b0c3a8cbfb29af5e097d71f3b02bb7bfeb29b9e3b5af4d02d08a228c0bf ]
tar -xzf /home/user/cleanup-c2-07.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-c2-07-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
