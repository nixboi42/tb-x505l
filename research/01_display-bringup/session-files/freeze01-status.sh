#!/bin/sh
set -u
date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
printf 'DISPLAY_ERRORS\n'
dmesg | grep -Ein 'fifo|overflow|underflow|underrun|timeout|pll.*unlock|rcg|update.*busy' || :
printf 'CLOCKS\n'
grep -E '(^[[:space:]]*clock|dsi|byte|pixel|pclk|esc|vco|pll)' /sys/kernel/debug/clk/clk_summary || :
printf 'RAW_DSI_STATUS\n'
if command -v devmem >/dev/null; then
    for a in 0x01a94004 0x01a94008 0x01a940bc 0x01a9411c; do printf '%s ' "$a"; devmem "$a" 32; done
else
    printf 'DEVMEM_UNAVAILABLE\n'
fi
printf 'BACKLIGHT\n'
for f in /sys/class/backlight/*/brightness /sys/class/backlight/*/actual_brightness /sys/class/backlight/*/max_brightness /sys/class/backlight/*/bl_power; do
    [ -r "$f" ] || continue
    printf '%s ' "$f"; cat "$f" || :
done
printf 'STATUS_CAPTURE_PASS\n'
