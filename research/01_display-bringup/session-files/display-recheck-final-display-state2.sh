#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
STATE=$ROOT/state/display-only-recheck-01-boot2
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
printf 'FINAL_DISPLAY_STATE_START '; date -Iseconds; cat /proc/sys/kernel/random/boot_id /proc/uptime
printf 'PRODUCTION_PACKAGE_IDENTITY\n'
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
sha256sum "$ROOT/package/payload/dtb/sdm429-lenovo-tbx505x.dtb" "$ROOT/package/payload/modules/msm.ko" "$ROOT/package/payload/modules/ubwc_config.ko" "$ROOT/package/payload/modules/panel-inx-ili9881c-800p.ko"
printf 'DISPLAY_PM\n'
for dev in 1a00000.display-subsystem 1a01000.display-controller 1a94000.dsi 1a94400.phy; do
    for attr in runtime_status runtime_active_time runtime_suspended_time control; do
        f=/sys/bus/platform/devices/$dev/power/$attr
        [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
    done
done
printf 'DISPLAY_GPIO_SNAPSHOT\n'
grep -E '^ gpio(4|60)[[:space:]]' /sys/kernel/debug/gpio || :
printf 'REGULATOR_SUMMARY_BEGIN\n'; cat /sys/kernel/debug/regulator/regulator_summary; printf 'REGULATOR_SUMMARY_END\n'
printf 'DISPLAY_STATE_FILE_IDENTITIES\n'; find "$STATE" -type f -exec sha256sum {} + | sort
printf 'FINAL_DISPLAY_STATE_END '; date -Iseconds
