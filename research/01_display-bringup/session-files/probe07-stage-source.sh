#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/scanout-build-06
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-07
out=outputs/dsi-video-build-07
for f in msm_atomic.c msm_fbdev.c dsi/dsi_host.c disp/dpu1/dpu_encoder_phys_vid.c tbx_probe07.h tbx_probe07_video.h; do
    cp "$out/source-files/$f" "$fresh/source/drivers/gpu/drm/msm/$f"
done
git -C "$fresh/source" diff --check
git -C "$fresh/source" diff --binary > "$out/full-tracked.patch"
git -C "$fresh/source" status --short > "$out/source-status.txt"
python3 session-files/probe07-static-audit.py
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/msm/tbx_probe06.h drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/soc/qcom/ubwc_config.c arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts; do
    cmp "$old/source/$f" "$fresh/source/$f"
done
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = a1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474
printf 'PROBE07_STAGED_SOURCE_CHECK_PASS\n'
