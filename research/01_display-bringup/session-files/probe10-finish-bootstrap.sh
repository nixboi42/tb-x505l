#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/dsi-video-build-09
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-10
out=outputs/dsi-video-build-10
test "$(git -C "$fresh/source" rev-parse HEAD)" = 57ea9b913b941efb86215f9997e13c8ad7172986
test -z "$(git -C "$fresh/source" status --porcelain)"
test ! -e "$fresh/build"
git -C "$old/source" diff --binary > "$out/probe09-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe09-baseline.patch"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/tbx_probe06.h drivers/gpu/drm/msm/tbx_probe07.h drivers/gpu/drm/msm/tbx_probe07_video.h drivers/gpu/drm/msm/tbx_probe08.h drivers/gpu/drm/msm/tbx_probe09.h; do
    cp "$old/source/$f" "$fresh/source/$f"
done
cp -a "$old/build" "$fresh/build"
for f in dsi/dsi_host.c tbx_probe07_video.h tbx_probe09.h; do
    mkdir -p "$out/source-files/$(dirname "$f")"
    cp "$fresh/source/drivers/gpu/drm/msm/$f" "$out/source-files/$f"
done
git -C "$fresh/source" status --short > "$out/baseline-status.txt"
printf 'PROBE10_SELF_CONTAINED_DISPOSABLE_READY; NO_TABLET_ACCESS\n'
