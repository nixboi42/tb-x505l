#!/bin/sh
set -eu
RUN_ID=${RUN_ID:-clean-first-boot}
ROOT=/root/tbx505x-display-clean-01
STATE=$ROOT/state/$RUN_ID
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
grep -Eq '^msm[[:space:]]' /proc/modules
[ ! -e "$STATE/functional-tests.attempted" ]
set -C; date -Iseconds > "$STATE/functional-tests.attempted"; set +C
fb=/sys/class/graphics/fb0/blank
bl=$(find /sys/class/backlight -mindepth 1 -maxdepth 1 -type l -o -type d | head -1)
[ -w "$fb" ]
[ -n "$bl" ] && [ -w "$bl/brightness" ]
orig=$(cat "$bl/brightness")
case "$orig" in ''|*[!0-9]*) exit 1;; esac
if [ "$orig" -gt 1 ]; then low=$((orig / 2)); else low=0; fi
printf 'BEGIN %s boot=%s brightness=%s low=%s\n' "$(date -Iseconds)" "$(cat /proc/sys/kernel/random/boot_id)" "$orig" "$low"
printf '1\n' > "$fb"
sleep 2
printf 'BLANKED %s\n' "$(date -Iseconds)"
printf '0\n' > "$fb"
sleep 3
printf 'UNBLANKED %s\n' "$(date -Iseconds)"
printf '%s\n' "$low" > "$bl/brightness"
sleep 2
printf 'BRIGHTNESS_DOWN %s value=%s\n' "$(date -Iseconds)" "$(cat "$bl/brightness")"
printf '%s\n' "$orig" > "$bl/brightness"
sleep 3
printf 'BRIGHTNESS_RESTORED %s value=%s\n' "$(date -Iseconds)" "$(cat "$bl/brightness")"
cat /proc/modules
dmesg
printf 'CLEAN_BLANK_UNBLANK_BRIGHTNESS_PASS\n'
