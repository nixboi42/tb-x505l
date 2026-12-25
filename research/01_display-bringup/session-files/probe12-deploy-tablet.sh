#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ -c /dev/dri/card0 ]
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
ROOT=/root/tbx505x-display-probe-12-stock-phy
archive=/home/user/probe12-stock-phy-deployment.tar.gz
[ ! -e "$ROOT" ]
[ "$(sha256sum "$archive" | cut -d ' ' -f1)" = 11c83e453752030aa35c8fe9f7699b579cd5a9b4f7af10baaf55169da54448bf ]
sha256sum "$archive"
mkdir "$ROOT"
tar -xzf "$archive" -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-probe12-stock-phy"
cat /proc/sys/kernel/random/boot_id > "$ROOT/state/native-probe12-stock-phy/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
python3 tools/package.py
python3 tools/abi.py
sh tools/preflight.sh > state/native-probe12-stock-phy/preflight.txt 2>&1
cat state/native-probe12-stock-phy/preflight.txt
printf 'PROBE12_DEPLOYMENT_AND_PREFLIGHT_PASS\n'
