#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05
fresh=/home/user/tbx505x/session-2026-09-27/scanout-build-06
out=outputs/scanout-build-06
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880
test "$(sha256sum "$old/objects-probe05/msm.ko" | cut -d' ' -f1)" = 4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24
test "$(sha256sum "$out/checkpoint-full.patch" | cut -d' ' -f1)" = cdcd46338950aeab5431aa7248e9a08832f3e7af2962ce37b5eb32f4bca1c60f
cmp "$out/checkpoint-status.txt" "$out/disposable-status.txt"
git -C "$fresh/source" diff --check
for f in msm_atomic.c msm_fbdev.c msm_mdss.c tbx_probe06.h dsi/dsi.h dsi/dsi_host.c disp/dpu1/dpu_plane.c disp/dpu1/dpu_crtc.c disp/dpu1/dpu_encoder_phys_vid.c disp/dpu1/dpu_hw_interrupts.c disp/dpu1/dpu_kms.c; do
  cmp "$out/source-files/$f" "$fresh/source/drivers/gpu/drm/msm/$f"
  sha256sum "$fresh/source/drivers/gpu/drm/msm/$f"
done > "$out/instrumented-source.sha256"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/soc/qcom/ubwc_config.c arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts; do cmp "$old/source/$f" "$fresh/source/$f"; done
{
  for f in msm_atomic.c msm_fbdev.c msm_mdss.c tbx_probe06.h dsi/dsi.h dsi/dsi_host.c disp/dpu1/dpu_plane.c disp/dpu1/dpu_crtc.c disp/dpu1/dpu_encoder_phys_vid.c disp/dpu1/dpu_hw_interrupts.c disp/dpu1/dpu_kms.c; do
    if test -f "$old/source/drivers/gpu/drm/msm/$f"; then
      diff -u --label "a/$f" --label "b/$f" "$old/source/drivers/gpu/drm/msm/$f" "$fresh/source/drivers/gpu/drm/msm/$f" || test "$?" = 1
    else
      diff -u --label /dev/null --label "b/$f" /dev/null "$fresh/source/drivers/gpu/drm/msm/$f" || test "$?" = 1
    fi
  done
} > "$out/probe06-only.patch"
sha256sum "$out/probe06-only.patch" "$out/disposable-full.patch" "$fresh/build/.config" "$fresh/build/Module.symvers" "$fresh/objects-probe06/msm.ko"
git -C "$fresh/source" rev-parse HEAD
clang-22 --version
ld.lld-22 --version
/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole --version
grep -E 'CONFIG_(CFI|MODVERSIONS|DEBUG_INFO_BTF|DRM_MSM_DSI_12NM_PHY)' "$fresh/build/.config"
printf 'PROBE06_SOURCE_CHECK_PASS\n'
