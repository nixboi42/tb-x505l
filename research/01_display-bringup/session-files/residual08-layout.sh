#!/bin/bash
set -euo pipefail
out="$PWD/outputs/display-freeze-01/cleanup-regression-08"
llvm-dwarfdump-22 --name=msm_dsi_host --show-children "$out/../cleanup-regression-07/msm.unstripped.ko" > "$out/working-host-members.txt"
llvm-dwarfdump-22 --name=msm_dsi_host --show-children "$out/../build/msm.ko" > "$out/clean-host-members.txt"
grep -R -n 'tbx_probe' /home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07/objects-subtract07 --include='*.cmd' > "$out/HEADER_COMPILE_REFERENCES.txt" || :
