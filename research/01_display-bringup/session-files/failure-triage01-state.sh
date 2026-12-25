#!/bin/sh
set -u
printf 'STATE_START '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ] || exit 88
for d in /sys/bus/i2c/devices/0-005d /sys/bus/i2c/devices/i2c-0 /sys/bus/platform/devices/78b7000.i2c /sys/bus/platform/devices/1a94000.dsi /sys/bus/platform/devices/1a01000.display-controller /sys/bus/platform/devices/1c00000.gpu /sys/class/backlight/1a94000.dsi.0; do
    printf '\nDEVICE %s\n' "$d"; ls -la "$d"/ "$d"/power/ 2>&1
    for f in driver of_node; do printf 'LINK %s/%s ' "$d" "$f"; readlink -f "$d/$f" || :; done
    for f in name modalias uevent irq power/runtime_status power/runtime_usage power/runtime_active_time power/runtime_suspended_time power/control power/autosuspend_delay_ms power/runtime_enabled power/wakeup brightness actual_brightness max_brightness bl_power; do
        [ -r "$d/$f" ] || continue
        printf 'ATTR %s/%s\n' "$d" "$f"; cat "$d/$f" 2>&1 || :
    done
done
printf '\nI2C_ENUMERATION_BEGIN\n'
ls -la /sys/bus/i2c/devices /sys/class/i2c-adapter
for d in /sys/bus/i2c/devices/0-*; do
    [ -d "$d" ] || continue; ls -la "$d"; cat "$d/name" "$d/uevent" 2>&1 || :
done
printf '\nI2C_ENUMERATION_END\n'
printf '\nINPUT_DETAILS_BEGIN\n'
for d in /sys/class/input/input*; do
    [ -d "$d" ] || continue
    printf '%s\n' "$d"; readlink -f "$d/device" || :
    cat "$d/name" "$d/phys" "$d/uevent" 2>&1 || :
done
printf '\nINPUT_DETAILS_END\n'
printf '\nREGULATOR_SUMMARY_BEGIN\n'
if [ -r /sys/kernel/debug/regulator/regulator_summary ]; then cat /sys/kernel/debug/regulator/regulator_summary; else printf 'UNAVAILABLE\n'; fi
printf '\nREGULATOR_SUMMARY_END\n'
printf '\nREGULATOR_SYSFS_BEGIN\n'
for d in /sys/class/regulator/regulator*; do
    [ -d "$d" ] || continue
    for f in name state microvolts num_users type; do [ ! -r "$d/$f" ] || { printf '%s/%s ' "$d" "$f"; cat "$d/$f" 2>&1 || :; }; done
done
printf '\nREGULATOR_SYSFS_END\n'
printf '\nGPIO_BEGIN\n'; if [ -r /sys/kernel/debug/gpio ]; then cat /sys/kernel/debug/gpio; fi; printf '\nGPIO_END\n'
printf '\nPINCTRL_BEGIN\n'
for f in /sys/kernel/debug/pinctrl/*/pinmux-pins /sys/kernel/debug/pinctrl/*/pinconf-pins /sys/kernel/debug/pinctrl/pinctrl-handles; do
    [ -r "$f" ] || continue; printf '\nFILE %s\n' "$f"; cat "$f"
done
printf '\nPINCTRL_END\n'
printf '\nCLOCKS_BEGIN\n'; cat /sys/kernel/debug/clk/clk_summary 2>&1 || :; printf '\nCLOCKS_END\n'
printf '\nHEALTH_BEGIN\n'
cat /proc/loadavg /proc/meminfo /proc/pressure/cpu /proc/pressure/memory /proc/pressure/io 2>&1 || :
cat /proc/net/dev
for f in /sys/class/thermal/thermal_zone*/type /sys/class/thermal/thermal_zone*/temp /sys/class/power_supply/*/status /sys/class/power_supply/*/capacity /sys/class/power_supply/*/voltage_now /sys/class/power_supply/*/current_now; do [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f" 2>&1 || :; }; done
printf '\nHEALTH_END\n'
printf '\nDRM_STATE_BEGIN\n'
cat /proc/fb
for f in /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/name /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/graphics/fb0/blank; do
    [ ! -r "$f" ] || { printf '\nFILE %s\n' "$f"; timeout 3 cat "$f" 2>&1 || :; }
done
printf '\nDRM_STATE_END\n'
printf '\nINTERRUPTS_1_BEGIN\n'; cat /proc/interrupts; printf '\nINTERRUPTS_1_END\n'
sleep 5
printf '\nINTERRUPTS_2_BEGIN\n'; cat /proc/interrupts; printf '\nINTERRUPTS_2_END\n'
printf 'STATE_END '; date -Iseconds; cat /proc/uptime
printf 'READONLY_STATE_CAPTURE_PASS\n'
