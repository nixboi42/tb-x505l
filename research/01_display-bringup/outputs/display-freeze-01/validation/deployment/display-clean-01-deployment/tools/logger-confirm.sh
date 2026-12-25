#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
guard_base
[ ! -e "$STATE/logger-confirmed.flag" ]
set -C; date -Iseconds > "$STATE/logger-confirmed.flag"; set +C
sync
