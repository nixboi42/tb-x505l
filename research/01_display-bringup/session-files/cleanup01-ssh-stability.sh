#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-regression-control-01
date -Iseconds
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
cat /proc/sys/kernel/random/boot_id /proc/uptime
printf 'SSH_STABILITY_IDENTITY_PASS\n'
