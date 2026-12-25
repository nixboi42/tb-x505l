#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ "$(uname -r)" = 7.1.3-msm89x7 ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ -c /dev/dri/card0 ]
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
printf 'SSH_STABILITY_READ_ONLY_PASS\n'
