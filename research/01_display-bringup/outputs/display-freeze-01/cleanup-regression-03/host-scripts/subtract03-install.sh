#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-bisect-03
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-bisect-03.tar.gz | cut -d' ' -f1)" = 62a40e3812716d58b66a9dbd5bcde3117a868bf104d6c544ad4df4aa23421144 ]
[ "$(sha256sum /home/user/cleanup-bisect-03-tools.tar.gz | cut -d' ' -f1)" = bdebee09db8a40623db5caab7173e327f3598b825fcd156299043e70e721eb4c ]
tar -xzf /home/user/cleanup-bisect-03.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-bisect-03-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
