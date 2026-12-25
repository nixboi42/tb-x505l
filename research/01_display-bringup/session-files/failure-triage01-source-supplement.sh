#!/bin/bash
set -eu
cd /home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
printf 'GOODIX_IRQ_AND_PM\n'
sed -n '470,540p' drivers/input/touchscreen/goodix.c
sed -n '1420,1535p' drivers/input/touchscreen/goodix.c
printf '\nGOODIX_GPIO_REGULATOR_SETUP\n'
sed -n '1000,1160p' drivers/input/touchscreen/goodix.c
printf '\nCLEAN_DT_POWER_TOUCH_PANEL\n'
sed -n '70,130p' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
sed -n '195,235p' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
sed -n '465,560p' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
grep -n -A15 -B5 'gpio16\|gpio64\|gpio65\|gpio60\|blsp_i2c3' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts || true
printf '\nPANEL_SUPPLY_HOST_REGULATORS\n'
grep -n -A25 -B5 'vdda-supply\|vddio-supply\|vcca-supply\|dsi0_phy\|&dsi0\|&mdss' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts || true
printf '\nQUP_PM_AND_CLOCKS\n'
sed -n '1770,1880p' drivers/i2c/busses/i2c-qup.c
printf '\nCLEAN_SOURCE_IDENTITIES\n'
git rev-parse HEAD HEAD^{tree}
sha256sum drivers/input/touchscreen/goodix.c drivers/i2c/busses/i2c-qup.c drivers/video/backlight/backlight.c drivers/gpu/drm/msm/dsi/dsi_host.c drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
