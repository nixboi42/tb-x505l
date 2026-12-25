#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
ROOT=/root/tbx505x-display-probe-12-stock-phy
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
sha256sum "$ROOT/package/payload/modules/"*.ko "$ROOT/package/payload/dtb/"*.dtb
printf 'PRE_REBOOT_GATE_PASS '; date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
