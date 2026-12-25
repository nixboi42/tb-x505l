#!/bin/bash
set -eu
cd /home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
for f in drivers/input/touchscreen/goodix.c drivers/i2c/busses/i2c-qup.c drivers/video/backlight/backlight.c drivers/gpu/drm/drm_mipi_dsi.c drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c drivers/gpu/drm/msm/dsi/dsi_manager.c drivers/gpu/drm/msm/dsi/dsi_host.c; do
    printf '\nSOURCE_FILE %s\n' "$f"
    grep -nE 'Error (reading|writing)|EIO|ENXIO|EREMOTEIO|ETIMEDOUT|EINVAL|EPERM|EAGAIN|runtime|pm_|qup_err|bus_err|update_status|brightness|backlight|enabled|prepared|power_on|power_off|goodix_(suspend|resume|irq|i2c|reset)|DCS|brightness_store|err_work|printk|dev_err' "$f" | head -220
done
printf '\nPANEL_FULL\n'
cat drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c
printf '\nGOODIX_I2C_IRQ\n'; sed -n '100,390p' drivers/input/touchscreen/goodix.c
printf '\nGOODIX_POWER_RESET\n'; sed -n '530,810p' drivers/input/touchscreen/goodix.c
printf '\nGOODIX_PM\n'; sed -n '1150,1410p' drivers/input/touchscreen/goodix.c
printf '\nQUP_IRQ\n'; sed -n '210,340p' drivers/i2c/busses/i2c-qup.c
printf '\nQUP_ERRORS\n'; grep -n -B8 -A12 'return -EIO\|return -ENXIO\|return -ETIMEDOUT\|bus_err\|qup_err' drivers/i2c/busses/i2c-qup.c
printf '\nBACKLIGHT_STORE\n'; grep -n -A90 -B5 'static ssize_t brightness_store' drivers/video/backlight/backlight.c
printf '\nMIPI_DCS_BRIGHTNESS\n'; grep -n -A30 -B4 'int mipi_dsi_dcs_.*display_brightness' drivers/gpu/drm/drm_mipi_dsi.c
printf '\nDSI_HOST_TRANSFER\n'; sed -n '1730,1810p' drivers/gpu/drm/msm/dsi/dsi_host.c
printf '\nDT_RESOURCES\n'; sed -n '465,560p' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
printf '\nDT_TOUCH_PINCTRL\n'; grep -n -A25 -B6 'i2c3\|gpio64\|gpio65\|gpio60\|gpio16' arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
printf '\nGCC_I2C3\n'; grep -n -A20 -B4 'gcc_blsp1_qup3_i2c_apps_clk\|gcc_blsp1_ahb_clk' drivers/clk/qcom/gcc-msm8917.c
