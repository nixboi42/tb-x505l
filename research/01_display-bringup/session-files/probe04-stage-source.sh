#!/bin/bash
set -euo pipefail
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
fresh=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
out=outputs/instrumentation-build-04
test "$(git -C "$fresh/source" rev-parse HEAD)" = 57ea9b913b941efb86215f9997e13c8ad7172986
test "$(git -C "$base/source" diff --binary | sha256sum | cut -d' ' -f1)" = a63ca58696eed5542774d82122e4b650be630267b6f78e1e885f0cbe2730311e
sha256sum -c "$out/canonical-before.sha256"
cp "$out/source-files/dsi_host.c" "$fresh/source/drivers/gpu/drm/msm/dsi/"
cp "$out/source-files/tbx_probe04_trace.h" "$fresh/source/drivers/gpu/drm/msm/dsi/"
cp "$out/source-files/dsi_phy.h" "$out/source-files/dsi_phy_12nm.c" "$fresh/source/drivers/gpu/drm/msm/dsi/phy/"
git -C "$fresh/source" diff --check
git -C "$fresh/source" status --short > "$out/disposable-status.txt"
git -C "$fresh/source" diff --binary > "$out/disposable-full.patch"
for f in drivers/gpu/drm/msm/dsi/dsi_host.c drivers/gpu/drm/msm/dsi/phy/dsi_phy.h drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c; do
  diff -u --label "accepted/$f" --label "probe04/$f" "$base/source/$f" "$fresh/source/$f" || test "$?" = 1
done > "$out/instrumentation-only.patch"
diff -u --label /dev/null --label probe04/drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h /dev/null "$out/source-files/tbx_probe04_trace.h" >> "$out/instrumentation-only.patch" || test "$?" = 1
"$base/tooling/dwarves-build/pahole" -F btf -C kretprobe_holder "$base/evidence/live-btf-vmlinux" > "$out/live-btf-kretprobe_holder.txt" 2> "$out/live-btf-kretprobe_holder.warnings"
printf 'DISPOSABLE_TRACE_SOURCE_STAGED\n'
