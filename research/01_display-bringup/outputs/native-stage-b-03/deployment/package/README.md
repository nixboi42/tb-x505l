# Lenovo TB-X505X display-probe-04

**INSTRUMENTATION-ONLY BEHAVIORAL DELTA.** This package is for one controlled native Stage B experiment. It contains the same reviewed DTB, custom UBWC module and custom panel module as display-probe-03, plus a newly built MSM module with bounded Probe-04 clock/RCG/DSI observation.

The MSM source retains the accepted VCCA fix, DSI error propagation and prior tracing. It adds no clock fix and changes no panel data, PHY programming, OPP policy, timeout, DMA operation or IRQ behavior.

The MSM artifact is not exact-source-identical to the live stock module; source correspondence remains `RELATED_SOURCE`.

Use only after the complete package validates against `SHA256SUMS`, the static ABI report passes, a clean Stage B boot is established, and the runtime preflight passes. Exactly one MSM insertion is permitted per boot.

This package contains no `Image` and no `boot.img`.
