# Probe-08 verified register/capability audit

REGISTERS_REVIEW_PASS. Exact local Probe-07 dsi.xml/generated header/accessor and accepted PHY/catalog are the authority. All new reads were already observational reads in Probe-07; no unverified register offsets are added. CTRL base is +4 shifted on this controller. FIFO/TIMEOUT are not clear-on-read: original driver error clearing is explicit write-back; instrumentation does not clear. A trace-private counter observes any ordinary clear that would invalidate sticky-event ordering.

| Compact DSI read | Relative offset | Physical | Semantics |
|---|---|---|---|
| FIFO_STATUS | 0x008 | 0x1a9400c | HS lane0..3 EMPTY16/20/24/28, FULL17/21/25/29, sticky OVERFLOW18/22/26/30; no numeric occupancy |
| TIMEOUT_STATUS | 0x0bc | 0x1a940c0 | Sticky HS TX0/LP RX4/BTA8; secondary only |
| STATUS0 | 0x004 | 0x1a94008 | video-busy3, DSI-busy4, contention31; not packet/byte counter |
| INTR_CTRL | 0x10c | 0x1a94110 | combined status/enables; read does not mask/clear |
| LANE_STATUS | 0x0a4 | 0x1a940a8 | data lane0..3 STOPSTATE0..3, clock STOPSTATE4; ULPS_ACTIVE_NOT8..12 in same lane order; lane0 direction16 |

These are safe normal status reads, not FIFO data/readback ports. EMPTY/FULL symbolic flags are captured individually, but local model does not establish whether their readback is exclusively live occupancy or additionally latched. Numeric fill count, watermark for HS lanes and FIFO depth are NOT_EXPOSED. CMD_DMA watermark flags8/9 describe command DMA, not video lane occupancy.

MDP compact control: acquired INTF frame0xac/line0xb0/timing0, catalog DMA0 address0x14/stride0x24, CTL flush0x18, MDP_TOP IRQ raw0x14, atomic underrun/pending counts. No read-clear semantics; original IRQ clearing is unchanged. First-fault expansion retains existing source-format0x30/size0 and CTL/INTF config plus known DSI/PHY/RCG config/status reads from Probe-07 audit. All offsets are relative to acquired maps, never a guessed modern-DPU layout.

Per-lane enable configuration comes from CTRL bits4..7/clock8; LANE_CTRL bits24/28 are request-source/clock-force controls, not a five-lane live HS-active vector. PHY clock/data HSTX driver controls0xc0/0x100/0x140/0x200/0x240 are configuration readbacks, not live serializer monitors. Known lane0 escape/error bits in DLN0_PHY_ERR are recorded in expansion; equivalent per-lane live error/escape/HS counters are not verified. STOPSTATE=false cannot by itself prove successful HS transmission. Unknown fields will stay UNKNOWN.

Video configuration is captured once in retained Probe-06 `dsi_video where=host_enable` and pre-input snapshots: CTRL, VID_CFG0/1, ACTIVE_H/V, TOTAL, HSYNC/VSYNC, lane map, EOT and clock timing. Width/format/burst/blanking settings are actual programmed register readbacks. Uncompressed packet size/chunk/null configuration and packet/byte/current-chunk/progress counters are NOT_EXPOSED in the verified local model. CMD_MDP WORD_COUNT is a command-mode stream register, NOT video packet count; VIDEO_COMPRESSION WC/PKT_PER_LINE fields are compression-specific, NOT evidence of ordinary RGB888 burst scheduling. No unsupported compressed/testbus/TPG/debug range is read to manufacture a result.

The audit does not assert silicon has no undocumented counters; it states none is safely established by available local/controller sources. Probe-08 can narrow edge/STOP/FIFO status ordering, but may not decide packetizer drain versus electrical lane stall. No invented semantics, behavior writes or test patterns are authorized.
