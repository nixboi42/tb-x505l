#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
label=${1:?label required}
out=$STATE/$label
[ ! -e "$out" ] || exit 1
mkdir "$out"
date -Iseconds > "$out/time.txt"
cat /proc/sys/kernel/random/boot_id > "$out/boot-id.txt"
cat /proc/uptime > "$out/uptime.txt"
cat /proc/modules > "$out/proc-modules.txt"
lsmod > "$out/lsmod.txt"
dmesg > "$out/dmesg.txt"
journalctl -k --no-pager -o short-monotonic > "$out/kernel-journal.txt"
ls -la /dev/dri /sys/class/drm > "$out/drm-nodes.txt" 2>&1
cat /proc/fb > "$out/proc-fb.txt"
{
  for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes; do
    [ ! -r "$f" ] || { printf '\nFILE %s\n' "$f"; timeout 3 cat "$f" || :; }
  done
} > "$out/drm-state.txt" 2>&1
if [ -r /sys/kernel/debug/clk/clk_summary ]; then grep -E '(^[[:space:]]*clock|dsi|byte|pixel|pclk|esc|vco|pll)' /sys/kernel/debug/clk/clk_summary > "$out/clock-summary.txt" || :; fi
{
  for f in /sys/class/backlight/*/actual_brightness /sys/class/backlight/*/brightness /sys/class/backlight/*/bl_power; do
    [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f" || :; }
  done
} > "$out/backlight.txt" 2>&1
grep -Ein 'fifo|overflow|underflow|underrun|timeout|pll|clk|rcg|dsi|mdp|msm' "$out/dmesg.txt" > "$out/display-log-filter.txt" || :
printf 'CLEAN_CAPTURE_PASS %s\n' "$label"
