#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05
fresh=/home/user/tbx505x/session-2026-09-27/scanout-build-06
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
out=outputs/scanout-build-06
for f in msm_atomic.c msm_fbdev.c msm_mdss.c tbx_probe06.h dsi/dsi.h dsi/dsi_host.c disp/dpu1/dpu_plane.c disp/dpu1/dpu_crtc.c disp/dpu1/dpu_encoder_phys_vid.c disp/dpu1/dpu_hw_interrupts.c disp/dpu1/dpu_kms.c; do cp "$out/source-files/$f" "$fresh/source/drivers/gpu/drm/msm/$f"; done
git -C "$fresh/source" diff --check
git -C "$fresh/source" diff --binary > "$out/disposable-full.patch"
git -C "$fresh/source" status --short > "$out/disposable-status.txt"
for f in drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/soc/qcom/ubwc_config.c arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts; do cmp "$old/source/$f" "$fresh/source/$f"; done
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= modules_prepare
mkdir -p "$fresh/objects-probe06"
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= M="$fresh/source/drivers/gpu/drm/msm" MO="$fresh/objects-probe06" -j4 modules
sha256sum "$fresh/objects-probe06/msm.ko"
printf 'PROBE06_MODULE_BUILD_PASS\n'
