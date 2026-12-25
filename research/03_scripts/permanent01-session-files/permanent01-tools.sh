#!/bin/sh
set -eu
mkinitfs --help
printf '\nPACKAGE_FILES\n'; apk info -L postmarketos-mkinitfs postmarketos-initramfs
printf '\nDEVICEINFO\n'; cat /usr/share/deviceinfo/deviceinfo
printf '\nBOOT_STORAGE\n'; losetup -a; lsblk -f; cat /sys/block/loop0/loop/backing_file
printf '\nINIT_MODULE_LOGIC\n'; grep -nE 'modprobe|modules|initramfs.load|udev' /usr/share/initramfs/init*.sh
printf '\nPANEL_SYSFS\n'; find /sys/bus -maxdepth 2 -iname '*dsi*'; find /sys/devices -name modalias -path '*dsi*' -exec sh -c 'echo "$1"; cat "$1"' sh {} \;
printf '\nAPK_BUILD_HOOK\n'; ls /etc/kernel* /etc/mkinitfs* /usr/share/kernel* 2>/dev/null || :
