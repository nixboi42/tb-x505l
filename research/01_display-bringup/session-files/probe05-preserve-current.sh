#!/bin/sh
set -eu
[ "$(id -u)" = 0 ]
date -Iseconds
printf 'BOOT_ID='; cat /proc/sys/kernel/random/boot_id
uname -a
cat /proc/cmdline
cat /proc/modules
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
find /root/tbx505x-display-probe-04-native-03/state/native-stage-b-03 -type f -exec sha256sum {} + | sort
for d in /sys/class/power_supply/*; do
    printf 'POWER %s\n' "$d"
    for f in capacity status; do [ ! -r "$d/$f" ] || cat "$d/$f"; done
done
printf 'CURRENT_DMESG\n'
dmesg
printf 'CURRENT_JOURNAL\n'
journalctl -k -b --no-pager -o short-monotonic
printf 'PROBE05_PRE_REBOOT_PRESERVATION_PASS\n'
