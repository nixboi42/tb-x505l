# COUNTER_INCREMENTS_NOT_CAUSAL

Only tbx07_clear_ops++ in dsi_timeout_status and dsi_fifo_status removed. One file, two deleted lines. Field and zero-initialization retained unchanged. Full incoming source identity and git diff --check PASS.

DWARF: sizeof(msm_dsi_host)=0x238, counter offset0x228; every member offset equals cleanup-07. Binary gate: only dsi_host_irq instruction body differs after relocation masking,736→712 bytes, six counter instructions removed. Other function bodies unchanged; same functional register writes/barriers/error handling. ABI PASS: AArch64,7.1.3-msm89x7,this_module0x500,matching vermagic,KCFI init0x6fbb3035,MODVERSIONS disabled.

MSM SHA256: cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74

Package SHA256: 81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1

Boot:<UUID>. Fresh baseline/deployed package/ABI PASS. Dependencies, known-good UBWC, panel and exactly one MSM insertion rc=0. User: “Image, brightness/backlight and smoothness all work as before”. LCD, brightness/backlight and smoothness PASS; touch excluded.

Causal scope: increments were conditional nonzero timeout/FIFO bookkeeping within ERROR IRQ handling. Such paths can be reached during bring-up; actual incoming-baseline execution before historical startup divergence is not established. In this experiment the increments cannot execute because they are absent, yet display works. This does not identify which remaining difference matters or prove a counter-value effect. No new tracing/readbacks were added.

Remaining causal set: retained host field/layout; clean-only board/PHY-id guard/codegen; other non-executed/layout/compiler differences. Field not removed. No guard/delay experiment, second reboot, retry, unload/reload, clean patch or GPU work. Full logs/module/DRM/passive state and prior boot preserved off-tablet; verified evidence SHA256 in EVIDENCE_SHA256.txt. Stop.
