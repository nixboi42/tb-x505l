# Entire source-delta audit

Compared every source file byte against accepted Probe-10, excluding Git administrative files; see source-audit.json. Exact path set preserved. Only dsi/phy/dsi_phy_12nm.c may differ. Tracked baseline patch is byte-identical because the custom PHY is untracked in the accepted checkout.

The source delta is exactly three timing literals, their explanatory comment, and one compact read-only pre-video trace. HS0STATE 0x50->0x05, TRAILSTATE 0x90->0x09, REQSTATE 0x70->0x07. Existing OR masks unchanged; writes become 0x85, 0x49, 0x07. No clock-lane or exit-state changes.

No other register writes, order changes, return changes, waits/timeouts/sleeps, clock operations, OPP changes, IRQ clearing/masking, PLL analog programming, panel commands, lane configuration, packetization, mode flags, porches, framebuffer or video-start logic changed. Existing lightweight instrumentation remains untouched.

Instrumentation side effect: three ordinary MMIO readbacks and one printk at the existing PHY enable boundary after the existing wmb and analog_on trace. No new loop or delay. Small bounded logging latency acknowledged; no register writes or altered control flow. Readback registers are configuration registers, not clear-on-read status registers.
