#!/bin/sh
# Read-only inventory of battery/power telemetry sources. No writes anywhere.
echo "### date: $(date -Iseconds)"; echo "### boot_id: $(cat /proc/sys/kernel/random/boot_id)"; echo "### uname: $(uname -a)"; echo "### id: $(id)"
echo "### uptime: $(cat /proc/uptime)"
echo "### cmdline: $(cat /proc/cmdline)"
echo "### power_supply:"; ls -la /sys/class/power_supply/
for d in /sys/bus/iio/devices/iio:device*; do
  echo "### IIO $d name=$(cat $d/name)"
  for f in $d/in_*_label; do b=${f%_label}; printf '%s\t%s\t' "$(basename $b)" "$(cat $f)"; for s in input raw scale offset; do [ -r ${b}_$s ] && printf '%s=%s ' $s "$(cat ${b}_$s 2>&1)"; done; echo; done
  for f in $d/in_*_raw; do b=${f%_raw}; [ -e ${b}_label ] || { printf '%s\t(nolabel)\traw=%s\n' "$(basename $b)" "$(cat $f 2>&1)"; }; done
done
echo "### thermal zones:"; for z in /sys/class/thermal/thermal_zone*; do echo "$(basename $z) $(cat $z/type) $(cat $z/temp 2>&1)"; done
echo "### hwmon:"; for h in /sys/class/hwmon/hwmon*; do echo "$(basename $h) $(cat $h/name) $(ls $h | tr '\n' ' ')"; done
echo "### spmi devices:"; ls -la /sys/bus/spmi/devices/
for p in /sys/bus/spmi/devices/*; do echo "== $p driver=$(readlink $p/driver)"; ls $p 2>/dev/null | tr '\n' ' '; echo; done
echo "### platform devices under spmi pmics:"; find /sys/devices/platform/soc*/200f000.spmi -maxdepth 4 -name driver -exec sh -c 'echo "$(dirname {}) -> $(readlink {})"' \; 2>/dev/null
echo "### extcon:"; for e in /sys/class/extcon/*; do echo "$e name=$(cat $e/name 2>&1) state=$(cat $e/state 2>&1)"; done
echo "### typec/usb_role/udc:"; ls /sys/class/typec /sys/class/usb_role /sys/class/udc 2>&1
echo "### debugfs mounted?"; grep debugfs /proc/mounts; ls -ld /sys/kernel/debug 2>&1
echo "### regulators (names):"; for r in /sys/class/regulator/regulator.*; do printf '%s %s\n' "$(basename $r)" "$(cat $r/name 2>/dev/null)"; done | head -80
echo "### modules:"; cat /proc/modules | awk '{print $1}' | tr '\n' ' '; echo
echo "### config power bits:"; (zcat /proc/config.gz 2>/dev/null || cat /boot/config-$(uname -r) 2>/dev/null) | grep -E 'POWER_SUPPLY|QCOM_SPMI|SMB|QG|_FG|BATTERY|CHARGER|REGMAP|DEBUG_FS=|NVMEM|QCOM_SPMI_ADC|IIO' | sort
echo "### dmesg (may need root):"; dmesg 2>&1 | grep -iE 'spmi|pmi632|pm8953|adc|batt|charg|smb|qg|power_supply|extcon|typec|usb' | head -120
echo "### display guard state:"; systemctl is-active tbx505x-display-dtb-guard.path 2>&1; sha256sum /boot/*.dtb 2>/dev/null; ls -la /boot
