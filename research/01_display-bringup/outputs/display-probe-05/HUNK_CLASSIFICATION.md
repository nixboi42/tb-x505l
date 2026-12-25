# Probe-05 static safety review

Reviewed source delta relative to the accepted Probe-04 dsi_host.c:

1. Disable helper signature and optional OPP-drop body: BEHAVIORAL_CLOCK_EXPERIMENT. Only the zero-rate OPP call is conditional. All four disable/unprepare calls remain unconditional and in the same order.
2. Public 6G disable wrapper: BEHAVIORAL_CLOCK_EXPERIMENT support. Calls helper with false; normal power-off and failure unwind retain ordinary cleanup.
3. packet_result print after DMA TX: TRACE_ONLY. Bounded to the first 256 messages, plus failures. Read-only process-context reporting; result is not changed.
4. xfer_restore routing: BEHAVIORAL_CLOCK_EXPERIMENT. Restricted to powered host0 on lenovo,tbx505x with the exact 6G callback. Other callers and machines use ordinary cleanup.

No other source delta is authorized. Provider/IRQ/DMA/PHY trace source files must compare byte-identical to Probe-04 before build.

Safety properties checked directly in the edited source:

- No added GCC MMIO write, manual UPDATE manipulation, rate request, or parent change.
- No added enable/prepare/get operation; existing per-transfer disable/unprepare and runtime-PM put remain balanced.
- No added wait, sleep, delay, retry, or timeout change.
- Packet data, DMA paths, IRQ masking/acknowledgment, and PHY programming remain byte-identical outside the observational packet_result line.
- msm_dsi_host_power_off still calls the public 6G callback, which always drops the OPP vote, then releases baseline link clocks and runtime PM. Power-on failures also retain their original OPP cleanup.
- Active-host OPP retention increases vote lifetime only; it adds no clock reference and does not bypass a required OPP increase or change the existing rate setup.
- Existing deferred/bounded kprobes remain observational and unchanged.

All behavioral hunks implement the single authorized OPP retention experiment. No unexpected behavioral hunk exists.

PROBE05_STATIC_SOURCE_PASS
