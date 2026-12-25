#!/bin/sh
set -eu
date -Iseconds
for f in /sys/class/power_supply/*/capacity /sys/class/power_supply/*/status /sys/class/power_supply/*/voltage_now; do
    [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
done
