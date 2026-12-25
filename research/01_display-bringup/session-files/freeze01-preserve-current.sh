#!/bin/sh
set -eu
date -Iseconds
printf 'PRE_CLEAN_REBOOT_BOOT_ID='; cat /proc/sys/kernel/random/boot_id
uname -a
cat /proc/uptime /proc/cmdline /proc/modules
ls -la /dev/dri /sys/class/drm
cat /proc/fb
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
printf 'BACKLIGHT_STATE_BEGIN\n'
for f in /sys/class/backlight/*/actual_brightness /sys/class/backlight/*/brightness /sys/class/backlight/*/bl_power; do
    [ -r "$f" ] || continue
    printf '%s ' "$f"; cat "$f" || :
done
printf 'BACKLIGHT_STATE_END\n'
printf 'DRM_STATE_BEGIN\n'
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes; do
    [ -r "$f" ] || continue
    printf '\nFILE %s\n' "$f"
    timeout 3 cat "$f" || :
done
printf 'DRM_STATE_END\n'
printf 'CLOCK_SUMMARY_BEGIN\n'
if [ -r /sys/kernel/debug/clk/clk_summary ]; then
    grep -E '(^[[:space:]]*clock|dsi|byte|pixel|pclk|esc|vco|pll)' /sys/kernel/debug/clk/clk_summary || :
fi
printf 'CLOCK_SUMMARY_END\n'
printf 'PROBE12_STATE_HASHES_BEGIN\n'
if [ -d /root/tbx505x-display-probe-12-stock-phy/state ]; then
    find /root/tbx505x-display-probe-12-stock-phy/state -type f -exec sha256sum {} + | sort
fi
printf 'PROBE12_STATE_HASHES_END\n'
printf 'FULL_DMESG_BEGIN\n'; dmesg; printf 'FULL_DMESG_END\n'
printf 'FULL_KERNEL_JOURNAL_BEGIN\n'; journalctl -k --no-pager -o short-monotonic; printf 'FULL_KERNEL_JOURNAL_END\n'
printf 'PRE_CLEAN_REBOOT_PRESERVATION_PASS\n'
