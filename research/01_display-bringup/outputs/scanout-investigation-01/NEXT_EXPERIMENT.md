# Decision and next experiment design

**A — INSTRUMENT SCANOUT ONLY.** Design only; no source change, build, transfer or hardware operation performed or authorized by this report. A future run requires separate authorization and review. No B/C/D behavioral fix has a proven exact defect. E is not selected because no system-failure mechanism is established; include an independent health stream as a diagnostic control.

## Ranked remaining domains

Confidence refers to a domain being the primary explanation, not certainty that it was measured. The first three form an unresolved leading group rather than a forced winner.

| Rank | Domain | Evidence for | Evidence against / limiting evidence | Confidence |
|---:|---|---|---|---|
| 1, tied | MDP5_SCANOUT (actual DPU implementation) | Visible pixels absent; no source-fetch/mixer/CTL/INTF/frame measurements | KMS registered; no current-run timeout/fetch fault captured; healthy scanout not excluded | Medium-low |
| 1, tied | DSI_VIDEO_ENGINE | Command engine works while image absent; no post-panel pixel flow evidence | Video enable/clock bits already set; no sampled early video FIFO error; missing post-start measurements | Medium-low |
| 1, tied | DRM_ATOMIC_STATE | No active object/routing/first-commit result snapshot; source must cross panel-prepare into flush/start | fbdev and panel activity show substantial initialization; no atomic-check rejection captured | Medium-low |
| 4 | FRAMEBUFFER_FBDEV | VIRTFB contract warning; no actual contents/address/stride capture | Concrete warning branch continues writing; valid GEM vmap path, successful fbdev registration | Low-medium |
| 5 | VBLANK_IRQ | Video completion depends on distinct display VSYNC path; not captured | No Probe-05 timeout; old Probe-04 errors cannot establish current IRQ failure | Low |
| 6 | PANEL_TIMING | Successful commands do not validate pixel sampling/porches/flags | Single plausible preferred mode; clock/rate/lane arithmetic consistent; no contrary timing measurement | Low |
| 7 | GPU_DEVFREQ | Repeated GPU warnings; dummy supply messages | Warning is statistics accounting, GPU distinct from display, fbcon can render on CPU; no reset/job/power fault | Low |
| 8 | SYSTEM_STABILITY | SSH ultimately unavailable; missing later state | Kernel/log path alive through509.436657; no terminal kernel fault or failure origin captured | Unknown/low as display cause; independent risk |
| 9 | OTHER | IOMMU/address visibility, memory/bus votes or physical link reception remain untested | No current IOMMU fault or decisive alternative evidence | Low/unspecified |

Do not rank the old command-clock failure as unsolved. Retaining its workaround provides the known-good command control for the next pixel-path measurement.

## Clock workaround reassessment

Keep Probe-05 behavior. dsi_host.c:593–617 skips OPP0 only for the powered TB-X505X host0 per-command restore path at2363–2368. Escape, pixel, byte-interface and byte disable/unprepare remain unconditional and ordered; runtime-PM put remains. No extra prepare/enable/get or accumulated refcount was added.

Measured first-two-command counts are2 during nested transfer and1 between commands; PM usage2 during transfer and1 between. Pixel71.4 MHz/byte53.55 MHz/VCO1.7136 GHz remain stable, UPDATE0 and PLL locked. These directly support the command fix, not long-term thermal safety.

Normal host power-off still calls public dsi_link_clk_disable_6g with retain_opp=false, drops OPP vote and releases baseline clock/PM/regulator state. Power-on failure cleanup retains normal vote removal. These cleanup paths were checked statically; no post-probe poweroff was exercised. Their future correctness must not be represented as hardware-tested.

Retained performance votes may increase active-host rail/bus power and heat even though command references are balanced. No temperature/current/battery/rail history at SSH loss was captured, so overheating, brownout or shared-domain impact is neither proven nor excluded. Nothing links vote retention to a later GPU statistics warning or network loss. Keep it for this diagnostic, capture power/thermal control data, and do not promote it to final power-management policy yet.

## Minimal instrumentation plan

Use actual `disp/dpu1` path and MSM8937 catalog. Maintain existing VCCA fix, DSI error propagation, OPP workaround, panel sequence, PHY programming, timeouts, rates, ordering and IRQ clearing/masking unchanged.

Every trace uses TBX505X_TRACE, embedded monotonic nanoseconds, boot ID in host metadata and a commit/CRTC/encoder/plane/FB identity. Cap detailed output to the first modeset and first2–3 natural VSYNC callbacks, plus the first error. Prefer roughly100 compact lines maximum, not per-frame logging or another211-packet register dump. Aggregate subsequent counts. Do not add sleeps, busy polling, tests, state transitions or timing changes.

| Boundary | Required observation |
|---|---|
| Fbdev allocation completed | fb_info flags/state, actual geometry/bpp/channel layout/stride/size, mapping kind, GEM flags and display IOVA |
| Commit-tail entry | Old/new connector/encoder/CRTC/plane IDs, active/enable, mode/adjusted_mode, FB format/modifier/pitch/offset, src/dst/zpos/alpha, selected SSPP/LM/CTL/INTF |
| Plane address/format programming | Actual address/stride/format/rectangle intent and readback, BO/IOVA match; no new writes |
| Host video enable | DSI CTRL/VID_CFG/timing and host mode/flags/lanes; host enable result |
| Panel prepare return /29 completion | Result and timestamp; compact DSI clock/status/FIFO/PHY snapshot |
| Encoder atomic enable exit | Physical encoder state and selected blocks; CTL/LM route, video timing config |
| CTL flush and post-kickoff | Software submitted mask, FLUSH readback, INTF timing before/after existing enable; DSI state |
| First2–3 display IRQs | Parent/core entry counters, pre-mask status and enable mask from existing reads, VSYNC27/underrun26, callback/vblank/pending counts |
| Existing wait completion or first timeout | Signed return, CTL_FLUSH, INTF counts/enable, DSI video/FIFO/error state, encoder/CRTC pending state |
| First fbcon imageblit/damage | Existing wrapper context: CPU/PID, flags, bounds/format, valid mapping, tiny glyph-region byte sample before/after; no new rendering |

Trace built-in sys_imageblit context through the calling **MSM fbdev wrapper**, or a separately validated targeted observation mechanism; do not replace the stock kernel just for this warning. Maintain the original rendering and damage calls exactly. Safe reads only under existing protected lifetimes, with bounds/mapping checks. No arbitrary kernel-memory reads or whole-frame dumps.

### Required register set

Only active objects, no controller-wide dumps:

- SSPP: SRC_SIZE/XY, OUT_SIZE/XY, SRC0_ADDR, YSTRIDE, FORMAT, UNPACK, OP_MODE.
- LM: OP_MODE, OUT_SIZE and selected-stage blend/alpha; CTL's layer route.
- CTL: selected LAYER/TOP, submitted FLUSH mask/readback, existing START intent. No modern CTL_ACTIVE_CFG registers on this catalog.
- INTF1: TIMING_ENGINE_EN, CONFIG, HSYNC_CTL, VSYNC_PERIOD/PULSE, DISPLAY_H/V bounds, POLARITY, PANEL_FORMAT, COUNT_EN, FRAME_COUNT, LINE_COUNT and programmable-fetch value.
- Display top0: INTR_STATUS/INTR_EN, VSYNC27/underrun26, MDSS parent HW_INTR_STATUS from its existing handler and resolved Linux child IRQ counters. Preserve pre-clear observations; do not write or enable extra IRQs.
- DSI: CTRL, VID_CFG0/1, ACTIVE_H/V, TOTAL/HSYNC/VSYNC, STATUS0, FIFO_STATUS, INTR_CTRL, ACK/TIMEOUT/PHYERR, CLK_STATUS, lanes/HS/ULPS state. Account for6G io_offset4; record VID_PCLK_ACTIVE14 separately from CMD_PCLK_ACTIVE13.
- Keep existing compact VCCA/PLL lock/rate and clock/PM control evidence, without new PHY/clock programming.

Exact catalog bases/offsets are in MDP5_SCANOUT.md and DSI_VIDEO_STATE.md. Read counters at natural existing events; never add delays or enable count registers just to measure. Current catalog routine normally programs COUNT_EN3; a missing enable is itself useful read-only evidence.

## Preservation and hardware design, not execution

Before a future run, statically audit new traces as read-only, bounded and behavior-preserving; keep live ABI0x500/config/KCFI/vermagic/BTF basis. Preserve Probe-05 logs/snapshots if recoverable without a new experiment. Its current partially initialized boot must not be used for a second probe. Any future clean reboot/package deployment/module insertion needs explicit authorization.

For that authorized run: fresh baseline; one exact-path MSM attempt only; off-tablet kernel stream confirmed before insertion. Stream critical atomic/video/IRQ evidence directly rather than deferring it to a final SSH archive. Host receive timestamps and a separate lightweight uptime/boot-ID/network/battery/temperature heartbeat help distinguish display and system/network failure. These are future capture requirements, not commands run here.

No test-pattern injection or framebuffer writes are included in choice A. If needed afterward, a controlled known-content scanout test is a separately reviewed experiment, not covertly bundled into instrumentation.

## Decision criteria after that run

- Address/contents correct but no INTF start/count progress: display atomic/CTL/interface domain.
- MDP frames progress but DSI video state/FIFO fails: DSI video/handoff domain.
- Frames/raw VSYNC progress with missing mask/delivery/callback: IRQ integration domain.
- Frames/video healthy and framebuffer content wrong/unchanged: framebuffer/rendering domain.
- All digital stages and nonblack contents healthy: panel timing/physical reception, without assuming a panel fix.
- Explicit panic/stall/GPU reset/rail/thermal/network evidence: classify separately and stop.

After one future probe preserve, analyze, report and stop. No behavior patch, rebuild, retry, unload/reload, manual clock change or automatic recovery. This offline investigation stops now.
