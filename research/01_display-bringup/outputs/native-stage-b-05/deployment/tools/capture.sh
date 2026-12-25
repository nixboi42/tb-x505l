#!/bin/sh
set -u
. /root/tbx505x-display-probe-06-native-05/tools/common.sh
out=${1:?new snapshot path required}
[ ! -e "$out" ] || exit 1
mkdir "$out" || exit 1
{
    date -Iseconds
    cat /proc/sys/kernel/random/boot_id /proc/uptime
    cat /proc/modules
    ls -la /dev/dri /sys/class/drm
    cat /proc/fb
    for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes; do
        [ -r "$f" ] || continue
        printf '\nSNAPSHOT_FILE %s\n' "$f"
        timeout 2 cat "$f" || :
    done
    cat /proc/interrupts
} 2>&1 | tee "$out/decisive-state.txt"
dmesg > "$out/dmesg.txt"
grep 'TBX505X_TRACE:' "$out/dmesg.txt" > "$out/trace.txt" || :
grep -n -B3 -A5 'TBX505X_TRACE:' "$out/dmesg.txt" > "$out/trace-context.txt" || :
lsmod > "$out/lsmod.txt"
cat /proc/modules > "$out/proc-modules.txt"
{
    for d in /sys/bus/platform/devices/*display* /sys/bus/platform/devices/*dsi* /sys/bus/platform/devices/*phy* /sys/bus/platform/devices/*mdp* /sys/bus/mipi-dsi/devices/*; do
        [ -d "$d" ] || continue
        ls -la "$d"
        for f in "$d"/power/runtime_status "$d"/uevent; do [ ! -r "$f" ] || { printf '\n%s\n' "$f"; cat "$f"; }; done
    done
    ls -lR /sys/class/backlight /sys/class/graphics
    for f in /sys/class/backlight/*/actual_brightness /sys/class/backlight/*/brightness /sys/class/backlight/*/bl_power /sys/class/power_supply/*/capacity /sys/class/power_supply/*/voltage_now /sys/class/power_supply/*/status /sys/class/thermal/thermal_zone*/temp; do [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }; done
} > "$out/display-sysfs-health.txt" 2>&1
date -Iseconds > "$out/capture-complete.txt"
printf 'CAPTURE_COMPLETE %s\n' "$out"
