#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
STATE=$ROOT/state
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf 'POST_PHY_SUBTRACT02_PASSIVE_START '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime /proc/cmdline /proc/modules /proc/fb /proc/interrupts
ls -la /dev/dri /sys/class/drm
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes /sys/class/backlight/*/brightness /sys/class/backlight/*/max_brightness /sys/class/backlight/*/bl_power /sys/class/graphics/fb0/blank /sys/class/power_supply/*/capacity /sys/class/power_supply/*/status; do
    [ ! -r "$f" ] || { printf '\nREADONLY_FILE %s\n' "$f"; timeout 3 cat "$f" || :; }
done
printf '\nCLOCK_SUMMARY\n'; cat /sys/kernel/debug/clk/clk_summary
printf '\nREGULATOR_SUMMARY\n'; cat /sys/kernel/debug/regulator/regulator_summary
for dev in 1a00000.display-subsystem 1a01000.display-controller 1a94000.dsi 1a94400.phy; do
    for attr in runtime_status runtime_active_time runtime_suspended_time control; do
        f=/sys/bus/platform/devices/$dev/power/$attr
        [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
    done
done
printf '\nPOST_PHY_SUBTRACT02_PACKAGE_AND_ABI\n'
python3 /root/tbx505x-post-phy-subtract-02/tools/package.py
python3 /root/tbx505x-post-phy-subtract-02/tools/abi.py
printf '\nINSERTION_TIMESTAMPS_AND_RCS\n'
for f in "$STATE"/msm-start.txt "$STATE"/msm-end.txt "$STATE"/*.rc; do
    [ ! -r "$f" ] || { printf '%s\n' "$f"; cat "$f"; }
done
printf '\nKERNEL_JOURNAL_BEGIN\n'; journalctl -b -k --no-pager -o short-monotonic; printf '\nKERNEL_JOURNAL_END\n'
printf '\nDMESG_BEGIN\n'; dmesg; printf '\nDMESG_END\n'
printf 'POST_PHY_SUBTRACT02_PASSIVE_END '; date -Iseconds
