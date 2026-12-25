#!/bin/sh
set -u
# Independent observation-only stream, bounded to two minutes. No display writes.
i=0
while [ "$i" -lt 60 ]; do
    printf 'HEALTH %s boot=' "$(date -Iseconds)"
    cat /proc/sys/kernel/random/boot_id
    cat /proc/uptime /proc/loadavg
    for f in /sys/class/power_supply/*/capacity /sys/class/power_supply/*/voltage_now /sys/class/power_supply/*/status /sys/class/thermal/thermal_zone*/temp; do [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }; done
    i=$((i+1))
    sleep 2
done
