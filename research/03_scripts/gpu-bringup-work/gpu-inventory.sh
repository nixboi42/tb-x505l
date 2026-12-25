#!/bin/sh
section() { printf '\n=== %s ===\n' "$1"; }
section PHASE0_BASELINE
date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
uname -a
cat /proc/cmdline
lsmod
ls -l /dev/dri /dev/dri/by-path
section WORKING_IDENTITY
sha256sum /root/tbx505x-cleanup-counter-09/package/payload/modules/msm.ko /home/user/cleanup-counter-09.tar.gz
cat /root/tbx505x-cleanup-counter-09/state/msm-insmod.rc
cat /sys/module/msm/taint /sys/module/msm/srcversion
modinfo /root/tbx505x-cleanup-counter-09/package/payload/modules/msm.ko
section BASELINE_DMESG_FULL
dmesg
section DRM_SYSFS
ls -l /sys/class/drm
for n in /sys/class/drm/card[0-9] /sys/class/drm/renderD*; do
 [ -e "$n" ] || continue
 printf '\nNODE %s\n' "$n"
 readlink -f "$n/device" "$n/device/driver"
 cat "$n/dev" "$n/device/uevent"
 udevadm info -q all -p "$n"
done
for n in /sys/class/drm/card*-*; do
 [ -e "$n" ] || continue
 printf '\nCONNECTOR %s\n' "$n"
 cat "$n/status" "$n/enabled" "$n/modes"
done
section DEBUGFS_READONLY
mount | grep debugfs
ls -l /sys/kernel/debug/dri /sys/kernel/debug/dri/*/
for f in /sys/kernel/debug/dri/*/name /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/gpu /sys/kernel/debug/dri/*/clients; do
 [ -f "$f" ] && { printf '\nFILE %s\n' "$f"; timeout 5 cat "$f"; }
done
section GPU_DT
for n in /sys/firmware/devicetree/base/soc*/gpu@1c00000; do
 [ -d "$n" ] || continue
 ls -l "$n"
 for f in "$n"/*; do [ -f "$f" ] || continue; printf '\nPROPERTY %s\n' "$f"; od -An -tx1 "$f"; done
done
section IOMMU
ls -l /sys/kernel/iommu_groups/*/devices
ls -l /sys/bus/platform/devices/1c00000.gpu/iommu_group /sys/bus/platform/devices/1c00000.gpu/driver
section POWER_DEVFREQ
for f in /sys/class/devfreq/*/name /sys/class/devfreq/*/cur_freq /sys/class/devfreq/*/available_frequencies /sys/class/devfreq/*/governor /sys/class/devfreq/*/available_governors /sys/class/devfreq/*/min_freq /sys/class/devfreq/*/max_freq /sys/class/devfreq/*/trans_stat /sys/bus/platform/devices/1c00000.gpu/power/*; do
 [ -f "$f" ] && { printf '\nFILE %s\n' "$f"; cat "$f"; }
done
for f in /sys/kernel/debug/clk/clk_summary /sys/kernel/debug/regulator/regulator_summary /sys/kernel/debug/pm_genpd/pm_genpd_summary; do
 [ -f "$f" ] && { printf '\nFILE %s\n' "$f"; timeout 5 cat "$f"; }
done
section FIRMWARE
find /lib/firmware -iname '*a5*' -o -iname '*zap*'
for f in /lib/firmware/qcom/a530_pm4.fw /lib/firmware/qcom/a530_pfp.fw /lib/firmware/a530_pm4.fw /lib/firmware/a530_pfp.fw; do
 [ -e "$f" ] && { ls -l "$f"; sha256sum "$f"; }
done
section USERSPACE_TOOLS
for x in eglinfo glxinfo kmscube glmark2-es2-drm weston-simple-egl drm_info modetest python3 cc pkg-config wayland-info; do command -v "$x" || :; done
apk info | grep -Ei 'mesa|egl|gles|gbm|freedreno|drm|sway|weston|phosh|kwin|wayfire|glmark|kmscube|python'
ls -l /usr/lib/dri /usr/lib/libEGL* /usr/lib/libGLES* /usr/lib/libgbm* /usr/lib/libdrm*
section COMPOSITOR_STATE
ps -eo pid,user,args | grep -Ei 'sway|weston|phoc|phosh|kwin|wayfire|labwc|cage|Xorg'
for pid in $(pgrep -f '(^|/)(sway|weston|phoc|kwin_wayland|wayfire|labwc)( |$)'); do
 printf '\nCOMPOSITOR_ENV PID %s\n' "$pid"
 tr '\000' '\n' < /proc/"$pid"/environ | grep -E '^(WLR_|MESA_|LIBGL_|EGL_|GBM_|DRI_|WAYLAND_DISPLAY=|XDG_RUNTIME_DIR=|DISPLAY=)'
done
grep -R -n -E 'WLR_DRM_DEVICES|WLR_RENDER_DRM_DEVICE|WLR_RENDERER|LIBGL_ALWAYS_SOFTWARE|MESA_LOADER_DRIVER_OVERRIDE' /etc/environment /etc/profile.d /etc/sway /home/user/.config/sway /home/user/.config/environment.d 2>/dev/null
journalctl -b --no-pager -n 500 | grep -Ei 'renderer|freedreno|adreno|llvmpipe|softpipe|EGL|GBM|sway|phoc|phosh|weston'
section BACKLIGHT_READONLY
for f in /sys/class/backlight/*/brightness /sys/class/backlight/*/actual_brightness /sys/class/backlight/*/max_brightness /sys/class/backlight/*/bl_power; do [ -f "$f" ] && { printf '%s ' "$f"; cat "$f"; }; done
section FINAL_BOOT
cat /proc/sys/kernel/random/boot_id /proc/uptime
