#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-b1-04
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
tar -czf - -C "$ROOT" state
