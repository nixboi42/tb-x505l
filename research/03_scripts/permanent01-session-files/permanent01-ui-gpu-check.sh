#!/bin/sh
set -eu
printf 'BOOT_ID='; cat /proc/sys/kernel/random/boot_id
printf '\nPHOC_BOOT_LOG\n'; journalctl -b _COMM=phoc --no-pager
printf '\nGPU_IDENTITY\n'; head -n 55 /sys/kernel/debug/dri/1/gpu
printf '\nLIVE_MODULE_BUILD_IDS\n'
for n in msm ubwc_config panel_inx_ili9881c_800p; do
 for s in /sys/module/"$n"/notes/.note*; do [ ! -f "$s" ] || { sha256sum "$s"; od -An -tx1 "$s"; }; done
done
printf '\nRECENT_DMESG\n'; dmesg | tail -n 65
