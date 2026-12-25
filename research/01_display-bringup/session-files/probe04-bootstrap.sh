#!/bin/bash
set -euo pipefail
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
fresh=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
out=outputs/instrumentation-build-04
test ! -e "$fresh"
test ! -e "$out"
mkdir "$fresh" "$out" "$out/source-files"
git -C "$base/source" diff --binary > "$out/baseline-source.patch"
git -C "$base/source" status --short > "$out/canonical-status-before.txt"
sha256sum "$base/source/drivers/gpu/drm/msm/dsi/dsi_host.c" "$base/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" > "$out/canonical-before.sha256"
git clone --shared --no-hardlinks "$base/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$fresh/source" apply "$PWD/$out/baseline-source.patch"
cp "$base/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" "$fresh/source/drivers/gpu/drm/msm/dsi/phy/"
cp "$base/source/drivers/gpu/drm/msm/dsi/dsi_host.c" "$out/source-files/dsi_host.c"
cp -a "$base/build/live-msm" "$fresh/build"
cp -a "$base/build/live-msm-objects" "$fresh/objects"
cp "$base/evidence/live-config" "$fresh/build/.config"
for t in clk_core clk_rcg2 clk_regmap clk_hw clk_rate_request; do
  "$base/tooling/dwarves-build/pahole" -F btf -C "$t" "$base/evidence/live-btf-vmlinux" > "$out/live-btf-$t.txt" 2> "$out/live-btf-$t.warnings"
done
sha256sum outputs/native-stage-b-02-evidence.tar.gz outputs/display-probe-03/payload/modules/msm.ko "$base/evidence/live-config" > "$out/input-identities.sha256"
printf 'DISPOSABLE_BUILD_READY=%s\n' "$fresh"
