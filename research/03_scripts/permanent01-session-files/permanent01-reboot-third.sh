#!/bin/sh
set -eu
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
test "$(sha256sum /boot/initramfs | cut -d' ' -f1)" = bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54
test "$(sha256sum /boot/extlinux/extlinux.conf | cut -d' ' -f1)" = d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f
sync
echo 'AUTOMATIC_BOOT_3_REBOOT_REQUESTED'
systemctl reboot
