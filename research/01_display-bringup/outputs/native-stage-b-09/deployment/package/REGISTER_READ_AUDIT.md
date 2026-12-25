# Probe-10 HS-window model: static audit before instrumentation

Accepted basis: `/home/user/tbx505x/session-2026-09-27/dsi-video-build-09/source`; source identity RELATED_SOURCE, not proven exact stock identity. Probe-09 MSM ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29; package e0180c0392c2f72cc903759ea2a9e61eb7333ee2ecb11a7404f2078cf2302c2f; evidence 1db7c3d704a83fe9694c733b84a7539bbaa0ab2f834803a8cbcfb64b122e88cd. All three rehashed before this audit. Parent tracked diff SHA256 f896f39b9762d91913e1b52a3dd5dc7f3f0f105e8c18eb16353651fd92261d7b.

## PROVEN_FROM_SOURCE (programming, not silicon scheduling)

Local `drivers/gpu/drm/msm/dsi/dsi_host.c`: dsi_ctrl_enable selects burst traffic, RGB888 and horizontal stop policies independently; dsi_timing_setup assigns hsync origin zero, active start htotal-hsync_start=58, end=858, total-1=903. CTRL selects four enabled lanes/video engine. EOT append configured. Noncontinuous clock mode skips software forced continuous-HS request. Uncompressed video programs timing/configuration, not explicit packet WC/chunk/null/deadline. Command-mode word-count/null and DSC controls are not ordinary RGB-video controls. Byte rate calculation uses pixel*bpp/(8*lanes), without packet or burst deadline overhead; retained rounded pair is 71.4/53.55 MHz.

Local `disp/dpu1/dpu_hw_intf.c`: HSYNC period=904 and pulse=12; display horizontal range starts at HSA+HBP=58, ends=857 inclusive; timing line/frame readbacks at +0xb0/+0xac. These readbacks expose whole vertical lines, not pixel/byte/horizontal position. No local documented ordinary-video packet-done/byte counter or electrical HS-active vector. Exact register audit carried forward from Probe-09, with targeted phase/completion search rather than broad reinvestigation.

Programmed VID0=0x9230 has HSA/HBP/HFP stop bits CLEAR and BLLP/EOF stop set. This permits HS policy in horizontal blanking; it does not specify the RGB packet launch/completion window. VIDEO_DONE interrupt is engine/frame completion, not a per-line long-packet indication. Do not enable extra interrupts.

## Related downstream source

Primary [Qualcomm register header fb1612ba](https://android.googlesource.com/kernel/msm/+/fb1612bae1aa0107928e17a1add77fa9a83f15c4/drivers/gpu/drm/msm/dsi-staging/dsi_ctrl_reg.h) confirms raw offsets +4 relative to local shifted accessor: STATUS 0x8, FIFO 0xc, LANE_STATUS 0xa8, INTR 0x110, CLK_STATUS 0x120. It lists debug bus control/status at 0x124/0x128 but supplies neither selector meanings nor horizontal-position semantics. Unknown debug mux selection, BIST/test/TPG/MISR actions are excluded. Newer secure/split-link/deskew registers are not assumed to exist on this hardware. Names alone do not authorize a read or prove safe semantics.

Primary [Qualcomm panel bindings](https://android.googlesource.com/kernel/msm/+/android-msm-3.9-usb-and-mmc-hacks/Documentation/devicetree/bindings/fb/mdss-dsi-panel.txt) independently distinguish horizontal HS/LP policy from traffic mode. Generic comparison, not exact TB-X505X silicon scheduling specification. Previously retrieved fixed downstream host ddc71b24 (decoded SHA2648f5bf80b7bb0a4e44723452041920ec18c201d37bac382d272444f12d2c5e) polls FIFO-empty/lane stop and uses explicit status-clear writes; no ordinary-video completion/phase counter was established. Fresh page retrieval timed out; no unseen new semantics inferred.

## INFERRED

HS serialization may borrow horizontal blanking, because horizontal stop policy is clear and source rate equation leaves no active-only framing budget. This is plausible, not proof of ACTIVE_PLUS_BLANKING. Headers can precede pixel payload; whether this hardware does so is unknown. Frame/line observations can bracket a line transition. Under a stated constant nominal line period and line-counter transition-at-sync assumption, intersected timestamps can yield a MODELLED phase range, not direct DSI serializer position. MDP and DSI timing origins/skew and PLL SSC further limit precision.

## UNKNOWN / observational limit

HS_WINDOW_MODEL=UNKNOWN; HS_WINDOW_DIRECTLY_UNOBSERVABLE using verified source definitions. Packet launch/end, actual RGB WC/chunk/null counts, packet completion, HS-after-active, exact HS prepare/trail overhead and FIFO depth remain unknown. No per-line packet-done indicator has been established. FIFO empty or STOP transitions are indirect only: empty does not prove a complete packet drained; STOP=0 is not HS_ACTIVE.

A 2.666667-pixel borrowing threshold is only 37.348 ns. Probe-09 maximum read cost 2343 ns is about 63 times that threshold. No timer/line interpolation can prove a 37 ns drain allowance from microsecond-wide timestamp bounds. Probe-10 must retain uncertainty, not select a rate fix merely from negative conditional arithmetic.

## One physical line / conditional capacity

Pixel=71.4 MHz; byte=53.55 MHz/lane; four lanes=214.2 aggregate bytes/us. Chronological line origin is the PROGRAMMED sync origin, not a measured serializer origin. Cumulative column follows HSA -> HBP -> ACTIVE -> HFP.

| Interval | Pixel clocks | Duration_us | Aggregate byte slots available | Cumulative slots |
|---|---:|---:|---:|---:|
| HSA | 12 | 0.168067227 | 36 | 36 |
| HBP | 46 | 0.644257703 | 138 | 174 |
| ACTIVE | 800 | 11.204481793 | 2400 | 2574 |
| HFP | 46 | 0.644257703 | 138 | 2712 |
| Full line | 904 | 12.661064426 | 2712 | 2712 |

The cumulative 2574 includes hypothetical pre-active capacity, not proof a packet could use it. Active-only capacity 2400, active+HFP=2538. Minimum packet=2406 wire bytes (header includes ECC, CRC included); max-lane integer allocation=602 byte cycles/2408 slot-equivalent (not asserted wire padding). Need 2 pixel clocks/28.011 ns beyond active for ideal 2406 bytes; 2.666667 clocks/37.348 ns for 2408 slots. Conditional one EoTp requires 2410 wire bytes/2412 slots and 4 clocks/56.022 ns beyond active. Further sync/null/PHY costs unknown.

Active-only lower bound: 429.471 Mbps/lane (ideal2406), 429.828 (2408 slots), margins -0.249377%/-0.332226% at available428.4. Active+HFP2408 model:406.456738 Mbps/lane, +5.398671%. Whole-line2408 model:380.378761 Mbps/lane, +12.624585%. Margin=(available/required-1)*100. RATE_SUFFICIENCY=UNKNOWN until actual usable window/overheads are established. No rate/packet/clock/lane/timing change authorized.

## Candidate register audit

Local DSI offsets below use ctrl_base already shifted +4. All approved reads use acquired maps and powered guard. Normal driver clears latched errors with explicit writes, not these reads; software evidence, not silicon-manual certainty.

| Candidate | Local offset | Exact useful meaning | Live/latched and read side effects | Window usefulness |
|---|---:|---|---|---|
| INTF frame/line | +0xac/+0xb0 | vertical frame/line counters | normal status read; no clear in driver | timestamps bracket line transitions, not horizontal position |
| FIFO_STATUS | +0x8 | lane EMPTY/FULL/event flags | overflow latched/write-clear; no read-clear; EMPTY/FULL nonnumeric | indirect drain/empty changes only |
| LANE_STATUS | +0xa4 | STOP0..4, ULPS_ACTIVE_NOT8..12 | polled status; no clear | STOP transition is indirect; no HS active proof |
| STATUS0 | +0x4 | video engine busy bit3 | live busy; contention latched/write-clear | engine-level, not per-line progress |
| CLK_STATUS | +0x11c | video pixel-domain active bit14 | active indications; unlock event write-clear | not electrical serializer state |
| INTR_CTRL | +0x10c | video done bit16/mask17 | normal ISR write-ack; read no clear | frame/engine event, not line packet completion |
| ACTIVE_H/TOTAL | +0x20/+0x28 | programmed geometry | config read | input coordinates, not live TX window |
| PHY STAT0 | phy+0x3e0 | lock bit1 | existing lock poll | clock control only |
| HSTX control/timing | verified PHY offsets | programmed drive/timing | config read | no live FSM proof |
| Debug bus/test/BIST/MISR | raw0x124/128 etc. | selectors/semantics not verified | unknown; may require diagnostic writes | EXCLUDED |

## Probe-10 observational design requirement

Capture minimum frame/line/FIFO plus audited lane STOP/ULPS word, tightly bracket individual line reads. Target frame1 lines15..18; fixed buffer, deferred print, no sleeps/busy loops. Continue bounded fine observations after first overflow so later line phases are not automatically suppressed. A design refinement before build uses only compact first-fault controls (status, PLL lock, pixel/byte UPDATE, source address/stride, timing/CTL and atomic underrun), once immediately after detection, with a separate bracket; no full DSI/PHY sweep at that edge. Retain existing coarse/lifecycle and functional operations. Estimate phase only offline with explicit assumptions and uncertainty. No ability to promise clean active-start/mid/end/HFP samples if timer cost/gaps prevent them. Exact physical phase/completion may remain UNKNOWN; preserve that outcome.
