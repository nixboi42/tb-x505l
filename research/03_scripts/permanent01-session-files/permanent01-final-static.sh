#!/bin/sh
set -eu
b=/root/tbx505x-display-permanent-01
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
test "$(sha256sum "$b/generated-final/initramfs" | cut -d' ' -f1)" = bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54
printf '\nKERNEL_IMAGE_LAYOUT\n'; file /boot/vmlinuz; od -An -tx1 -N64 /boot/vmlinuz
if [ "$(od -An -tx1 -N2 /boot/vmlinuz | tr -d ' \n')" = 1f8b ]; then gzip -dc /boot/vmlinuz | od -An -tx1 -N64; fi
printf '\nDISPLAY_DRIVER_BINDINGS\n'; ls -l /sys/bus/platform/drivers/*inx*/* /sys/bus/mipi-dsi/drivers/*inx*/* 2>/dev/null || :
printf '\nMODULE_UNIQUENESS\n'; find /lib/modules/7.1.3-msm89x7 -type f \( -name 'msm.ko*' -o -name 'ubwc_config.ko*' -o -name 'panel-inx-ili9881c-800p.ko*' \)
printf '\nLIVE_CONFIG_ABI\n'; zcat /proc/config.gz | grep -E 'CONFIG_(CFI|MODVERSIONS|DEBUG_INFO_BTF_MODULES)'
install -m 600 /home/user/permanent01-offline-restore.sh "$b/offline-restore.sh"
printf '\nBOOT_DIFF\n'
sed 's/ modprobe.blacklist=msm,ubwc_config$//' /boot/extlinux/extlinux.conf > "$b/extlinux.new"
diff -u /boot/extlinux/extlinux.conf "$b/extlinux.new" || test "$?" = 1
printf '\nROOT_BLACKLIST\n'; cat /etc/modprobe.d/tbx505x-display-probe-02.conf
sync
