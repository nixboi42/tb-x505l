#!/bin/bash
set -euo pipefail
out="$PWD/outputs/display-freeze-01/cleanup-regression-08"
src=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07/source
grep -R -n 'tbx_probe\|tbx07_clear_ops' "$src/drivers/gpu/drm/msm" --include='*.c' --include='*.h' > "$out/RESIDUAL_REFERENCES.txt"
grep -n -A25 -B5 '__FB_DEFAULT_DEFERRED_OPS_DRAW' "$src/include/linux/fb.h" > "$out/FB_MACRO.txt"
llvm-dwarfdump-22 --name=msm_dsi_host "$out/../cleanup-regression-07/msm.unstripped.ko" > "$out/working-host-DWARF.txt"
llvm-dwarfdump-22 --name=msm_dsi_host "$out/../build/msm.ko" > "$out/clean-host-DWARF.txt"
sed -n '1570,1760p' "$src/drivers/gpu/drm/msm/dsi/dsi_host.c" > "$out/ERROR_PATH_SOURCE.txt"
sed -n '1,105p' "$src/drivers/gpu/drm/msm/msm_fbdev.c" > "$out/FBDEV_SOURCE.txt"
grep -n 'devm_kzalloc\|INIT_WORK\|spin_lock_init\|mutex_init' "$src/drivers/gpu/drm/msm/dsi/dsi_host.c" > "$out/HOST_INITIALIZATION.txt"
