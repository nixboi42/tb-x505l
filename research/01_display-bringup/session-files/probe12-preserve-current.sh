#!/bin/sh
set -eu
date -Iseconds
printf 'PRE_REBOOT_CURRENT_BOOT='; cat /proc/sys/kernel/random/boot_id
uname -a
cat /proc/uptime /proc/cmdline /proc/modules
ls -la /dev/dri /sys/class/drm
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
find /root/tbx505x-display-probe-10-native-09/state -type f -exec sha256sum {} +
printf 'FULL_CURRENT_DMESG_BEGIN\n'
dmesg
printf 'FULL_CURRENT_DMESG_END\nFULL_CURRENT_KERNEL_JOURNAL_BEGIN\n'
journalctl -k --no-pager -o short-monotonic
printf 'FULL_CURRENT_KERNEL_JOURNAL_END\nPRE_REBOOT_READONLY_PRESERVATION_PASS\n'
