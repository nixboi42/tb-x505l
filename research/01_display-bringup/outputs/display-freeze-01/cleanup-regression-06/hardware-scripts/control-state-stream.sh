#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-c1-06
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
tar -czf - -C "$ROOT" state
