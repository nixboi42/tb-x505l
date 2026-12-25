#!/bin/sh
set -eu
b=/root/tbx505x-display-permanent-01
test -e "$b/activated"
test ! -e "$b/automatic-boot-1-requested"
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
test "$(sha256sum /boot/initramfs | cut -d' ' -f1)" = bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54
date -Iseconds > "$b/automatic-boot-1-requested"
sync
echo 'AUTOMATIC_BOOT_1_REBOOT_REQUESTED'
systemctl reboot
