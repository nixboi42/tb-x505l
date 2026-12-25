#!/bin/bash
set -euo pipefail
src=/home/user/tbx505x/session-2026-09-27/abi-repair-01/source
out=outputs/clock-rcg-investigation-01
mkdir -p "$out/source-snapshot"
files=(drivers/clk/clk.c drivers/clk/clk-fixed-factor.c drivers/clk/qcom/clk-rcg2.c drivers/clk/qcom/gcc-msm8917.c drivers/clk/qcom/clk-branch.c drivers/clk/qcom/clk-branch.h drivers/opp/core.c drivers/opp/of.c drivers/pmdomain/core.c drivers/pmdomain/qcom/rpmpd.c drivers/gpu/drm/msm/dsi/dsi_host.c drivers/gpu/drm/msm/dsi/dsi_manager.c drivers/gpu/drm/msm/dsi/dsi_cfg.c drivers/gpu/drm/msm/dsi/dsi_cfg.h drivers/gpu/drm/msm/dsi/phy/dsi_phy.c drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c drivers/gpu/drm/msm/registers/display/dsi.xml drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c arch/arm64/boot/dts/qcom/msm8917.dtsi arch/arm64/boot/dts/qcom/sdm439.dtsi arch/arm64/boot/dts/qcom/sdm429.dtsi arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts)
for f in "${files[@]}"; do mkdir -p "$out/source-snapshot/$(dirname "$f")"; cp "$src/$f" "$out/source-snapshot/$f"; done
(cd "$src"; sha256sum "${files[@]}") > "$out/canonical-source-before.sha256"
git -C "$src" status --short > "$out/canonical-git-status-before.txt"
llvm-objdump-22 -dr --disassemble-symbols=dsi_link_clk_set_rate_6g,dsi_link_clk_disable_6g,msm_dsi_host_xfer_prepare,msm_dsi_host_xfer_restore,msm_dsi_host_cmd_xfer_commit outputs/display-probe-03/payload/modules/msm.ko > "$out/deployed-msm-callsite-disassembly.txt"
dtc -I dtb -O dts outputs/display-probe-03/payload/dtb/sdm429-lenovo-tbx505x.dtb > "$out/reviewed-dtb-decompiled.dts" 2> "$out/dtc-diagnostics.txt"
cp outputs/NATIVE_STAGE_B_02_RESULT.md "$out/NATIVE_STAGE_B_02_INPUT_RESULT.md"
python3 session-files/clock-rcg-audit.py
