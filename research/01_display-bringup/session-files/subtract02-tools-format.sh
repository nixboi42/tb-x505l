#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
[ ! -e "$ROOT/state/expected-boot-id" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
# Formatting-only repair of CRLF introduced by host text generation.
# The preserved transfer archive retains the exact original helper bytes.
for f in "$ROOT"/tools/*.sh; do sed -i 's/\r$//' "$f"; done
sha256sum "$ROOT"/tools/*
sh "$ROOT/tools/baseline.sh"
