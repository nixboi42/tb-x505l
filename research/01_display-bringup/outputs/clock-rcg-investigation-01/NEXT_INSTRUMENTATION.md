# Next instrumentation specification — not installed or executed

Question: does packet1 restore remove OPP ownership, causing packet2 to retune the shared running PLL and leave pixel RCG UPDATE unacknowledged before the DMA engine can launch? Preserve DMA/control/IRQ alternatives in the same observational capture.

## Compact first-two-packet stages

Use sequence1/2 only plus their restores, and initial power-on baseline. Every record has host ID, seq, ktime_get_ns, stage, CPU/task and provider operation ID. Buffer compact fixed-format records; no per-poll printk, no new sleep/delay, no clock/vote/IRQ/PHY mutation. Read snapshots are not atomic; record start/end ns and preserve original completion/ack ordering. Retain continuous off-tablet kernel capture on the eventual authorized run.

| Stage | Exact placement | Capture |
| --- | --- | --- |
| A | xfer_prepare entry, before PM get | Register sets below; PM usage/status, power_on, clock refcounts/parents/rates. |
| B-byte | Immediately before/after dev_pm_opp_set_rate(byte) | Request, clk_round_rate result (observe existing computation where possible), OPP selected/stored rate/enabled, public ret, shared VCO and both RCGs. Avoid adding a fresh round operation that changes scheduling if provider hooks expose it. |
| B-pixel / B | Before/after clk_set_rate(pixel); after rate helper | Same, individual public ret; optional byte_intf present/absent and individual ret. |
| C | After each prepare-enable; combined after link enable | Each actual int ret, refcounts and CBCR; distinguish callback not invoked from callback ret0. |
| D | Existing pre_kick, after BASE/LEN writes and just before TRIG=1 | Full compact snapshot, actual prepared DMA first8 bytes, length/IOVA, TRIG_CTRL. Buffer bytes can be captured earlier in builder and joined by seq; do not remap in hot path. |
| E | Existing post_kick, after existing wmb | Same hardware snapshot; do not add a trigger-clear or extra recovery write. |
| F | IRQ entry/read, existing ack, completion | Pre-ack raw/DONE/mask, ack value, post-ack raw, command busy, timestamp and completion decision; cached seq. No sleeping APIs here. |
| G | Existing wait timeout, before restore | Full snapshot plus completion wait result and last IRQ event ID. Preserve200ms timeout. |
| R0/R1/R2/R3 | Restore entry; before/after OPP0; after clock reference release; after PM put | OPP0 int ret, votes/OPP enabled before/after, clock counts, registers. A after packet1 restore separates cleanup changes from packet2 programming. |

For packet1 G should be absent on success, explicitly report not reached. For packet2 F may be absent; do not synthesize IRQ event. Add successful command return/completion and restore-exit records so source-inferred intervals become measured.

## Decisive register set

GCC physical base01800000 from reviewed DTB; access through existing provider regmap or a correctly owned, read-only diagnostic mapping, respecting resource ownership and power state. Do not use uncontrolled /dev/mem or an address inferred without checking live mapping. MSM does not currently own GCC MMIO, so adding arbitrary dsi_read for these is invalid.

- Pixel CMD/CFG/M/N/D offsets4d000/4d004/4d008/4d00c/4d010.
- Byte CMD/CFG offsets4d044/4d048.
- Pixel/byte/escape CBCR4d084/4d094/4d098: raw enable0, OFF31, FSM30:28. At A/B/restore include AHB4d07c, AXI4d080, MDP4d088 to test bus/IRQ domain ownership. These are read-only snapshots, no gating changes.
- DSI0 via current accessor with6G shift4: CTRL0, STATUS04, FIFO08, CMD_DMA_CTRL38, BASE44, LEN48, TRIG_CTRL80, TRIG_DMA8c, LANE_STATUSa4, LANE_CTRLa8, DLN0_PHY_ERRb0, TIMEOUTbc, ACK_ERR64, ERR_MASK108, INTR10c, CLK_CTRL118, CLK_STATUS11c (all **relative XML offsets**, add existing shift4, not twice). Record resolved physical base/shift and cfg major/minor once. Physical examples: CTRL01a94004, INTR01a94110, CLK_STATUS01a94120.
- Existing owned 12nm PHY400-byte window: STAT03e0, CTRL03e8, SYS_CTRL3f0, PLL_CTRL3f8, LOOP_DIV_RATIO_0060 and _12e8, VCO_CTRL048. STAT0 physical01a947e0. Capture before/after VCO set_rate and pre-kick, not only prepare. Decode STAT0 bit1 using existing lock criterion; other bits raw unless independently defined.
- VCCA enabled/voltage and host regulator status at process-context A/restore boundaries, not IRQ or spinlocked callbacks. Cached voltage is software state, not voltage waveform. Record separate VDDCX performance vote/result/aggregate where available; do not conflate with VCCA.

Core set at A/B/C/D/E/G: current DSI fields plus TRIG_CTRL/CLK_CTRL/LANE_STATUS, pixel+byte RCG, three CBCR, PHY STAT0/SYS/PLL. MND/divider/control extensions around B/provider/restore can be change-only with one initial full snapshot. F needs only safe DSI/IRQ route registers and PHY STAT0 if proven safe; avoid clk_get_rate, regulator APIs or sleeping regmap work in IRQ context. Cross-provider snapshots need an implementation/locking review before use, not assumed IRQ-safe.

## Lowest-layer return and update capture

Filter DSI0 and first2 sequences (task/operation correlation; include clock activity caused by those operations, not all system clocks). Capture entry args and signed return for `update_config`, `clk_rcg2_configure`, `clk_pixel_set_rate`, `clk_byte2_set_rate`, custom `dsi_pll_12nm_vco_set_rate`/prepare, actual branch enable/toggle callbacks. Record parent/name/requested/effective rates; return -16 versus public0 is decisive. Composite rate-and-parent callback if invoked must also be included. Record direct parent operation only if actually invoked. Void disable/unprepare operations get invocation/refcount records, not invented return codes; int branch wait errors can still be captured below void disable.

At update_config: pre-update CMD/CFG/MND, regmap update return and whether a physical UPDATE write occurred, first/final polled CMD, count, elapsed ns, final ret. Do not print500 polls. If using dynamic hooks that cannot expose pre-write and first/final reads, mark that capability missing; a kretprobe alone proves return but cannot resolve already-set versus new pending UPDATE. Safe provider-context instrumentation is the complete design.

OPP hooks: `_set_opp` old/new OPP, forced flag, enabled before/after, current_rate_single_clk before/after; `_disable_opp_table` and required/performance-vote returns. Distinguish optional absent bandwidth/regulator paths from successful operations. Clock software enable_count/prepare_count are observed under valid synchronization, not racy raw internal access from arbitrary contexts.

## Feasibility against preserved live config

Saved `outputs/abi-repair-01/evidence/live-config`: KPROBES, KRETPROBES, KPROBE_EVENTS, PROBE_EVENTS_BTF_ARGS, BPF_EVENTS, FUNCTION_GRAPH_TRACER enabled; FUNCTION_GRAPH_RETVAL and FPROBE disabled. Thus targeted kprobe/kretprobe or supported BPF entry/return instrumentation is a plausible way to capture built-in return values without replacing the stock kernel. Actual symbol probeability, permissions/lockdown, verifier constraints and safe argument access must be checked on a future authorized baseline; config alone does not guarantee usability. Function graph can correlate ordering, but cannot alone satisfy signed-return capture here. CCF trace_clk_set_rate_complete is not provider-result evidence.

MSM-only source instrumentation cannot insert log statements inside the already running built-in GCC/CCF. If dynamic hooks cannot supply needed update/register data safely, stop at the incomplete observational design and request authorization for a separately reviewed provider-instrumentation approach; do not quietly rebuild/replace the kernel. No provider patch, tracefs mutation, hook attachment, or register access was performed now.

## Decision criteria for the eventual trace

Confirm model only if OPP enabled→false→true and stored/rounded35.7MHz appear, shared VCO programming actually down/up occurs, and pixel UPDATE stalls during that window. Localize loss of CMD_PCLK_ACTIVE to restore, byte retune, pixel restore or kick. If clocks/ack/lock remain good yet only packet2 fails, reassess buffer/trigger arbitration/re-arm; if DONE occurs but handler misses it, raise IRQ confidence. Observation alone comes first; a later experiment should change only one justified mechanism, not combine fixes.
