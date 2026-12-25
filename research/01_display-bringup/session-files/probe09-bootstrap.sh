#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/dsi-video-build-08
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-09
out=outputs/dsi-video-build-09
test ! -e "$fresh"
test ! -e "$out"
test "$(sha256sum "$old/objects-probe08/msm.ko" | cut -d' ' -f1)" = 8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = 298e59289ac3df8081a1d4cf931fc36d76198067813299f5819ecf35be884ce3
test "$(sha256sum outputs/native-stage-b-07-evidence.tar.gz | cut -d' ' -f1)" = f941acf2164fe7d61882f94a378810539ab8390f24a617d76445696f81819eb7
test "$(sha256sum outputs/display-probe-08.tar.gz | cut -d' ' -f1)" = 47cc9c8cf811f68a5649f8d69d5dde1ca3a313304acbaa3f1122a142cb57d1bb
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$old/source" diff --binary > "$out/probe08-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe08-baseline.patch"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/tbx_probe06.h drivers/gpu/drm/msm/tbx_probe07.h drivers/gpu/drm/msm/tbx_probe07_video.h drivers/gpu/drm/msm/tbx_probe08.h; do
    cp "$old/source/$f" "$fresh/source/$f"
done
cp -a "$old/build" "$fresh/build"
for f in dsi/dsi_host.c tbx_probe07_video.h; do
    mkdir -p "$out/source-files/$(dirname "$f")"
    cp "$fresh/source/drivers/gpu/drm/msm/$f" "$out/source-files/$f"
done
git -C "$fresh/source" status --short > "$out/baseline-status.txt"
sha256sum "$old/objects-probe08/msm.ko" "$old/build/.config" outputs/native-stage-b-07-evidence.tar.gz outputs/display-probe-08.tar.gz > "$out/preserved-baseline.sha256"
printf 'PROBE09_DISPOSABLE_READY; NO_TABLET_ACCESS\n'
