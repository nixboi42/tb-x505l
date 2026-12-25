#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-05-native-04-v2
STATE=$ROOT/state/native-stage-b-04
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ -f "$STATE/msm-attempted.flag" ]
[ "$(cat "$STATE/msm-insmod.rc")" = 0 ]
sh "$ROOT/tools/capture.sh" "$STATE/final-host-preservation"
sync
