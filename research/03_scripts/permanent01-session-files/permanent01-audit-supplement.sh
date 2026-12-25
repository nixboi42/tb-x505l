#!/bin/sh
set -eu
printf 'AUDIT_SUPPLEMENT_START '; date -Iseconds
printf '\nTOOL_PATHS\n'
for tool in mkinitfs lsinitramfs depmod modprobe modinfo cpio gzip zstd lz4 file; do command -v "$tool" || :; done
printf '\nINITRAMFS_PACKAGES\n'; apk info | grep -E 'initramfs|mkinitfs|postmarketos|linux-msm|kmod' || :
printf '\nINITRAMFS_CONFIG\n'
for d in /etc/mkinitfs /etc/postmarketos-mkinitfs /usr/share/mkinitfs /usr/share/postmarketos-mkinitfs; do
 [ ! -d "$d" ] || find "$d" -maxdepth 3 -type f -exec sh -c 'echo FILE "$1"; cat "$1"' sh {} \;
done
printf '\nMKINITFS_ENTRY\n'
p=$(command -v mkinitfs || :)
if [ -n "$p" ]; then
 ls -l "$p"; apk info -W "$p" || :
 if [ "$(head -c 2 "$p")" = '#!' ]; then sed -n '1,180p' "$p"; else file "$p" || :; fi
fi
printf '\nMODULE_DUPLICATES_AND_PANEL_HIERARCHY\n'
find /lib/modules/7.1.3-msm89x7 -type f \( -name '*msm.ko*' -o -name '*ubwc*.ko*' -o -name '*inx*ili9881*.ko*' \) -exec ls -l {} \;
ls -ld /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/panel /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/panel/msm89x7-generated || :
printf '\nBOOT_HASHES\n'
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
printf '\nACTIVE_DEVICE_TREE\n'
tr '\0' '\n' </sys/firmware/devicetree/base/compatible
tr '\0' '\n' </sys/firmware/devicetree/base/model
printf '\nDISPLAY_MODALIASES\n'
for f in /sys/bus/platform/devices/*display*/modalias /sys/bus/platform/devices/*dsi*/modalias /sys/bus/platform/devices/*phy*/modalias /sys/bus/mipi-dsi/devices/*/modalias; do
 [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
done
printf '\nBOOT_CAPACITY\n'; df -h /boot /; ls -l /boot
printf '\nINITRAMFS_MAGIC\n'; od -An -tx1 -N32 /boot/initramfs
printf 'AUDIT_SUPPLEMENT_END '; date -Iseconds
