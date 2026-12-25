#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-c1-06
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-c1-06.tar.gz | cut -d' ' -f1)" = 736f4e8f2599cbcae7ef4f67df37f66bc84210820abfc02ee49aeea8ef58a98e ]
[ "$(sha256sum /home/user/cleanup-c1-06-tools.tar.gz | cut -d' ' -f1)" = fdbf17bf263bf2a58839dbc9d31f3c4e4d83039053dac20ede51ea189bd1fe64 ]
tar -xzf /home/user/cleanup-c1-06.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-c1-06-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
