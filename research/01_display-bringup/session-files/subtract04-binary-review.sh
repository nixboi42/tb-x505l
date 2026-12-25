#!/bin/bash
set -euo pipefail
module=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-04/objects-subtract04/msm.ko
if llvm-nm-22 "$module" | grep -E 'tbx07_|tbx08_|tbx09_|tbx10_|msm_fbdev_tbx'; then
    printf 'UNEXPECTED_SET_A_RUNTIME_SYMBOL\n'; exit 1
fi
llvm-nm-22 "$module" | grep -E 'tbx04_|msm_fbdev_defio_(fillrect|copyarea|imageblit)'
if strings "$module" | grep -E 'stage=(packet|packet_result|packet_timeout|xfer|xfer_pm|xfer_rate|xfer_enable|irq) '; then
    printf 'UNEXPECTED_B1_LOG_STRING\n'; exit 1
fi
strings "$module" | grep -E 'TBX505X_TRACE:.*(power_pm|power_rate|power_enable|hooks|pll|vcca)'
printf 'B1_BINARY_GATE_PASS\n'
