#!/bin/bash
set -euo pipefail
module=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05/objects-subtract05/msm.ko
if llvm-nm-22 "$module" | grep -E 'tbx04_(entry|return|probes|arm|update)|register_kretprobe|unregister_kretprobe|enable_kprobe|disable_kprobe|tbx07_|tbx08_|tbx09_|tbx10_|msm_fbdev_tbx'; then
    printf 'UNEXPECTED_PROBE_OR_SET_A_SYMBOL\n'; exit 1
fi
if strings "$module" | grep -E 'stage=(provider |hook |hook_window |hook_missed |packet |packet_result |packet_timeout |xfer |xfer_pm |xfer_rate |xfer_enable |irq )'; then
    printf 'UNEXPECTED_REMOVED_TELEMETRY\n'; exit 1
fi
llvm-nm-22 "$module" | grep -E 'tbx04_(snapshot|events|irqs|irq_used|cleanup)|msm_dsi_tbx04_pll_trace|msm_fbdev_defio_(fillrect|copyarea|imageblit)'
strings "$module" | grep -E 'TBX505X_TRACE:.*(power_pm|power_rate|power_enable|pll_lock|vcca_enable|irq_snapshot|probe04_capture)'
printf 'PROVIDER_PROBES_REMOVED_SNAPSHOTS_RETAINED_BINARY_PASS\n'
