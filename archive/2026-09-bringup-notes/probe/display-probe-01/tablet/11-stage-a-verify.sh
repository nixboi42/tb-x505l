#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
if ! verify_payload_hashes || ! verify_package_sums >/dev/null || ! no_forbidden_payload; then
    fail 'package integrity or failed-Image exclusion check failed'
    rc=1
    printf 'STAGE_A_FAIL\n'
else
    if check_stage_a_state; then rc=0; else rc=$?; fi
fi
"$HERE/90-capture-everything.sh" || warn 'log capture failed'
exit "$rc"
