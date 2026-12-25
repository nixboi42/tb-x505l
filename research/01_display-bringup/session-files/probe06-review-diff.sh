#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05/source
fresh=/home/user/tbx505x/session-2026-09-27/scanout-build-06/source
out=outputs/scanout-build-06
test ! -e "$out/checkpoint-full.patch"
cp "$out/disposable-full.patch" "$out/checkpoint-full.patch"
cp "$out/disposable-status.txt" "$out/checkpoint-status.txt"
for f in msm_atomic.c msm_fbdev.c msm_mdss.c tbx_probe06.h dsi/dsi.h dsi/dsi_host.c disp/dpu1/dpu_plane.c disp/dpu1/dpu_crtc.c disp/dpu1/dpu_encoder_phys_vid.c disp/dpu1/dpu_hw_interrupts.c disp/dpu1/dpu_kms.c; do
  if test -f "$old/drivers/gpu/drm/msm/$f"; then
    diff -u --label "a/$f" --label "b/$f" "$old/drivers/gpu/drm/msm/$f" "$fresh/drivers/gpu/drm/msm/$f" || test "$?" = 1
  else
    diff -u --label /dev/null --label "b/$f" /dev/null "$fresh/drivers/gpu/drm/msm/$f" || test "$?" = 1
  fi
done
