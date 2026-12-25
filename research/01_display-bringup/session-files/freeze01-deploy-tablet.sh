#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
archive=/home/user/display-clean-01-deployment.tar.gz
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ -c /dev/dri/card0 ]
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
[ ! -e "$ROOT" ]
[ "$(sha256sum "$archive" | cut -d ' ' -f1)" = 3da41cd6d33a110a22c7e353f0467abff09f5e830c1f0cfada8d56e1fad5b4b0 ]
mkdir "$ROOT"
tar -xzf "$archive" --strip-components=1 -C "$ROOT"
chown -R root:root "$ROOT"
find "$ROOT" -type d -exec chmod 755 {} +
find "$ROOT/package" -type f -exec chmod 644 {} +
chmod 644 "$ROOT/TOOLS.sha256"
chmod 755 "$ROOT"/tools/*
cd "$ROOT"
sha256sum -c TOOLS.sha256
python3 tools/package.py
python3 tools/abi.py
mkdir -p state/clean-first-boot
cat /proc/sys/kernel/random/boot_id > state/clean-first-boot/expected-boot-id
RUN_ID=clean-first-boot sh tools/preflight.sh > state/clean-first-boot/preflight.txt 2>&1
cat state/clean-first-boot/preflight.txt
printf 'CLEAN_DEPLOYMENT_AND_PREFLIGHT_PASS\n'
