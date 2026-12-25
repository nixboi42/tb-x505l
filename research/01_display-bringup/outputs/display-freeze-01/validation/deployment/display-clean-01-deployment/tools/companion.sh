#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
guard_load
case ${1:-} in
ubwc) n=ubwc_config; f=ubwc_config.ko; h=25b2e8dc3de6b4745f44ead0373807d36b774a817426cee3cb1c6555e810f60c; grep -q CLEAN_ORDINARY_SUPPORT_PASS "$STATE/events.log" || stop support;;
panel) n=panel_inx_ili9881c_800p; f=panel-inx-ili9881c-800p.ko; h=ee1dbdc2e88243afc637e152707b4cb4ed00dae50b12b9f78b46c72928023e8e; loaded ubwc_config || stop 'UBWC absent';;
*) stop 'action must be ubwc or panel';;
esac
loaded "$n" && stop 'companion already loaded'
[ ! -e "$STATE/$n.attempted" ] || stop 'companion already attempted'
hash_is "$PKG/payload/modules/$f" "$h"
set -C; date -Iseconds > "$STATE/$n.attempted"; set +C
event "START exact-path insmod $f"
if insmod "$PKG/payload/modules/$f" > "$STATE/$n-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END exact-path insmod $f rc=$rc"; printf '%s\n' "$rc" > "$STATE/$n.rc"
cat /proc/modules > "$STATE/modules-after-$n.txt"; dmesg > "$STATE/dmesg-after-$n.txt"
loaded msm && stop 'MSM appeared during companion'; [ "$rc" = 0 ] || stop 'companion failure'; loaded "$n" || stop 'companion absent'
event "CLEAN_CUSTOM_${n}_PASS"
