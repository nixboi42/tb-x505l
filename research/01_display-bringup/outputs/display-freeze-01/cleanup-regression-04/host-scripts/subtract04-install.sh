#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-b1-04
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-b1-04.tar.gz | cut -d' ' -f1)" = 994af390b2c59d098511218d07ef7cb17600c83336aa7bb06b3280c691913857 ]
[ "$(sha256sum /home/user/cleanup-b1-04-tools.tar.gz | cut -d' ' -f1)" = 2dcc78d05947a79e58733d584302f108218242b96c6ecee1f7dfaa2cf4f4aea8 ]
tar -xzf /home/user/cleanup-b1-04.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-b1-04-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
