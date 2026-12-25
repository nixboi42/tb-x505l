#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
date -Iseconds
printf '<6>TBX505X_STAGE_B_PROBE12_PROBE12_PRE_PROBE_MARKER\n' > /dev/kmsg
printf 'PROBE12_PRE_PROBE_MARKER_SENT\n'
