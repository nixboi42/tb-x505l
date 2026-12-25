# Precisely isolated post-PHY-enable group

Baseline: frozen Probe-12 full source archive SHA256 `a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2`; PHY source SHA256 `5e521b7bfa8511487e1b7379ad925a8025d14b9f2b5a0750d79b2d43afb70bdd`; MSM `fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba`; package `d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e`.

File `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c`, function `dsi_12nm_phy_enable` (starts frozen line590). Remove **only** the two complete dev_info statements at frozen lines623–626 and628–632, after the existing lane/timing writes and `wmb()` and before `return 0`. This is the exact single-boundary group recommended in cleanup-regression-01, not the broader collection of VCCA/PLL instrumentation.

|Frozen source operation|Category|Register offset from PHY base1a94400|Physical address|
|---|---|---|---|
|line625 `readl(base + DSIPHY_STAT0)`|REGISTER_READ|0x3e0|0x1a947e0|
|line626 `readl(base + DSIPHY_CTRL0)`|REGISTER_READ|0x3e8|0x1a947e8|
|line626 `readl(base + DSIPHY_SYS_CTRL)`|REGISTER_READ|0x3f0|0x1a947f0|
|lines623–626 dev_info, stage=analog_on|LOGGING|none|none|
|line630 `readl(base + HSTX_DATALANE_HS0STATE_TIM_CTRL)`|REGISTER_READ|0x1c8|0x1a945c8|
|line631 `readl(base + HSTX_DATALANE_TRAILSTATE_TIM_CTRL)`|REGISTER_READ|0x1cc|0x1a945cc|
|line632 `readl(base + HSTX_DATALANE_REQSTATE_TIM_CTRL)`|REGISTER_READ|0x1c0|0x1a945c0|
|lines628–632 dev_info, stage=stock_timing_pre_video|LOGGING|none|none|
|Device/id access and printf formatting for both statements|OTHER|none|none|

Six ordered `readl` operations and two logging invocations are removed. There are no separately invoked snapshot helpers, timestamp calls, sleeps/delays, loops, writes or explicit barriers inside this group. Normal logging internally obtains timestamps, but no driver-level ktime_get_ns call is removed. C does not specify the evaluation order of individual readl arguments within a logging call; the table is a source inventory, not a claimed precise read order.

**Explicit BARRIER removals: NONE.** The original `wmb()` immediately before the group (line622) remains unchanged. Architecture/MMIO accessor ordering or posted-write-readback effects intrinsic to the removed readl operations might matter; this is why the experiment does not replace the reads with a guessed delay or barrier.

Execution-time reduction: UNKNOWN in ns/us/ms. Original and control log emission timestamps do not bracket entry/exit of this function/block and logging may have deferred/scheduled effects. The experiment removes exactly six MMIO access costs plus two dev_info argument/formatting/emission costs and their possible scheduling/ordering consequences. No fabricated latency estimate or causal attribution to printk alone.

Retain all functional PHY timing writes05/09/07 (encoded85/49/07), all VCCA and PLL logs/callbacks/lock polling, OPP behavior, PM/error handling, panel commands/waits, clocks/mode/packetization, pre-interface/command/IRQ tracing, kprobes, timers/workqueue and framebuffer sampling. No clean-tree behavior is imported.
