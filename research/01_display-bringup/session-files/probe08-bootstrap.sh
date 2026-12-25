#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/dsi-video-build-07
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-08
out=outputs/dsi-video-build-08
test ! -e "$fresh"
test ! -e "$out"
test "$(sha256sum "$old/objects-probe07/msm.ko" | cut -d' ' -f1)" = d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = 0a9de03c10af172f43f7a73dbb3fa132032214404fbd35dbae086a7a1d45ad3c
test "$(sha256sum outputs/native-stage-b-06-evidence.tar.gz | cut -d' ' -f1)" = ddd1859b726a73e38520f57aa9ea0f5368a1a8fabaabd1f913c3b59bfe171c23
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$old/source" diff --binary > "$out/probe07-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe07-baseline.patch"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/tbx_probe06.h drivers/gpu/drm/msm/tbx_probe07.h drivers/gpu/drm/msm/tbx_probe07_video.h; do
    cp "$old/source/$f" "$fresh/source/$f"
done
cp -a "$old/build" "$fresh/build"
for f in dsi/dsi_host.c tbx_probe07_video.h; do
    mkdir -p "$out/source-files/$(dirname "$f")"
    cp "$fresh/source/drivers/gpu/drm/msm/$f" "$out/source-files/$f"
done
git -C "$fresh/source" status --short > "$out/baseline-status.txt"
sha256sum "$old/objects-probe07/msm.ko" "$old/build/.config" outputs/native-stage-b-06-evidence.tar.gz > "$out/preserved-baseline.sha256"
printf 'PROBE08_DISPOSABLE_READY\n'
