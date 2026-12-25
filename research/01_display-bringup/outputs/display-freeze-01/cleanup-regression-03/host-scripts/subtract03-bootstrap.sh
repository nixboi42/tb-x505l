#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-02
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-03
test ! -e "$fresh"
python3 session-files/subtract03-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
stage="$PWD/outputs/display-freeze-01/cleanup-regression-03/source-files"
cp "$stage/dsi_host.c" "$fresh/source/drivers/gpu/drm/msm/dsi/dsi_host.c"
for name in msm_atomic.c msm_fbdev.c msm_mdss.c; do cp "$stage/$name" "$fresh/source/drivers/gpu/drm/msm/$name"; done
for name in dpu_crtc.c dpu_encoder_phys_vid.c dpu_hw_interrupts.c dpu_kms.c dpu_plane.c; do cp "$stage/disp/dpu1/$name" "$fresh/source/drivers/gpu/drm/msm/disp/dpu1/$name"; done
python3 session-files/subtract03-audit.py after
printf 'BISECTION_SET_A_SOURCE_GATE_PASS\n'
