#!/bin/sh
set -eu
b=/root/tbx505x-display-permanent-01
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
test ! -e "$b/activated"
test -s "$b/offline-restore.sh"
test "$(sha256sum "$b/pre-install.tar.gz" | cut -d' ' -f1)" = fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804
test "$(sha256sum /boot/initramfs | cut -d' ' -f1)" = 9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
test "$(sha256sum /boot/extlinux/extlinux.conf | cut -d' ' -f1)" = 9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
test "$(sha256sum /boot/sdm429-lenovo-tbx505x.dtb | cut -d' ' -f1)" = 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
test "$(sha256sum "$b/generated-final/initramfs" | cut -d' ' -f1)" = bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54
test "$(cat /etc/modprobe.d/tbx505x-display-probe-02.conf)" = 'blacklist msm'
test "$(grep -c '^[[:space:]]*append ' "$b/extlinux.new")" = 1
! grep -q 'modprobe.blacklist\|module_blacklist' "$b/extlinux.new"
printf '\nAUTOLOAD_PANEL_ALIAS\n'
alias=$(sed -n 's/^MODALIAS=//p' /sys/bus/mipi-dsi/devices/1a94000.dsi.0/uevent)
test -n "$alias"; echo "$alias"; modprobe -R "$alias"
test ! -e /boot/initramfs.permanent01-new; test ! -e /boot/extlinux/extlinux.conf.permanent01-new
install -m 644 "$b/generated-final/initramfs" /boot/initramfs.permanent01-new
mv /boot/initramfs.permanent01-new /boot/initramfs
mv /etc/modprobe.d/tbx505x-display-probe-02.conf "$b/tbx505x-display-probe-02.conf.removed"
install -m 644 "$b/extlinux.new" /boot/extlinux/extlinux.conf.permanent01-new
mv /boot/extlinux/extlinux.conf.permanent01-new /boot/extlinux/extlinux.conf
printf '\nFINAL_BOOT_IDENTITIES\n'; sha256sum /boot/vmlinuz /boot/initramfs /boot/extlinux/extlinux.conf /boot/sdm429-lenovo-tbx505x.dtb
printf '\nFINAL_BLACKLIST_AUDIT\n'; grep -R -nE 'blacklist (msm|ubwc_config)' /etc/modprobe.d || :
printf '\nFINAL_BOOT_CONFIG\n'; cat /boot/extlinux/extlinux.conf
touch "$b/activated"
sync
echo 'PERMANENT_STATIC_ACTIVATION_PASS; NO_REBOOT_YET'
