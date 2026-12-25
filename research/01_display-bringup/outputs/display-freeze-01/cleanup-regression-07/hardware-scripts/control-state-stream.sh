#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-c2-07
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
tar -czf - -C "$ROOT" state
