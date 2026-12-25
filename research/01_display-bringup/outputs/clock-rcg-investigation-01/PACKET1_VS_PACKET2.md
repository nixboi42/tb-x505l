# Existing hardware-state comparison

Values from dmesg lines508/637 (immediately pre-kick),509/638 (post-kick),640 (packet2 timeout). They are sequential MMIO samples, not an atomic hardware snapshot. IRQ can race post-kick reads.

| Field | Packet1 pre | Packet2 pre | Meaning / limitation |
| --- | --- | --- | --- |
| CTRL | 1f7 | 1f7 | Controller, video/command mode, clock lane and four data lanes enabled by definition. No differing control bit. |
| STATUS0 | 0 | 0 | No sampled command engine/DMA/video busy. |
| CLK_STATUS | 67cf | 47cf | XOR2000: CMD_PCLK_ACTIVE bit13 lost. |
| INTR_CTRL | a220aa02 | a220aa02 | DONE bit0 clear, DONE mask bit1 set. |
| CMD_DMA_CTRL | 14000000 | 14000000 | Framebuffer DMA and LP bit set. |
| DMA_BASE | 1000 | 1000 | Same IOVA, not proof of identical payload or visibility. |
| DMA_LEN | 8 | 4 | Expected long vs short command formatting, not evidence of invalid length. |
| TRIG_DMA | 0 | 1 | Prior trigger readback remains1; no source per-command0 write. Not proof re-arm missing. |
| FIFO_STATUS | 11111000 | 11111000 | Empty lane FIFOs; not evidence of a pre-existing FIFO busy state. |
| ACK / TIMEOUT_STATUS | 0 / 0 | 0 / 0 | No captured hardware ACK/timeout error. Software completion wait still expires. |
| DLN0_PHY_ERR | 88888 | 88888 | Same unknown bits, none of named mask11111. |
| Final public pixel/byte rates | 71.4 / 53.55MHz | 71.4 / 53.55MHz | Read after all rate operations, not transient provider or hardware rates. |
| Esc/byte/pixel enabled query | 1/1/1 | 1/1/1 | Does not record enable_count, prepare_count or complete CBCR. |
| PHY STAT0, PLL CTRL/SYS | Not captured here | Not captured here | Earlier STAT0=3 lock cannot establish packet2 lock after retune. |
| VCCA state | Not captured here | Not captured here | Earlier enable success; no paired voltage/state sample. |
| Raw GCC CMD/CFG/MND/CBCR | Not captured | Not captured | Decisive handshake/gating gap. |

## Post-kick differences

Packet1 STATUS0 becomes3 (CMD_MODE_ENGINE_BUSY bit0 and CMD_MODE_DMA_BUSY bit1); packet2 remains0. Packet1 IRQ becomesa220aa03 (DONE set), then handler sees it; packet2 remainsa220aa02 at post-kick and timeout, with no corresponding IRQ trace. Packet1 FIFO11111000→11110000 clears bit12 **DLN0_LP_FIFO_EMPTY**, indicating sampled LP FIFO activity. This is not a CMD_DMA_FIFO_EMPTY field; exact XML names matter. Packet2 FIFO remains11111000.

Packet1 CLK_STATUS67cf→77cf sets bit12 DYN_CMD_PCLK_ACTIVE. Packet2 stays47cf. Bits13/12 are therefore both absent in packet2 post-kick versus packet1. Lower defined clock-active bits, including AON/DYN pixel, byte and escape indications, match; bit14 VID_PCLK_ACTIVE remains set. PLL_UNLOCKED bit16 clear in both, but is not a substitute for a contemporaneous PHY PLL lock register.

No sampled busy after packet2 argues that DMA/command execution does not visibly start, rather than merely finishing with a missed completion IRQ. Very brief busy/DONE pulses remain unexcluded. Command clock inactivity can prevent start, or be the observable consequence of an independently rejected/stale trigger.

Minimum extra comparison: pixel+byte CMD/CFG and pixel MND; pixel/byte/escape CBCR (plus bus-domain CBCR in compact extension); DSI TRIG_CTRL/CLK_CTRL/LANE_STATUS/ERR_INT_MASK0 in addition to current fields; PHY STAT0/SYS_CTRL/PLL_CTRL/CTRL0 and loop divider registers around individual rate operations. Cache a safe VCCA status sample in process context before/after the interpacket transition. Capture restore boundaries, not just the next kick. Full layout and safe contexts in NEXT_INSTRUMENTATION.md.
