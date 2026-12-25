#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/dsi-video-build-09
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-10
out=outputs/dsi-video-build-10
test ! -e "$fresh"
test ! -e "$out"
test "$(sha256sum "$old/objects-probe09/msm.ko" | cut -d' ' -f1)" = ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = f896f39b9762d91913e1b52a3dd5dc7f3f0f105e8c18eb16353651fd92261d7b
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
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
printf 'PROBE10_DISPOSABLE_READY; NO_TABLET_ACCESS\n'
