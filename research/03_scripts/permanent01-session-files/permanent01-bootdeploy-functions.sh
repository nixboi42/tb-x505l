#!/bin/sh
set -eu
cat /usr/share/boot-deploy/boot-deploy-functions.sh
printf '\nLOCAL_BOOTDEPLOY_CONFIG\n'; find /etc/boot-deploy /usr/share/boot-deploy -maxdepth 2 -type f 2>/dev/null | head -n 30
printf '\nDEBUG_SHELL_IMPLEMENTATION\n'; sed -n '1060,1245p' /usr/share/initramfs/init_functions.sh
