#!/bin/bash
set -eu
src=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05/source
dst=/mnt/c/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/scanout-investigation-01/source-snapshot
cd "$src"
files=(drivers/gpu/drm/msm/msm_drv.c drivers/gpu/drm/msm/msm_fbdev.c drivers/gpu/drm/msm/msm_fb.c drivers/gpu/drm/msm/msm_gem.c drivers/gpu/drm/msm/msm_atomic.c drivers/gpu/drm/msm/msm_kms.h drivers/gpu/drm/msm/msm_mdss.c drivers/gpu/drm/msm/msm_gpu_devfreq.c drivers/gpu/drm/msm/dsi/dsi_host.c drivers/gpu/drm/msm/dsi/dsi_manager.c drivers/gpu/drm/msm/registers/display/dsi.xml drivers/gpu/drm/msm/registers/display/mdp5.xml drivers/gpu/drm/msm/disp/dpu1/catalog/dpu_1_14_msm8937.h drivers/gpu/drm/msm/disp/mdp5/mdp5_kms.c drivers/gpu/drm/msm/disp/mdp5/mdp5_cfg.c drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/video/fbdev/core/sysimgblt.c drivers/video/fbdev/core/sysmem.h drivers/video/fbdev/core/fb_imageblit.h drivers/video/fbdev/core/fbcon.c drivers/video/fbdev/core/bitblit.c include/linux/fb.h drivers/gpu/drm/drm_fb_helper.c drivers/gpu/drm/drm_client_modeset.c drivers/gpu/drm/drm_atomic_helper.c drivers/gpu/drm/drm_bridge.c drivers/gpu/drm/drm_panel.c drivers/devfreq/devfreq.c)
files+=(drivers/gpu/drm/msm/disp/dpu1/dpu_*.c drivers/gpu/drm/msm/disp/dpu1/dpu_*.h)
files+=(drivers/gpu/drm/bridge/panel.c drivers/gpu/drm/msm/dsi/dsi_cfg.c drivers/gpu/drm/msm/dsi/dsi_cfg.h drivers/gpu/drm/msm/msm_drv.h drivers/gpu/drm/msm/registers/display/mdp_common.xml drivers/gpu/drm/msm/adreno/a5xx_gpu.c drivers/gpu/drm/msm/adreno/adreno_device.c drivers/gpu/drm/msm/msm_gpu.c drivers/gpu/drm/msm/disp/dpu1/dpu_hw_catalog.c)
for f in "${files[@]}"; do
  if test -f "$f"; then mkdir -p "$dst/$(dirname "$f")"; cp --no-clobber "$f" "$dst/$f"; fi
done
git rev-parse HEAD
git diff --stat
git diff | sha256sum
find "$dst" -type f -print0 | sort -z | xargs -0 sha256sum
