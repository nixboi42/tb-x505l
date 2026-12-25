#!/bin/sh
set -eu
b=/root/tbx505x-display-permanent-01
test -e "$b/modules-installed"
test "$(sha256sum /boot/extlinux/extlinux.conf | cut -d' ' -f1)" = 9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
test ! -e "$b/generated-final"
mkdir "$b/generated-final"
cp -p /boot/vmlinuz "$b/generated-final/vmlinuz"
# Installed deviceinfo has no flash-on-update; boot-deploy hooks are absent.
test -z "$(find /usr/share/boot-deploy/hooks /etc/boot-deploy/hooks -type f 2>/dev/null || :)"
! grep -q 'deviceinfo_flash_kernel_on_update="true"' /usr/share/deviceinfo/deviceinfo
mkinitfs -d "$b/generated-final"
printf '\nSTAGED_OUTPUTS\n'; ls -l "$b/generated-final"; sha256sum "$b/generated-final/initramfs"
printf '\nUNCHANGED_BOOT\n'; sha256sum /boot/vmlinuz /boot/extlinux/extlinux.conf /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
