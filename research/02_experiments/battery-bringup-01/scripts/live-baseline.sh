#!/bin/sh
set -u
printf 'CAPTURE_START '; date -Iseconds
printf '\nBOOT_ID\n'; cat /proc/sys/kernel/random/boot_id
printf '\nUNAME\n'; uname -a
printf '\nCMDLINE\n'; cat /proc/cmdline
printf '\nLSMOD\n'; lsmod
printf '\nDISPLAY_MODULE_HASHES\n'
for m in msm ubwc_config panel-inx-ili9881c-800p; do
 p=$(modinfo -n "$m" 2>/dev/null) || continue
 sha256sum "$p"
 case "$p" in *.zst) zstd -dc "$p" | sha256sum ;; *.xz) xz -dc "$p" | sha256sum ;; *) : ;; esac
done
printf '\nBOOT_HASHES\n'
for p in /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb /boot/vmlinuz /boot/initramfs /boot/extlinux/extlinux.conf /sys/firmware/fdt; do
 [ ! -r "$p" ] || sha256sum "$p"
done
printf '\nPOWER_SUPPLY_DIRECTORY\n'; ls -la /sys/class/power_supply
printf '\nPOWER_SUPPLY_PROPERTIES\n'
for d in /sys/class/power_supply/*; do
 [ -e "$d" ] || continue
 ls -la "$d/"
 for f in "$d"/*; do
  [ -f "$f" ] && [ -r "$f" ] || continue
  case "${f##*/}" in uevent|type|scope|status|charge_type|health|present|online|authentic|technology|cycle_count|voltage_*|current_*|power_*|charge_*|constant_charge_*|energy_*|capacity*|temp*|time_to_*|manufacturer|model_name|serial_number|usb_type|input_*|charge_control_*|calibrate|alert_* ) printf '\nFILE %s\n' "$f"; cat "$f" 2>&1 ;; esac
 done
done
printf '\nFULL_DMESG_BEGIN\n'; dmesg; printf '\nFULL_DMESG_END\n'
printf '\nRELEVANT_DMESG\n'; dmesg | grep -Ei 'battery|charg|power_supply|fuel|gauge|\bfg\b|bms|usb|vbus|extcon|pmic|spmi|qcom|smb|qpnp|adc|vadc|thermal' || :
printf '\nLIVE_FDT_BASE64_BEGIN\n'; base64 /sys/firmware/fdt; printf '\nLIVE_FDT_BASE64_END\n'
printf '\nLIVE_CONFIG_BEGIN\n'; zcat /proc/config.gz; printf '\nLIVE_CONFIG_END\n'
printf '\nSPMI_DEVICES\n'
ls -la /sys/bus/spmi/devices
for d in /sys/bus/spmi/devices/*; do
 [ -e "$d" ] || continue
 printf '\nDEVICE %s\n' "$d"; ls -la "$d/"
 for f in "$d"/modalias "$d"/uevent "$d"/of_node/compatible "$d"/of_node/reg; do
  [ ! -r "$f" ] || { printf 'FILE %s\n' "$f"; od -An -tx1 "$f"; }
 done
done
printf '\nPOWER_PLATFORM_DEVICES\n'
for d in /sys/bus/platform/devices/*; do
 case "$d" in *spmi*|*charger*|*bms*|*fuel*|*adc*|*thermal*|*usb*|*extcon*)
 printf '\nDEVICE %s\n' "$d"; ls -la "$d/driver" "$d/of_node" 2>/dev/null || :
 for f in "$d"/modalias "$d"/uevent; do [ ! -r "$f" ] || { printf 'FILE %s\n' "$f"; cat "$f"; }; done ;; esac
done
printf '\nIIO_DEVICES\n'; ls -la /sys/bus/iio/devices
for f in /sys/bus/iio/devices/*/name; do [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }; done
printf '\nTHERMAL_ZONES\n'
for d in /sys/class/thermal/thermal_zone*; do
 [ -e "$d" ] || continue
 for f in "$d"/type "$d"/temp "$d"/mode; do [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }; done
done
printf '\nINTERRUPTS\n'; cat /proc/interrupts
printf '\nREGULATOR_SUMMARY\n'; cat /sys/kernel/debug/regulator/regulator_summary 2>&1
printf '\nDEFERRED_DEVICES\n'; cat /sys/kernel/debug/devices_deferred 2>&1
printf '\nSOURCE_LOCATIONS\n'; ls -la /usr/src /home/user /root /lib/modules/$(uname -r)/build 2>/dev/null || :
printf '\nCAPTURE_END '; date -Iseconds
printf '\nFINAL_BOOT_ID\n'; cat /proc/sys/kernel/random/boot_id
