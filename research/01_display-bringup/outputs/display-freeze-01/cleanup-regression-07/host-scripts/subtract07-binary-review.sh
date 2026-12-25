#!/bin/bash
set -euo pipefail
module=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07/objects-subtract07/msm.ko
if llvm-nm-22 "$module" | grep -E 'tbx04|tbx_dsi_trace|register_kretprobe|enable_kprobe|tbx07_|tbx08_|tbx09_|tbx10_'; then exit 1; fi
if strings "$module" | grep -E 'stage=(provider |hook |hook_window |irq_snapshot |probe04_capture |packet |xfer )|dma_bytes_pre_kick'; then exit 1; fi
if strings "$module" | grep 'TBX505X_TRACE:'; then exit 1; fi
printf 'C2_OBSERVATIONS_ABSENT_BINARY_PASS\n'
