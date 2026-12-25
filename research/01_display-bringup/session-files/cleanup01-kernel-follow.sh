#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-regression-control-01
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
exec journalctl -b -k -f --no-pager -o short-monotonic
