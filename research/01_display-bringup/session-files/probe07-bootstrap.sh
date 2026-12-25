#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/scanout-build-06
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-07
out=outputs/dsi-video-build-07
test ! -e "$fresh"
test ! -e "$out"
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = a1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474
test "$(sha256sum "$old/objects-probe06/msm.ko" | cut -d' ' -f1)" = 6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853
test "$(sha256sum outputs/native-stage-b-05-evidence-reviewed.tar.gz | cut -d' ' -f1)" = bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$old/source" diff --binary > "$out/probe06-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe06-baseline.patch"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/tbx_probe06.h; do
    cp "$old/source/$f" "$fresh/source/$f"
done
cp -a "$old/build" "$fresh/build"
for f in msm_atomic.c msm_fbdev.c dsi/dsi_host.c disp/dpu1/dpu_encoder_phys_vid.c; do
    mkdir -p "$out/source-files/$(dirname "$f")"
    cp "$fresh/source/drivers/gpu/drm/msm/$f" "$out/source-files/$f"
done
git -C "$fresh/source" status --short > "$out/baseline-status.txt"
sha256sum "$old/objects-probe06/msm.ko" "$old/build/.config" outputs/native-stage-b-05-evidence-reviewed.tar.gz > "$out/preserved-baseline.sha256"
printf 'PROBE07_DISPOSABLE_READY\n'
