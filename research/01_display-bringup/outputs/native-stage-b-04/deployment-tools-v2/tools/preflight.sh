#!/bin/sh
set -eu
. /root/tbx505x-display-probe-05-native-04-v2/tools/common.sh
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
sh "$ROOT/tools/baseline.sh"
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
modinfo "$PKG/payload/modules/msm.ko"
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
    path=$(modinfo -n "$dep")
    [ -f "$path" ]
    printf 'STOCK_SUPPORT %s %s\n' "$dep" "$path"
done
printf 'PROBE_05_SEMANTIC_PREFLIGHT_PASS\n'
