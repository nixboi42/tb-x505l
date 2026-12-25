#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
archive=/home/user/display-clean-01-deployment.tar.gz
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ -c /dev/dri/card0 ]
[ -d "$ROOT" ]
[ ! -e "$ROOT/state" ]
[ "$(sha256sum "$archive" | cut -d ' ' -f1)" = 3da41cd6d33a110a22c7e353f0467abff09f5e830c1f0cfada8d56e1fad5b4b0 ]
cd "$ROOT"
tr -d '\r' < TOOLS.sha256 > TOOLS.lf.sha256
sha256sum -c TOOLS.lf.sha256
python3 tools/package.py
python3 tools/abi.py
mkdir -p state/clean-first-boot
cat /proc/sys/kernel/random/boot_id > state/clean-first-boot/expected-boot-id
RUN_ID=clean-first-boot sh tools/preflight.sh > state/clean-first-boot/preflight.txt 2>&1
cat state/clean-first-boot/preflight.txt
printf 'CLEAN_DEPLOYMENT_RESUME_AND_PREFLIGHT_PASS\n'
