#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
fresh=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
out=outputs/clock-fix-build-05
cp "$out/source-files/dsi_host.c" "$fresh/source/drivers/gpu/drm/msm/dsi/dsi_host.c"
git -C "$fresh/source" diff --check
diff -u --label probe04/dsi_host.c --label probe05/dsi_host.c "$old/source/drivers/gpu/drm/msm/dsi/dsi_host.c" "$fresh/source/drivers/gpu/drm/msm/dsi/dsi_host.c" > "$out/probe05-only.patch" || test "$?" = 1
for f in drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/dsi/phy/dsi_phy.h drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c; do cmp "$old/source/$f" "$fresh/source/$f"; done
git -C "$fresh/source" diff --binary > "$out/disposable-full.patch"
git -C "$fresh/source" status --short > "$out/disposable-status.txt"
sha256sum "$out/probe05-only.patch" "$out/disposable-full.patch"
cat "$out/probe05-only.patch"
test -f "$out/STATIC_SAFETY_REVIEW.md"
grep -q 'PROBE05_STATIC_SOURCE_PASS' "$out/STATIC_SAFETY_REVIEW.md"
test ! -e "$fresh/objects-probe05"
cp "$base/evidence/live-config" "$fresh/build/.config"
"$fresh/source/scripts/config" --file "$fresh/build/.config" -e DRM_MSM_DSI_12NM_PHY
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= olddefconfig
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= modules_prepare
mkdir "$fresh/objects-probe05"
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= M="$fresh/source/drivers/gpu/drm/msm" MO="$fresh/objects-probe05" modules
sha256sum "$fresh/objects-probe05/msm.ko" > "$out/probe05-msm.sha256"
printf 'PROBE05_MODULE_BUILD_PASS\n'
