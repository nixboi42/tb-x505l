#!/bin/bash
set -euo pipefail
module=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-03/objects-subtract03/msm.ko
if llvm-nm-22 "$module" | grep -E 'tbx07_|tbx08_|tbx09_|tbx10_|msm_fbdev_tbx'; then
    printf 'UNEXPECTED_SET_A_RUNTIME_SYMBOL\n'; exit 1
fi
llvm-nm-22 "$module" | grep -E 'tbx04_|msm_fbdev_defio_(fillrect|copyarea|imageblit)'
printf 'CORRECTED_SET_A_BINARY_GATE_PASS\n'
