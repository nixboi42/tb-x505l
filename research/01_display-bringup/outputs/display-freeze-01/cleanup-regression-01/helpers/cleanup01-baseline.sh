#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-regression-control-01
STATE=$ROOT/state
PKROOT=/root/tbx505x-display-probe-12-stock-phy
[ -s "$STATE/reboot-authorized-once.flag" ]
[ ! -e "$STATE/expected-boot-id" ]
boot=$(cat /proc/sys/kernel/random/boot_id)
[ "$boot" != <UUID> ]
[ "$boot" != <UUID> ]
(set -C; printf '%s\n' "$boot" > "$STATE/expected-boot-id")
sh "$PKROOT/tools/baseline.sh" > "$STATE/baseline.txt" 2>&1
cat "$STATE/baseline.txt"
python3 "$PKROOT/tools/package.py" > "$STATE/package.txt"
python3 "$PKROOT/tools/abi.py" > "$STATE/abi.txt"
cat "$STATE/package.txt" "$STATE/abi.txt"
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
    [ -f "$(modinfo -n "$dep")" ]; done
date -Iseconds
(set -C; printf 'EXACT_PROBE12_CONTROL_FRESH_BASELINE_PACKAGE_ABI_PASS\n' > "$STATE/baseline-pass.flag")
cat "$STATE/baseline-pass.flag"
