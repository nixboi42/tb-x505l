#!/bin/sh
# Run ONLY from an offline initramfs/recovery shell, not the live mounted root.
set -eu
t=/mnt/tbx505x-rollback
test "$(blkid -s UUID -o value "$(awk '$2=="/mnt/tbx505x-rollback" {print $1}' /proc/mounts)")" = <UUID>
test "$(blkid -s UUID -o value "$(awk '$2=="/mnt/tbx505x-rollback/boot" {print $1}' /proc/mounts)")" = <UUID>
b="$t/root/tbx505x-display-permanent-01"
test "$(sha256sum "$b/pre-install.tar.gz" | cut -d' ' -f1)" = fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804
tar -C "$t" -xzf "$b/pre-install.tar.gz"
# These exact paths were absent in the pre-install snapshot.
rm -f "$t/lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko.zst"
rm -f "$t/etc/mkinitfs/modules/50-tbx505x-display.modules"
test "$(sha256sum "$t/boot/initramfs" | cut -d' ' -f1)" = 9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
test "$(sha256sum "$t/boot/extlinux/extlinux.conf" | cut -d' ' -f1)" = 9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
test "$(sha256sum "$t/boot/sdm429-lenovo-tbx505x.dtb" | cut -d' ' -f1)" = 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
sync
echo 'OFFLINE_RESTORE_PASS: unmount boot/root and reboot; previous Stage-B baseline restored.'
