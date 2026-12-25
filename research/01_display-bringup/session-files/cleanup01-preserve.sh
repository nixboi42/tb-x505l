#!/bin/sh
set -eu
expected=<UUID>
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$expected" ] || { echo STOP_BOOT_CHANGED; exit 1; }
printf 'CLEAN_FAILURE_PRESERVE_START '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime /proc/cmdline /proc/modules /proc/fb
uname -a
ls -la /dev/dri /sys/class/drm
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes /sys/class/backlight/*/brightness /sys/class/backlight/*/max_brightness /sys/class/backlight/*/bl_power /sys/class/graphics/fb0/blank; do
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
printf '\nCLEAN_MODULE_AND_DTB_HASHES\n'
sha256sum /root/tbx505x-display-clean-01/package/payload/modules/*.ko /root/tbx505x-display-clean-01/package/payload/dtb/*.dtb
printf '\nFROZEN_PROBE12_PRESENT_IDENTITIES\n'
if [ -d /root/tbx505x-display-probe-12-stock-phy/package ]; then
    sha256sum /root/tbx505x-display-probe-12-stock-phy/package/payload/modules/*.ko /root/tbx505x-display-probe-12-stock-phy/package/payload/dtb/*.dtb
fi
printf '\nKERNEL_JOURNAL_BEGIN\n'; journalctl -b -k --no-pager -o short-monotonic; printf '\nKERNEL_JOURNAL_END\n'
printf '\nDMESG_BEGIN\n'; dmesg; printf '\nDMESG_END\n'
printf 'CLEAN_FAILURE_PRESERVE_END '; date -Iseconds
