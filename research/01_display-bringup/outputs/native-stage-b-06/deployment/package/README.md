# display-probe-07

INSTRUMENTATION-ONLY BEHAVIORAL DELTA relative to accepted Probe-06. Preserve VCCA, DSI error propagation, Probe-05 clock workaround and prior useful traces. No rate/timing/flags/packetization/timeout/FIFO threshold/panel/FB/routing behavior fix.

Payload: reviewed DTB, unchanged reference UBWC and panel, new trace-only MSM. Module-only build. No Image/boot.img/kernel/initramfs/module-tree deployment. Source identity versus live kernel remains RELATED_SOURCE, not exact/proven identity.

Use only after a fresh baseline PASS, full package/ABI/preflight checks and confirmed off-tablet logging. One exact-path custom MSM insertion per boot. Do not unload/retry/fix/reboot after it until evidence is preserved and reviewed.
