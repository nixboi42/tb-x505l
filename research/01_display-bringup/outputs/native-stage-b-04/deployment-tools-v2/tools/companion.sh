#!/bin/sh
set -eu
. /root/tbx505x-display-probe-05-native-04-v2/tools/common.sh
guard
case ${1:-} in
ubwc)
    n=ubwc_config; f=ubwc_config.ko; h=397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953
    grep -q ORDINARY_SUPPORT_PASS "$STATE/events.log" || stop 'support incomplete';;
panel)
    n=panel_inx_ili9881c_800p; f=panel-inx-ili9881c-800p.ko; h=785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6
    loaded ubwc_config || stop 'UBWC absent'; [ "$(cat "$STATE/ubwc_config.rc")" = 0 ] || stop 'UBWC rc';;
*) stop 'action must be ubwc or panel';;
esac
loaded "$n" && stop 'companion already loaded'
[ ! -e "$STATE/$n.attempted" ] || stop 'companion already attempted'
hash_is "$PKG/payload/modules/$f" "$h"
(set -C; date -Iseconds > "$STATE/$n.attempted")
event "START exact-path insmod $f"
if insmod "$PKG/payload/modules/$f" > "$STATE/$n-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END exact-path insmod $f rc=$rc"
printf '%s\n' "$rc" > "$STATE/$n.rc"
sh "$ROOT/tools/capture.sh" "$STATE/post-$n"
loaded msm && stop 'MSM appeared during companion'
[ "$rc" = 0 ] || stop 'companion insertion failure; no retry'
loaded "$n" || stop 'companion absent despite rc0'
if dmesg | grep -Eq 'BUG:|Oops:|Kernel panic|Unable to handle kernel'; then stop 'fatal error'; fi
event "CUSTOM_$n"'_PASS'
