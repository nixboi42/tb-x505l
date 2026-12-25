#!/bin/sh
set -eu
OLD=/root/tbx505x-display-probe-02-native-01/state/native-stage-b-01
[ -d "$OLD" ]
date -Iseconds
cat /proc/sys/kernel/random/boot_id
find "$OLD" -type f -exec sha256sum {} + | sort
printf '\nCURRENT_MODULES\n'
cat /proc/modules
printf '\nCURRENT_BOOT_FILES\n'
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
printf '\nTOOLS\n'
command -v python3 readelf modinfo journalctl
printf '\nBATTERY\n'
find /sys/class/power_supply -maxdepth 2 -name capacity -exec cat {} \;
printf '\nLATEST_DMESG\n'
dmesg
printf '\nLATEST_KERNEL_JOURNAL\n'
journalctl -k -b --no-pager -o short-monotonic
