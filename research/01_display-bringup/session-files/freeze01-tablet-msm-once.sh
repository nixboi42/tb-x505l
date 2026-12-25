#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
guard_load
loaded ubwc_config || stop 'UBWC absent'; loaded panel_inx_ili9881c_800p || stop 'panel absent'
python3 "$ROOT/tools/package.py" > "$STATE/final-package-check.txt"
python3 "$ROOT/tools/abi.py" > "$STATE/final-abi-check.txt"
hash_is "$PKG/payload/modules/msm.ko" 03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a
set -C; date -Iseconds > "$STATE/msm-attempted.flag"; set +C
printf '<6>TBX505X_DISPLAY_CLEAN_MSM_INSERT_START run=%s\n' "$RUN_ID" > /dev/kmsg
event 'START ONE exact-path clean msm insmod'
if insmod "$PKG/payload/modules/msm.ko" > "$STATE/msm-insmod-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END ONE exact-path clean msm insmod rc=$rc"; printf '%s\n' "$rc" > "$STATE/msm-insmod.rc"
date -Iseconds > "$STATE/post-msm-time.txt"; cat /proc/modules > "$STATE/post-msm-modules.txt"; dmesg > "$STATE/post-msm-dmesg.txt"
ls -la /dev/dri /sys/class/drm > "$STATE/post-msm-drm-nodes.txt" 2>&1
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/name; do [ ! -r "$f" ] || timeout 3 cat "$f"; done > "$STATE/post-msm-drm-state.txt" 2>&1 || :
printf '<6>TBX505X_DISPLAY_CLEAN_ONE_ATTEMPT_CAPTURED run=%s rc=%s\n' "$RUN_ID" "$rc" > /dev/kmsg
event "CLEAN_ONE_ATTEMPT_COMPLETE rc=$rc"
exit "$rc"
