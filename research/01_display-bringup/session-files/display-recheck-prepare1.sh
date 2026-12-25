#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
RUN_ID=display-only-recheck-01-boot1
export RUN_ID
boot=$(cat /proc/sys/kernel/random/boot_id)
[ "$boot" != <UUID> ]
[ -f "$ROOT/state/display-only-recheck-01-control/boot1-reboot-attempted" ]
[ ! -e "$ROOT/state/$RUN_ID" ]
mkdir "$ROOT/state/$RUN_ID"
printf '%s\n' "$boot" > "$ROOT/state/$RUN_ID/expected-boot-id"
sh "$ROOT/tools/preflight.sh" > "$ROOT/state/$RUN_ID/preflight.txt" 2>&1
cat "$ROOT/state/$RUN_ID/preflight.txt"
printf 'DISPLAY_RECHECK_FRESH_BASELINE_PASS boot=%s\n' "$boot"
