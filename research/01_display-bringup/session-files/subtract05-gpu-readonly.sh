#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-provider-05
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$ROOT/state/expected-boot-id")" ]
[ "$(cat "$ROOT/state/msm-insmod.rc")" = 0 ]
printf 'INFORMATIONAL_GPU_SNAPSHOT_ONLY\n'
ls -l /dev/dri
printf '\nEXISTING_DMESG_MATCHES\n'
dmesg | grep -Ei 'adreno|msm_gpu|renderD128|iommu|devfreq|firmware' || :
