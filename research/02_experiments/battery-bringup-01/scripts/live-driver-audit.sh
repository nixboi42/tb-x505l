#!/bin/sh
set -u
printf 'CAPTURE_START '; date -Iseconds
cat /proc/sys/kernel/random/boot_id
printf '\nPOWER_DRIVER_REGISTRATIONS\n'
ls /sys/bus/platform/drivers | grep -Ei 'smb|qg|fuel|bms|charg|pmic|adc|spmi|thermal' || :
ls /sys/bus/i2c/drivers | grep -Ei 'smb|qg|fuel|bms|charg|battery|cw2015|bq' || :
printf '\nPOWER_SYMBOL_NAMES\n'
awk '$3 ~ /^(smb[235]|qpnp_qg|qg_|pmi8994|qcom_smb|pm8916_bms|pm8916_lbc)/ {print $2, $3, $4}' /proc/kallsyms
printf '\nPOWER_CONFIG\n'
zcat /proc/config.gz | grep -E 'POWER_SUPPLY|SPMI|QPNP|CHARGER|BATTERY|SMB1360|QCOM.*ADC|QCOM.*THERM' || :
printf '\nIIO_PROPERTY_NAMES\n'
for d in /sys/bus/iio/devices/iio:device0 /sys/bus/iio/devices/iio:device1; do
 ls -la "$d/"
done
printf '\nEXTCON_STATE\n'
for d in /sys/class/extcon/*; do
 [ -e "$d" ] || continue
 for f in "$d"/name "$d"/state "$d"/cable.*/name "$d"/cable.*/state; do
 [ ! -r "$f" ] || { printf 'FILE %s\n' "$f"; cat "$f"; }
 done
done
printf '\nPOWER_RELEVANT_IIO_READINGS\n'
# Only the bound ADC drivers' normal read APIs; no raw regmap/debugfs access.
for f in /sys/bus/iio/devices/iio:device0/in_voltage*_input /sys/bus/iio/devices/iio:device0/in_temp*_input /sys/bus/iio/devices/iio:device1/in_voltage*_input /sys/bus/iio/devices/iio:device1/in_temp*_input; do
 [ ! -r "$f" ] || { printf 'FILE %s\n' "$f"; cat "$f" 2>&1; }
done
printf '\nFINAL_BASELINE_HASHES\n'
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/vmlinuz /boot/initramfs /boot/extlinux/extlinux.conf
for m in msm ubwc_config panel-inx-ili9881c-800p; do p=$(modinfo -n "$m"); sha256sum "$p"; done
printf '\nFINAL_BOOT_ID\n'; cat /proc/sys/kernel/random/boot_id
printf 'CAPTURE_END '; date -Iseconds
