#!/bin/sh
set -eu
boot-deploy --help || :
printf '\nBOOT_DEPLOY_SOURCE\n'; command -v boot-deploy; file /usr/bin/boot-deploy /usr/sbin/boot-deploy 2>/dev/null || :
p=$(command -v boot-deploy); head -n 260 "$p"
printf '\nUSB_RECOVERY_OPTIONS\n'; grep -nE 'mass.storage|mass_storage|debug.shell|telnet|serial|usb.*storage' /usr/share/initramfs/init*.sh
printf '\nBOOT_IMAGE_TOOL\n'; command -v mkbootimg || :; apk info -L boot-deploy
printf '\nBOOTLOADER_STRINGS\n'; strings /boot/lk2nd.img | grep -E 'oem |partname|read|write|fsboot|fastboot|mass|ums|extlinux|userdata' | head -n 80
