#!/bin/sh
set -eu
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
b=/root/tbx505x-display-permanent-01
test ! -e "$b"; mkdir -m 700 "$b"
tar -C / -czf "$b/pre-install.tar.gz" boot/extlinux/extlinux.conf boot/initramfs boot/sdm429-lenovo-tbx505x.dtb lib/modules/7.1.3-msm89x7 etc/modprobe.d etc/mkinitfs
sha256sum "$b/pre-install.tar.gz" > "$b/pre-install.sha256"
cp -p /boot/initramfs "$b/old-initramfs"
dmesg > "$b/pre-install.dmesg"
lsmod > "$b/pre-install.lsmod"
cat /proc/cmdline > "$b/pre-install.cmdline"
sha256sum /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb /boot/extlinux/extlinux.conf > "$b/pre-install.boot.sha256"
cat "$b/pre-install.sha256" "$b/pre-install.boot.sha256"
printf '\nMKINITFS_HOOKS\n'; find /etc/mkinitfs /usr/share/mkinitfs/hooks /usr/share/mkinitfs/hooks-extra -type f -exec sh -c 'echo "$1"; cat "$1"' sh {} \; 2>/dev/null || :
printf '\nKERNEL_METADATA\n'; find /usr/share/kernel -type f -exec sh -c 'echo "$1"; cat "$1"' sh {} \;
printf '\nPARTITION_IDENTITY\n'; cat /sys/class/block/mmcblk0p58/uevent
sync
