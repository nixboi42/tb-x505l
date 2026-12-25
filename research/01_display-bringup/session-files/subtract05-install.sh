#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-provider-05
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-provider-05.tar.gz | cut -d' ' -f1)" = 410f15ac6029e535cbda990a0401084291e0405c35a59bd3e3d3df6bec1809d7 ]
[ "$(sha256sum /home/user/cleanup-provider-05-tools.tar.gz | cut -d' ' -f1)" = 326e954355e34eb16b35f8c16c352258711c82a52af4e6595cafbce6922b330b ]
tar -xzf /home/user/cleanup-provider-05.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-provider-05-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
