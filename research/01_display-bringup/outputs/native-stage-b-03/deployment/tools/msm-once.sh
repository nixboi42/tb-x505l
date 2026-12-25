#!/bin/sh
set -eu
. /root/tbx505x-display-probe-04-native-03/tools/common.sh
guard
loaded ubwc_config || stop 'UBWC absent'
loaded panel_inx_ili9881c_800p || stop 'panel absent'
python3 "$ROOT/tools/package.py" > "$STATE/final-package-check.txt"
python3 "$ROOT/tools/abi.py" > "$STATE/final-abi-check.txt"
sh "$ROOT/tools/capture.sh" "$STATE/final-pre-msm"
guard
loaded ubwc_config || stop 'UBWC disappeared'
loaded panel_inx_ili9881c_800p || stop 'panel disappeared'
python3 "$ROOT/tools/abi.py" >> "$STATE/final-abi-check.txt"
(set -C; date -Iseconds > "$STATE/msm-attempted.flag") || stop 'one-shot guard'
printf '<6>TBX505X_STAGE_B_03_PROBE04_MSM_INSERT_START\n' > /dev/kmsg
event "START ONE exact-path insmod $PKG/payload/modules/msm.ko"
if insmod "$PKG/payload/modules/msm.ko" > "$STATE/msm-insmod-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END ONE exact-path insmod msm rc=$rc"
printf '%s\n' "$rc" > "$STATE/msm-insmod.rc"
cat /proc/modules > "$STATE/modules-immediate-after-msm.txt"
dmesg > "$STATE/dmesg-immediate-after-msm.txt"
ls -la /dev/dri > "$STATE/dri-immediate-after-msm.txt" 2>&1 || :
sh "$ROOT/tools/capture.sh" "$STATE/immediate-post-msm"
sleep 3
sh "$ROOT/tools/capture.sh" "$STATE/post-msm-plus-3s"
printf '<6>TBX505X_STAGE_B_03_PROBE04_ONE_PROBE_CAPTURED_STOP\n' > /dev/kmsg
sync
event "ONE_PROBE_COMPLETE rc=$rc; STOP without retry unload reboot rollback"
exit "$rc"
