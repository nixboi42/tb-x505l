#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
STATE=$ROOT/state
PKROOT=/root/tbx505x-post-phy-subtract-02
PKG=$PKROOT/package
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ -s "$STATE/logger-confirmed.flag" ]
[ ! -e "$STATE/msm-attempted.flag" ]
! grep -Eq '^msm[[:space:]]' /proc/modules
grep -Eq '^ubwc_config[[:space:]]' /proc/modules
grep -Eq '^panel_inx_ili9881c_800p[[:space:]]' /proc/modules
[ "$(cat "$STATE/ubwc_config.rc")" = 0 ]
[ "$(cat "$STATE/panel-inx-ili9881c-800p.rc")" = 0 ]
[ -c /dev/dri/card0 ]
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
python3 "$PKROOT/tools/package.py" > "$STATE/final-package-check.txt"
python3 "$PKROOT/tools/abi.py" > "$STATE/final-abi-check.txt"
cat "$STATE/final-package-check.txt" "$STATE/final-abi-check.txt"
(set -C; date -Iseconds > "$STATE/msm-attempted.flag")
printf '<6>TBX505X_POST_PHY_SUBTRACT02_MSM_INSERT_START\n' > /dev/kmsg
{ printf 'MSM_START '; date -Iseconds; cat /proc/uptime; } | tee "$STATE/msm-start.txt"
if insmod "$PKG/payload/modules/msm.ko" > "$STATE/msm-insmod-output.txt" 2>&1; then rc=0; else rc=$?; fi
printf '%s\n' "$rc" > "$STATE/msm-insmod.rc"
{ printf 'MSM_END rc=%s ' "$rc"; date -Iseconds; cat /proc/uptime; } | tee "$STATE/msm-end.txt"
cat "$STATE/msm-insmod-output.txt"
cat /proc/modules | tee "$STATE/immediate-proc-modules.txt"
dmesg > "$STATE/immediate-dmesg.txt"
ls -la /dev/dri /sys/class/drm
cat /proc/fb
printf '<6>TBX505X_POST_PHY_SUBTRACT02_ONE_ATTEMPT_COMPLETE rc=%s\n' "$rc" > /dev/kmsg
exit "$rc"
