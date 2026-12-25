#!/bin/sh
set -eu
STATE=/root/tbx505x-display-probe-03-native-02/state/native-stage-b-02
[ "$(id -u)" = 0 ]
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ -d "$STATE" ]
date -Iseconds
printf 'BOOT_ID='; cat /proc/sys/kernel/random/boot_id
printf 'STATE_FILES\n'
find "$STATE" -type f -exec sha256sum {} + | sort
printf 'CURRENT_MODULES\n'
cat /proc/modules
printf 'BOOT_FILES\n'
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
printf 'POWER_SUPPLY\n'
find /sys/class/power_supply -maxdepth 2 -type f \( -name capacity -o -name status \) -print -exec cat {} \; 2>/dev/null || :
printf 'LATEST_DMESG\n'
dmesg
printf 'LATEST_KERNEL_JOURNAL\n'
journalctl -k -b --no-pager -o short-monotonic
printf 'PROBE04_PRE_REBOOT_PRESERVATION_PASS\n'
