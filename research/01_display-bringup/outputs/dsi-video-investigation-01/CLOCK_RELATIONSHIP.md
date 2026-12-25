# Hardware programming versus nominal CCF rates

Accepted source anchors: custom `dsi_phy_12nm.c:vco_set_rate()/pll_12nm_register()`, `drivers/clk/qcom/gcc-msm8953.c` byte0/pclk0 definitions and parent maps, `clk-rcg2.c:calc_rate()`. Evidence: existing Probe-06 command-boundary PLL/RCG traces plus final clock summary. No broad clock investigation restarted; the Probe-05 workaround remains untouched.

Live PLL loop0=0x25, loop1=0x5 gives quarter multiplier0x25+(0x5<<6)=357. At19.2MHz reference, VCO=19.2MHz*357/4=**1713.6MHz**. VCO_CTRL0x61 agrees with programmed /8 post-mux; PLL_CTRL0x45 agrees with GP selector2=/4; source writes raw5 to SSC9 for pixel /6. Thus byte=VCO/8/4=**53.55MHz**, pixel=VCO/4/6=**71.4MHz**, lane bitrate=byte*8=**428.4Mbps**. These are not per-lane1.7136Gbps: that is aggregate over four lanes.

Live pixel RCG CMD0, CFG0x100: source selector1=DSI0PLL, HID0 bypass, mode0 bypasses M/N even though raw M1/Nff/Dff remain. Live byte RCG CMD0, CFG0x101: source selector1=DSI0PLL_BYTE, HID1 ->divide1 by `2/(HID+1)`; no M/N. Both therefore pass their respective PHY-derived parents. GCC branch clocks do not add a programmed fractional ratio. MDP processing/core clock (e.g.80MHz) is not the display pixel timing clock.

This is substantially stronger than CCF get_rate alone: loop divider and key RCG/mux registers were read back. **Limit:** SSC9 pixel divider was written in the accepted source but not captured in existing raw traces; fixed /4 byte divider is source topology, not an independent oscilloscope measurement. Other controller or analog timing faults remain possible. CCF VCO recalc can use a cached value; the loop-register calculation avoids relying on that cache.

The source configures5000ppm/31.5kHz down-spread SSC. Its actual enable/divider readbacks and waveform were not captured. Nominal rates above must not be called time-invariant measured electrical rates. If the intended0.5% down-spread is effective, VCO/pixel/byte move together; ratio remains3/4 and rounding drift remains zero. Independent reference error likewise scales both. Do not confuse nominal clock error relative to60Hz with FIFO producer/consumer drift.

Numerically: both requested clocks round upward by0.0294204%; byte/pixel=0.75 exactly. Capacity minus24bpp-equivalent production over a whole904pixel line:2712-3*904=**0bytes/line**, and0bytes/frame. Active-pixel payload equivalently2400bytes supplied and2400bytes of ideal wire capacity during800pixel clocks. That **does not include protocol overhead**; see BANDWIDTH_ANALYSIS for the real scheduling constraint.

Final rates and existing snapshots show no recurrence of stuck pixel UPDATE. Video snapshots carry CLK_STATUS0x47cf, including video-PCLK active and no PLL_UNLOCKED bit16. PLL STAT0 lock was observed in adjacent command/enable traces; it was not sampled at every video sub-frame. No evidence establishes a0.0294% differential drift or a clock-rate change at overflow onset.
