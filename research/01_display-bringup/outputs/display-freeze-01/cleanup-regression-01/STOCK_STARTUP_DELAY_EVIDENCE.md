# Stock panel and PHY startup-race controls

## Panel: direct stock DT and closest downstream code

Recovered stock reset sequence is physical high1ms / low1ms / high10ms. The accepted GPIO is active-low and Linux logical0/1/0 with usleep_range1–2/1–2/10–11ms preserves those physical edges. Probe-12 and clean panel sources are byte-identical.

STOCK_ON_COMMANDS.json descriptor waits: page2 `07 00`120ms, page0 sleep-out `11 00`60ms, display-on `29 00`10ms. Linux has msleep120,msleep60,usleep_range10000–11000 at those same boundaries. Closest downstream mdss_dsi_host.c lines1880–1920 submits DMA and applies `dchdr->wait * 1000` through usleep_range (subject to its video-busy wait condition). No missing stock 60/120/10ms delay was found. Off waits20/120ms are retained but are not exercised in this control.

Stock also records qcom,mdss-dsi-post-init-delay=1ms. The closest parser copies it into pinfo->mipi.post_init_delay, but the locally captured caller sources do not establish the complete use/phase of this field. There is no separately named 1ms post-init wait in the Linux generated panel; it already waits10–11ms after the last display-on command. **Absent separate field handling is a static discrepancy, not proof of a missing mandatory interval or clean-only regression.** Probe-12 has the same panel implementation and successful display-on→interface capture11.525ms. Do not add1ms here.

Stock LP DCS backlight differs from the existing Linux brightness callback's temporary HS/LPM flag manipulation, but that callback is identical in both versions. Original Probe-12 contains a read-brightness transaction during sleep-out waiting and initial brightness160; clean recheck sampled40. This environmental difference must remain visible when interpreting the control. No injected setter/getter is authorized for this control.

## PHY: retained waits versus removed incidental latency

The full register-write/wmb/udelay/ndelay/readl_poll_timeout_atomic sequence is unchanged. Operational PLL prepare retains5us,50us and15us-poll/1000us-timeout lock check; disable/unprepare contain their same barriers; rate-set/program writes are unchanged. PHY retains the500ns lane-related waits. VCCA bulk-enable/PM and error unwind are unchanged. Correct timing bytes05/09/07 and actual writes85/49/07 remain unchanged.

Removed observations occur immediately after VCCA enable, before/after VCO programming, after PLL lock, after analog enable/readback, before interface timing and during first frames. They may introduce settling time, posted-write readback ordering and IRQ/scheduling differences, but clean logs cannot quantify those intervals. Probe-12's PLL/VCCA logs lack embedded event nanoseconds, so journal-to-embedded arithmetic is unsafe. No omitted explicit PHY settling delay is established from these data. No PHY timing, clock, panel or source change is made.
