#!/bin/sh
set -eu
printf 'PERMANENT_AUDIT_START '; date -Iseconds
uname -a
cat /proc/sys/kernel/random/boot_id /proc/cmdline /proc/modules /proc/fb
ls -la /dev/dri /sys/class/drm
printf '\nBOOT_MOUNTS\n'; cat /proc/mounts
printf '\nBOOT_CONFIG\n'
for f in /boot/extlinux/extlinux.conf /etc/fstab /etc/deviceinfo /etc/postmarketos-release /etc/os-release; do
 [ ! -f "$f" ] || { printf '\nFILE %s\n' "$f"; cat "$f"; }
done
printf '\nBOOT_FILES\n'; find /boot -maxdepth 3 -type f -exec ls -l {} \;
printf '\nMODPROBE_CONFIG\n'
for d in /etc/modprobe.d /lib/modprobe.d /usr/lib/modprobe.d /run/modprobe.d /etc/modules-load.d; do
 [ ! -d "$d" ] || find "$d" -type f -exec sh -c 'echo FILE "$1"; cat "$1"' sh {} \;
done
[ ! -f /etc/modules ] || cat /etc/modules
printf '\nCANONICAL_MODULES\n'
for m in msm ubwc_config panel-inx-ili9881c-800p; do
 modinfo "$m"
 p=$(modinfo -n "$m"); ls -l "$p"; sha256sum "$p"
done
printf '\nMODULE_DUPLICATES\n'
find /lib/modules/7.1.3-msm89x7 -type f \( -name '*msm.ko*' -o -name '*ubwc*.ko*' -o -name '*inx*ili9881*.ko*' \) -exec ls -l {} \;
printf '\nTOOL_PATHS\n'
for tool in mkinitfs lsinitramfs depmod modprobe modinfo cpio gzip zstd lz4; do command -v "$tool" || :; done
printf '\nINITRAMFS_PACKAGES\n'; apk info | grep -E 'initramfs|mkinitfs|postmarketos|linux-msm|kmod' || :
printf '\nINITRAMFS_CONFIG\n'
for d in /etc/mkinitfs /etc/postmarketos-mkinitfs /usr/share/mkinitfs /usr/share/postmarketos-mkinitfs; do
 [ ! -d "$d" ] || find "$d" -maxdepth 3 -type f -exec sh -c 'echo FILE "$1"; cat "$1"' sh {} \;
done
printf '\nMKINITFS_ENTRY\n'
p=$(command -v mkinitfs || :)
if [ -n "$p" ]; then ls -l "$p"; apk info -W "$p" || :; head -n 100 "$p"; fi
printf '\nDISPLAY_MODALIASES\n'
for f in /sys/bus/platform/devices/*display*/modalias /sys/bus/platform/devices/*dsi*/modalias /sys/bus/platform/devices/*phy*/modalias /sys/bus/mipi-dsi/devices/*/modalias; do
 [ ! -r "$f" ] || { printf '%s ' "$f"; cat "$f"; }
done
printf '\nBOOT_HASHES\n'
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz-msm89x7 /boot/initramfs-msm89x7 /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb
printf '\nKERNEL_LOG_BEGIN\n'; dmesg; printf '\nKERNEL_LOG_END\n'
printf 'PERMANENT_AUDIT_END '; date -Iseconds
