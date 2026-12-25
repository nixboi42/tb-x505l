# Probe-09 active-video and register-state audit

Phase 1: observational local-source audit, 2026-10-04. No tablet access, source edit, build, register operation, module operation or reboot was performed for this report. Existing Probe-08 results and artifacts are inputs, not regenerated investigation results.

## Conclusion before instrumentation changes

The verified controller model can establish **video engine commanded/enabled**, video-engine busy, internal video pixel-clock active, per-lane STOP/ULPS state, and latched per-lane HS FIFO overflow events. It **does not expose a verified ordinary-video long-packet/chunk/byte progress counter, numeric HS FIFO occupancy, or five-lane electrical HS-active/request vector**. Therefore packetizer consumption/transmission remains `PROGRESS_UNOBSERVABLE`, and clock/data electrical `HS_ACTIVE` must remain `UNKNOWN` unless independent new evidence appears. STOP=0 is not HS-active proof.

The minimum decisive edge detector is acquired MDP INTF frame/line plus one DSI FIFO_STATUS read, with a timestamp and (if needed to resolve rollover/read skew) one end-line read. Do not repeat Probe-08's timeout/intr/lane/PLL/RCG/upstream sweeps in every edge sample. At the first clean-to-overflow transition, stop fine sampling and perform one already-audited expanded read. Expanded values are later than the detecting FIFO read and must have separate timestamps.

## Exact source authority and identity

Accepted source root **S**: `/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/source`. This is the basis that produced accepted MSM SHA256 `8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17`; custom/live-stock identity remains `RELATED_SOURCE`, not exact proven source identity.

| Exact input relative to S | SHA256 |
|---|---|
| `drivers/gpu/drm/msm/registers/display/dsi.xml` | `d6f14dccd2b12969b1b8ba8a21d67a08a55cb8224719228dd16932c9b732adcb` |
| `drivers/gpu/drm/msm/dsi/dsi_host.c` | `18a196d6fe9ec5a8e9771138cef0bebfba886b9ab7b476965c3e8666731b0b7e` |
| `drivers/gpu/drm/msm/dsi/dsi_cfg.h` | `26520278d4d1a734b1b8114385bf92ca480ca1a376505fc0c54dfc48d06c85aa` |
| `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c` | `dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113` |
| `drivers/gpu/drm/msm/disp/dpu1/dpu_hw_intf.c` | `bfba5fb9089248f07e9e43b3dbc5a5a9c791ac24426efa1c237e053b033d8e21` |

The previous [REGISTER_READ_AUDIT.md](../dsi-video-build-08/REGISTER_READ_AUDIT.md), [DSI status decode](../dsi-video-investigation-01/STATUS_DECODE.md), and [packetization analysis](../dsi-video-investigation-01/PACKETIZATION.md) were read; their unresolved capabilities remain unresolved rather than being relabeled as proof.

Source citations below are exact paths under S, and line numbers refer to the accepted Probe-08 source before the new disposable copy is edited.

## Correct offset convention

The 6G hardware adds a HW_VERSION register at raw base+0. `dsi_cfg.h:39` defines `DSI_6G_REG_SHIFT=4`, and `dsi_host.c:50-83` explains the shift. At setup, `dsi_host.c:2234-2235` advances `ctrl_base` by `cfg->io_offset`. Then `dsi_read()` at `dsi_host.c:201-204` is `readl(ctrl_base + reg)`.

Consequently **the XML/generated offsets below are relative to the already-shifted `ctrl_base`**, not the raw DT resource. Raw DSI resource physical base is `0x01a94000`; physical address = raw base + 4 + XML offset. Do not add +4 twice when using the accepted accessor. The separate 12nm PHY offsets are relative to its own acquired `phy->base`, with no DSI-host +4 shift.

## Audited DSI registers and semantic limits

`R` means an observational normal MMIO read, not a FIFO data pop/diagnostic action. No accepted candidate below is cleared by the driver's read; existing error/IRQ clear behavior is explicit write-back. This is software-model evidence, not a recovered silicon manual. Unknown/live-vs-latched fields remain explicitly unknown.

| Register | XML offset / physical | Verified bits and use | State/side effects/limit | Source under S |
|---|---|---|---|---|
| CTRL | `0x000 / 0x01a94004` | ENABLE0, VID_MODE_EN1, CMD_MODE_EN2; data lane enables4..7, clock enable8 | R, configuration; mode enable is commanded state, not packet consumption | `drivers/gpu/drm/msm/registers/display/dsi.xml:96-107`; `drivers/gpu/drm/msm/dsi/dsi_host.c:1300-1323` |
| STATUS0 | `0x004 / 0x01a94008` | VIDEO_MODE_ENGINE_BUSY3, DSI_BUSY4; command busy0..2; contention31 | Busy bits used as live operating indication; contention separately write-cleared. No packetizer phase, packet/byte count or serializer proof | `.../registers/display/dsi.xml:109-116`; `.../dsi/dsi_host.c:1359-1377,1815-1825` |
| FIFO_STATUS | `0x008 / 0x01a9400c` | Video MDP overflow0/underflow3; command-MDP underflow7; command-DMA watermarks8/9 and underflow10; LP empty/full/overflow12/13/14. HS lane n: EMPTY16+4n, FULL17+4n, OVERFLOW18+4n, UNDERFLOW19+4n | R. Error flags are sticky events explicitly cleared by write-back in normal driver. EMPTY/FULL readback is not a numeric level or verified exclusive live occupancy model. HS overflow mask `0x44440000`; partial mask may establish sampled ordering, one all-set word cannot prove electrical simultaneity | `.../registers/display/dsi.xml:118-144`; `.../dsi/dsi_host.c:1798-1813` |
| VID_CFG0 | `0x00c / 0x01a94010` | VC0..1, RGB format4..6, traffic8..9; BLLP stop12, EOF-BLLP stop15, HSA stop16, HBP stop20, HFP stop24, wide bus25, HSE28 | R configuration. Defines traffic/power-stop policy, not live burst start/end or consumed byte count | `.../registers/display/dsi.xml:145-157`; `.../dsi/dsi_host.c:956-975` |
| VID_CFG1 | `0x01c / 0x01a94020` | Color select0/4/8, RGB swap12..14 | R configuration, not packet state | `.../registers/display/dsi.xml:158-163`; `.../dsi/dsi_host.c:977-979` |
| ACTIVE_H / ACTIVE_V | `0x020 / 0x01a94024`; `0x024 / 0x01a94028` | start0..15/end16..31 | R programmed pixel/line coordinates, not current serializer position | `.../registers/display/dsi.xml:164-171`; `.../dsi/dsi_host.c:1135-1142,1219-1239` |
| TOTAL / HSYNC / VSYNC_HPOS / VSYNC_VPOS | `0x028/0x02c/0x030/0x034` -> `0x01a9402c/30/34/38` | total-1 and programmed sync positions | R config; no independent active-packet transmission window readback | `.../registers/display/dsi.xml:172-187`; `.../dsi/dsi_host.c:1229-1239` |
| LANE_STATUS | `0x0a4 / 0x01a940a8` | STOPSTATE data0..3 bits0..3, clock bit4; ULPS_ACTIVE_NOT data0..3 bits8..11, clock bit12; lane0 direction16 | R, polled status. No HS_ACTIVE or HS_REQ bits. STOP=0 and ULPS_ACTIVE_NOT=1 do **not** establish successful HS transmit | `.../registers/display/dsi.xml:264-276` |
| LANE_CTRL | `0x0a8 / 0x01a940ac` | HS_REQ_SEL_PHY24, CLKLN_HS_FORCE_REQUEST28 | R request-source/forced-clock-request configuration; force bit1 is a programmed request, not active state. Force bit0 does not mean automatic request absent. No four-data-lane request vector | `.../registers/display/dsi.xml:277-280`; `.../dsi/dsi_host.c:1051-1059` |
| LANE_SWAP_CTRL | `0x0ac / 0x01a940b0` | lane swap selector0..2 | R configuration only | `.../registers/display/dsi.xml:281-283`; `.../dsi/dsi_host.c:1048-1049` |
| DLN0_PHY_ERR | `0x0b0 / 0x01a940b4` | escape0, sync-escape4, control8, contention LP0/LP1 bits12/16 | R; recognized errors explicitly write-cleared in normal driver. `0x88888` hits none of the five defined bits. Not a live five-lane HS state | `.../registers/display/dsi.xml:239-245`; `.../dsi/dsi_host.c:1782-1795` |
| LP_TIMER / HS_TIMER | `0x0b4 / 0x01a940b8`; `0x0b8 / 0x01a940bc` | LP RX/BTA limits0..15/16..31; HS_TX_TO0..15, resolution16..19, stop-enable28 | R config; exact duration and timer start/reload state not established locally; do not change | `.../registers/display/dsi.xml:246-254` |
| TIMEOUT_STATUS | `0x0bc / 0x01a940c0` | bit0 HS_TX, bit4 LP_RX, bit8 BTA from previously scoped Qualcomm reference; local XML unnamed | R, latched error events, normal driver explicitly writes status back; no start-time/progress counter | `.../registers/display/dsi.xml:255`; `.../dsi/dsi_host.c:1771-1779`; prior `STATUS_DECODE.md` |
| CLKOUT_TIMING / EOT_PACKET_CTRL | `0x0c0 / 0x01a940c4`; `0x0c8 / 0x01a940cc` | clock pre0..5/post8..13; TX_EOT_APPEND0, RX_EOT_IGNORE4 | R programmed policy/timing; EOT enable is not proof of a measured on-wire EOT count | `.../registers/display/dsi.xml:256-263`; `.../dsi/dsi_host.c:1021-1034` |
| ERR_INT_MASK0 / INTR_CTRL | `0x108 / 0x01a9410c`; `0x10c / 0x01a94110` | error-mask config; combined IRQ event/enable bits: VIDEO_DONE16 / MASK_VIDEO_DONE17 | R; IRQ event flags are explicitly acknowledged by original ISR write, not by observational read. Can compare original event/enable raw word without changing mask | `.../registers/display/dsi.xml:77-88,284-285`; `.../dsi/dsi_host.c:1866-1882` |
| CLK_STATUS | `0x11c / 0x01a94120` | internal active-clock indicators0..10; CMD_PCLK12/13, VID_PCLK14; PLL_UNLOCKED16 | R. Bit14 strengthens evidence video clock domain was active; not a serializer or per-lane HS proof. PLL-unlocked event explicitly write-cleared normally | `.../registers/display/dsi.xml:296-313`; `.../dsi/dsi_host.c:1828-1837` |

## Actual video policy and bandwidth-audit caution

Probe-08 readback `VID_CFG0=0x9230` independently decodes to RGB888 format3, burst traffic2, BLLP stop12 and EOF-BLLP stop15. **HSA16/HBP20/HFP24 are all clear.** Accepted source sets those horizontal stop bits only for `MIPI_DSI_MODE_VIDEO_NO_HSA/HBP/HFP` (`dsi_host.c:959-969`); retained flags `0xc03` do not request them.

Thus “burst mode” alone or the BLLP flags do not prove that this host permits only exactly 800 pixel clocks of HS serialization per line. Conversely cleared horizontal stop policy does not prove sufficient actual borrowing, automatic packet scheduling or drain. Phase 2 must separate the active-interval lower-bound calculation from an **unmeasured actual host burst window**. No independent packet/chunk/null schedule can be fabricated from ACTIVE_H or traffic2.

## Ordinary-video packet size/chunk/null/progress candidates

The complete accepted `dsi.xml` model was reviewed, including test generator and compression regions. The ordinary uncompressed video branch programs VID_CFG0/1 and ACTIVE/sync/TOTAL; it does not program explicit uncompressed packet WC, chunks-per-line or null size (`dsi_host.c:956-979,1219-1239`).

Do **not** instrument these as substitutes:

- CMD_MDP_STREAM0/1/2 `WORD_COUNT` (`dsi.xml:209-225,356-360`) belongs to command-mode pixel traffic. The source's `wc=hdisplay*bpp/8+1` is only the command-mode branch (`dsi_host.c:1240-1266`), not current ordinary-video WC.
- VIDEO_COMPRESSION_MODE_CTRL at XML `0x29c` / physical `0x01a942a0` exposes WC16..31, datatype8..13, packets-per-line6..7, EOL-byte4..5, enable0. These are compression-specific (`dsi.xml:369-375`, `dsi_host.c:1070-1128`), not ordinary RGB888 readback. Reading would not establish the desired quantity, so it is unnecessary to add.
- RDBK_DATA_CTRL count/clear and RDBK_DATA are receive/command readback (`dsi.xml:228-230,361-364`), not video bytes sent.
- TPG, software-trigger, reset, BIST/testbus or undocumented raw ranges are not safe/meaningful progress proxies and are excluded (`dsi.xml:314-340`). No such action or speculative read is authorized.

Nearest verified command-to-run: original `msm_dsi_host_enable()` calls `dsi_op_mode_config(video=true, enable=true)`, setting CTRL.VID_MODE_EN+ENABLE, then existing `host_enable` readback observes the register (`dsi_host.c:1300-1323,2705-2723`). Later STATUS0.VIDEO_MODE_ENGINE_BUSY and CLK_STATUS.VID_PCLK_ACTIVE indicate engine/domain activity. The existing VIDEO_DONE IRQ/completion, if naturally observed, is a frame-level engine event, **not proof of individual long-packet, bytes or electrically valid serial output**. Do not enable extra IRQs to obtain it.

## PHY candidates

Exact 12nm controls are declared at `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c:71-94` and already read by accepted trace at `dsi_host.c:268-283`:

- PHY STAT0 `phy->base+0x3e0`: bit1 is the lock condition in the existing PLL poll (`dsi_phy_12nm.c:437-440`). Keep the actual raw word/bit1 lock decode; not per-lane HS transmission. Other bits are not promoted to invented lane/FSM meanings.
- PHY SYS_CTRL `+0x3f0` and HSTX driver input controls clock/data0/data1/data2/data3 at `+0x0c0/+0x100/+0x140/+0x200/+0x240`: enable/configuration. `dsi_12nm_hstx_ctrl()` writes bits2/3 to enable drivers (`dsi_phy_12nm.c:132-142`); readback `0xc` proves only programmed control.
- HSTX REQSTATE/HS0STATE/TRAIL/EXIT/CLKPOST names at `+0x180/+0x188/+0x18c/+0x194/+0x1c0/+0x1c8/+0x1cc/+0x1d0` are **timing-control configuration registers**, not request/current-state status. They are written during PHY setup, not established live FSM counters. Do not add them to the fast path or call them HS_ACTIVE.

No verified PHY five-lane serializer-active readback or clock/data request vector was found. Unknown PHY bits and equal-offset guesses for error registers on additional lanes are excluded.

## Minimal Probe-09 read candidates

Tier 1, fixed-buffer frame1/lines14..19: acquired INTF FRAME_COUNT `+0xac`, LINE_COUNT `+0xb0` (`dpu_hw_intf.c:48-50`), single FIFO_STATUS, and optional end-line bracket. Frame/line counters are normal status reads and are already used by accepted sampler; do not write FRAME_LINE_COUNT_EN. Timestamp around the actual MMIO sequence; count costs and gaps, do not claim a timer period guarantees line resolution. A software `READ_ONCE(clear_ops)` is cheap and guards original-error clearing without modifying it. An optional STATUS0 read adds engine busy only and is not required for overflow detection.

Tier 2, exactly one first-edge expansion: reuse accepted `msm_dsi_host_tbx07_read()` (`dsi_host.c:234-290`) for FIFO/timeout sandwich, STATUS0, INTR/mask, CTRL, VID_CFG, LANE_STATUS/CTRL/SWAP, CLK_STATUS, relevant known PHY/PLL and pixel/byte RCG words. Use a separate expanded timestamp; the edge-detect timestamp and expansion are not simultaneous. Use the existing acquired upstream source address/stride, CTL, INTF and underrun counters only, not broad routing dumps.

For “last clean upstream state”, snapshot only a narrowly designated clean control boundary outside repeated Tier 1 reads, or explicitly account for a bounded clean-control extension separately from the fast detector's measured cost. Retaining old control values in a ring record must not mislabel their timestamp as the last FIFO read. Do not impose full upstream MMIO costs on every edge sample just to copy Probe-08 output shape.

Decoded end state should preserve these distinctions: `VIDEO_COMMANDED`, `VIDEO_BUSY`, `VID_PCLK_ACTIVE`; `PACKETIZER_PROGRESS=PROGRESS_UNOBSERVABLE`; `CLOCK_LANE_HS_ACTIVE=UNKNOWN`; `DATA0..3_HS_ACTIVE=UNKNOWN`; raw STOP/ULPS vectors; raw per-lane FIFO flags; numeric FIFO occupancy unknown.

## Downstream search scope and provenance limits

Read-only searches covered existing workspace outputs/session-files, `/home/user/tbx505x`, `/home/user`, `/tmp`, and portable Desktop handoff `C:/Users/user/Desktop/tbx505x-x86-handoff-2026-09-27`. No preserved `mdss_dsi*.c`/`dsi_ctrl_hw*.c` was located. The handoff contains the related upstream source bundle and custom 12nm file, not an independently proven TB-X505X vendor host register manual.

Existing reports reference fixed primary [Qualcomm downstream host revision ddc71b24](https://android.googlesource.com/kernel/msm/+/ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8/drivers/video/fbdev/msm/mdss_dsi_host.c) and [Android 7.1 source](https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/video/msm/mdss/mdss_dsi_host.c). A targeted primary retrieval was attempted rather than replacing it with a third-party implementation. No unreviewed downstream field has been promoted to a new hardware read in this audit. Generic Qualcomm identity is not TB-X505X stock-source identity.

The fixed `ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8` host was subsequently retrieved through the primary Gitiles `?format=TEXT` endpoint, Base64-decoded **in memory only**. Decoded source SHA256: `2648f5bf80b7bb0a4e44723452041920ec18c201d37bac382d272444f12d2c5e`. It is a generic Qualcomm comparison, not proven device-stock identity; no downloaded source tree was created.

Independent checks on that exact primary file:

- Lines37-40 define raw FIFO `0x0c`, LANE_STATUS `0xa8`, INTR `0x110`, matching accepted +4 translation.
- Lines353-366 separately configure horizontal HFP/HBP/HSA stop bits24/20/16 and BLLP/EOF bits12/15; no reason to collapse these policies into one active-only window.
- Lines591-602 repeatedly read FIFO-empty and STOPSTATE; lines2990-2993 and3032-3036 explicitly write status to clear timeout/FIFO events. They support non-read-clear status use, not numeric fill level.
- Lines1011-1027 use live command/video busy and HS-empty status polling, without a packet-progress counter.
- Lines1375-1415 put null insertion at raw `0x2b4`, including null WC, **inside command mode**. It is not ordinary-video null-packet readback and is excluded.

These matched semantics introduce no additional diagnostic register candidate. A retrieved function name or timing-control name is not a silicon HS-active readback definition.

## Safety result

`AUDITED_READ_CANDIDATES_ONLY`. All recommended new observations reuse known status/config registers and acquired maps. No diagnostic register write, IRQ clear/mask, FIFO reset, clock change/enable, delay/sleep, data-port read, retry, packet/FB modification or forced-lane action is recommended. Absolute physical addresses above document translation, not permission to bypass the powered-host guard/acquired maps. Remaining capabilities are unavailable evidence, not a license to probe unknown registers.
