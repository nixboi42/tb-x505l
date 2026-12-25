#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04/source
fresh=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05/source
for f in arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts drivers/gpu/drm/msm/Kconfig drivers/gpu/drm/msm/Makefile drivers/gpu/drm/msm/dsi/phy/dsi_phy.c drivers/gpu/drm/msm/dsi/phy/dsi_phy.h drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/soc/qcom/ubwc_config.c; do
    cmp "$old/$f" "$fresh/$f"
    printf 'UNCHANGED %s\n' "$f"
done
test "$(git -C "$fresh" diff --binary | sha256sum | cut -d' ' -f1)" = 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880
grep -n -E 'tbx05_link_clk_disable|opp_drop_retained|of_machine_is_compatible|packet_result' "$fresh/drivers/gpu/drm/msm/dsi/dsi_host.c"
printf 'PROBE05_FINAL_SOURCE_COMPARISON_PASS\n'
