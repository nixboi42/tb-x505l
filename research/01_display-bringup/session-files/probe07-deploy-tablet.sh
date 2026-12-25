#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ -c /dev/dri/card0 ]
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
ROOT=/root/tbx505x-display-probe-07-native-06
archive=/home/user/probe07-native06-deployment.tar.gz
[ ! -e "$ROOT" ]
[ "$(sha256sum "$archive" | cut -d ' ' -f1)" = be60cafa3129513333ed7aca7231a94c08963d58a070901bdf1d913c27c25d94 ]
sha256sum "$archive"
mkdir "$ROOT"
tar -xzf "$archive" -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-06"
cat /proc/sys/kernel/random/boot_id > "$ROOT/state/native-stage-b-06/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
python3 tools/package.py
python3 tools/abi.py
sh tools/preflight.sh > state/native-stage-b-06/preflight.txt 2>&1
cat state/native-stage-b-06/preflight.txt
printf 'PROBE07_DEPLOYMENT_AND_PREFLIGHT_PASS\n'
