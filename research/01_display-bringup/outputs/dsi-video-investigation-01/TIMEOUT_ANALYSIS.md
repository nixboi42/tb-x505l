# HS transmit timeout: identity known, causal role unknown

The supplementary primary bit mapping is in STATUS_DECODE. It identifies high-speed forward transmission timeout, not peripheral-response/BTA timeout, LP receive timeout, or a software command-DMA completion timeout.

Local `dsi.xml` defines HS_TIMER_CTRL at adjusted 0x0b8 (physical 0x1a940bc): HS_TX_TO bits0..15, TIMER_RESOLUTION16..19, HS_TX_TO_STOP_EN28. LP_TIMER_CTRL at physical0x1a940b8 separately defines LP_RX_TO and BTA_TO. The accepted `dsi_host.c` does **not** program either timer control. Probe-06 did not sample them. Consequently the live timeout threshold, resolution, stop-control state, and initialization provenance are unknown.

Qualcomm's [downstream host initialization](https://android.googlesource.com/kernel/msm/%2B/android-7.1.0_r0.2/drivers/video/msm/mdss/mdss_dsi_host.c) explicitly programs HS_TIMER_CTRL=0x3fd08 and describes an escape-clock-based HS timer. This is a generic vendor-driver comparison, not the captured TB-X505X value. The comment's printed 0x3f08 differs from the write's low16=0xfd08; do not calculate a precise timeout duration from that comment. Local definitions do not specify resolution encoding or the exact internal start/reload/reset edges. Those events therefore remain UNKNOWN rather than being borrowed from a different DSI IP implementation.

Normal functional expectation is that HS transmission progress/end avoids or satisfies this watchdog; the exact eligible HS state and reset event require controller documentation or measurement. Clearing the latched status in the error handler is separate from satisfying/reloading the timer.

Evidence: timeout=0 at host enable, before input enable, first VSYNC, after enable and flush-wait success. Timeout=1 at second VSYNC and frame8. FIFO overflow first appears in the same second-VSYNC sample. See CALCULATIONS.json for kernel monotonic-ns onset bounds; do not use journal-rendered printk timestamps as precise MMIO times.

Classification: **UNKNOWN primary versus consequence**, medium confidence association with the first running video frame. Old command residue is less likely because the last clean sample is after panel commands and scanout start. A latent timer armed earlier, improperly initialized threshold, continuous HS watchdog expiry, transient lane stall, or overflow-caused transmission problem remain possible. Sticky persistence alone cannot distinguish them. No counter-current register, threshold readback, or first-assertion ordering was captured.
