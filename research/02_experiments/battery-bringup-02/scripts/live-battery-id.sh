set -eu
date -Iseconds
uname -a
cat /proc/sys/kernel/random/boot_id
printf '\nPOWER_SUPPLY\n'
ls -la /sys/class/power_supply
printf '\nIIO_IDENTITY_AND_EXISTING_BAT_ID_INPUT\n'
for d in /sys/bus/iio/devices/iio:device*; do
  printf '%s\n' "$d"
  cat "$d/name"
  readlink -f "$d/device/of_node" || true
  readlink -f "$d/device/driver" || true
  if [ -r "$d/in_temp_bat_id_input" ]; then
    for n in 1 2 3; do cat "$d/in_temp_bat_id_input"; done
  fi
done
printf '\nBOOT_FILE_HASHES\n'
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/vmlinuz /boot/initramfs /boot/extlinux/extlinux.conf
