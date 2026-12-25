#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05
fresh=/home/user/tbx505x/session-2026-09-27/scanout-build-06
out=outputs/scanout-build-06
test ! -e "$fresh"
test ! -e "$out"
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880
test "$(sha256sum "$old/objects-probe05/msm.ko" | cut -d' ' -f1)" = 4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$old/source" diff --binary > "$out/probe05-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe05-baseline.patch"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h; do cp "$old/source/$f" "$fresh/source/$f"; done
cp -a "$old/build" "$fresh/build"
for f in msm_atomic.c msm_fbdev.c msm_mdss.c dsi/dsi.h dsi/dsi_host.c disp/dpu1/dpu_plane.c disp/dpu1/dpu_crtc.c disp/dpu1/dpu_encoder_phys_vid.c disp/dpu1/dpu_hw_interrupts.c disp/dpu1/dpu_kms.c; do
  mkdir -p "$out/source-files/$(dirname "$f")"
  cp "$fresh/source/drivers/gpu/drm/msm/$f" "$out/source-files/$f"
done
git -C "$fresh/source" rev-parse HEAD
sha256sum "$old/objects-probe05/msm.ko" "$old/build/.config"
printf 'PROBE06_DISPOSABLE_READY\n'
