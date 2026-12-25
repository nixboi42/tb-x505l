#!/bin/sh
set -u
printf 'PASSIVE_STATUS_START '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
printf 'MODULES\n'; cat /proc/modules
printf 'DRM_NODES\n'; ls -la /dev/dri /sys/class/drm
cat /proc/fb
printf 'DISPLAY_CLOCKS\n'
grep -E '(^[[:space:]]*clock|dsi|byte|pixel|pclk|esc|vco|pll)' /sys/kernel/debug/clk/clk_summary || :
printf 'PASSIVE_DISPLAY_ATTRS\n'
for f in /sys/class/backlight/*/brightness /sys/class/backlight/*/max_brightness /sys/class/backlight/*/bl_power /sys/class/graphics/fb0/blank /sys/bus/platform/devices/1a94000.dsi/power/runtime_status /sys/bus/platform/devices/1a01000.display-controller/power/runtime_status; do
    [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
done
printf 'DRM_STATE\n'
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/name; do
    [ ! -r "$f" ] || { printf '\nFILE %s\n' "$f"; timeout 3 cat "$f" || :; }
done
printf 'KERNEL_JOURNAL_BEGIN\n'; journalctl -b -k --no-pager -o short-monotonic; printf 'KERNEL_JOURNAL_END\n'
printf 'DMESG_BEGIN\n'; dmesg; printf 'DMESG_END\n'
printf 'PASSIVE_STATUS_END '; date -Iseconds
