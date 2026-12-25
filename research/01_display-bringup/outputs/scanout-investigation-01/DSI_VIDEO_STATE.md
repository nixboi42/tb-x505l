# Independent DSI video/pixel engine

Command DMA and panel control are proven. Pixel FIFO/continuous video delivery is not.

Existing early command snapshot CTRL=`0x1f7` decodes controller enable1, VID_MODE_EN1, CMD_MODE_EN1, lanes0–3 enabled and clock enable1. VID_PCLK_ACTIVE bit14 is also set in CLK_STATUS=`0x47cf`/`0x67cf`. These positively establish **video control/clock bits**, not a frame or pixel transfer.

Early STATUS0=`0x0` (packet3 immediate post-kick0x3 is command engine/DMA busy). No recorded early sample asserts VIDEO_MODE_ENGINE_BUSY bit3. This is before the expected post-panel INTF start, so it is not evidence that video necessarily failed afterward.

Sample FIFO_STATUS=`0x11111000` has neither video-MDP overflow bit0 nor underflow bit3 set. ACK and TIMEOUT status are0 in early samples. PHYERR0x88888 is unchanged from successful commands and is not recast as a video failure. Existing per-packet later continuation lacks these complete post-panel video registers. Absence of sampled errors before video starts does not certify video health.

## Exact compact register set

Use the driver's existing mapped base/accessor while already powered. XML offsets below are relative to **ctrl_base**, which for DSI6G is resource base `0x01a94000 + io_offset4`. E.g. CTRL address is0x01a94004, not the 6G version register at0x01a94000. Sources: dsi_host.c:197–204,2128–2148; dsi_cfg.c; registers/display/dsi.xml.

| Register | XML offset | Decisive information |
|---|---:|---|
| CTRL | 0x000 | Enable bit0, video bit1, command bit2, lane bits4–7 |
| STATUS0 | 0x004 | Video busy bit3; command busy bits0–2 |
| FIFO_STATUS | 0x008 | Video-MDP overflow0 / underflow3 and lane FIFO states |
| VID_CFG0 | 0x00c | Format bits4–6, traffic8–9, BLLP12/15, pulse28, stop controls |
| VID_CFG1 | 0x01c | RGB selection/swap |
| ACTIVE_H / ACTIVE_V | 0x020 /0x024 | Active start/end |
| TOTAL | 0x028 | H/V totals as programmed by host |
| ACTIVE_HSYNC | 0x02c | Hsync start/end |
| ACTIVE_VSYNC_HPOS / VPOS | 0x030 /0x034 | Vsync placement |
| ACK_ERR_STATUS | 0x064 | ACK errors |
| LANE_STATUS / LANE_CTRL / LANE_SWAP_CTRL | 0x0a4 /0x0a8 /0x0ac | Stop/ULPS state, HS request, lane swap |
| DLN0_PHY_ERR | 0x0b0 | Comparison control only |
| TIMEOUT_STATUS | 0x0bc | Hardware timeout status |
| INTR_CTRL | 0x10c | VIDEO_DONE16/mask17, DMA_DONE0/mask1, error24/mask25 |
| CLK_CTRL / CLK_STATUS | 0x118 /0x11c | Video pixel-clock-active14 versus command-active13 |

At existing IRQ handling, reuse original raw status before acknowledgment. VIDEO_DONE is not guaranteed to be a permanent latched frame counter and its mask can be disabled; a single0 or no interrupt does not disprove video. Do not enable it solely to create diagnostics.

## Required boundaries

Bounded snapshots at host enable; panel prepare return; encoder enable; immediately before CTL flush; after existing INTF timing enable; first/second natural VSYNC; existing wait success/timeout. Log nanoseconds, commit ID and selected INTF with the snapshot. Keep mode/config dumps to first commit; repeated snapshots need only status/FIFO/clock/IRQ and frame counters.

Correlate with MDP source address/fetch configuration and advancing frame counters. If MDP starts but DSI VID clock/busy/FIFO stays inconsistent, investigate that handoff. If both show healthy frames, investigate pixel content and panel timing/physical reception. No new DSI writes, tests, resets, waits, mode-flag changes or analog programming are proposed in this instrumentation-only choice.
