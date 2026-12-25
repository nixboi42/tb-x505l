# Audited split before source modification: remove B1, retain B2

Incoming canonical working baseline is cleanup-regression-build-03: Probe-12 minus post-PHY group minus SET_A. MSM `0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541`; package `62a40e3812716d58b66a9dbd5bcde3117a868bf104d6c544ad4df4aa23421144`; evidence `771c9dff14017ead46c1b85b05bd3edd772cdb8b6be08e59f1ade7369a71224b`; successful boot `<UUID>`.

## B1: ordinary direct command-path logging/readbacks

All changes are in `drivers/gpu/drm/msm/dsi/dsi_host.c`. Remove exactly nine ordinary pr_info statements and their logging-only guards/argument evaluation. Eight explicit ktime_get_ns argument calls disappear; the IRQ timestamp is shared with B2 and stays. No functional locking, barrier, write, delay or counter is removed.

|Function / incoming source lines|Direct B1 operation|Frequency / removed reads|
|---|---|---|
|`tbx_dsi_trace_regs`, 216–230|Direct stage=%s register dump and timestamp|Called before/after first three DMA kicks (six normal calls) and on DMA timeout. Twelve ordered `dsi_read` arguments: CTRL, STATUS0, CLK_STATUS, INTR_CTRL, CMD_DMA_CTRL, DMA_BASE, DMA_LEN, TRIG_DMA, FIFO_STATUS, ACK_ERR_STATUS, TIMEOUT_STATUS, DLN0_PHY_ERR. Remove these direct reads/log, not its first `tbx04_snapshot` call. C argument evaluation order is not specified.|
|`dsi_cmds2buf_tx`, 1625–1643|`stage=packet`, `packet_result`, `packet_timeout`, payload formatting and three timestamp sites|Packet first3; result seq<=256 or short/error; timeout-only extra log. Reads bounded first4 payload bytes for formatting. Actual DMA call, return/error reporting and packet contents untouched.|
|`dsi_host_irq`, 1803–1810|Direct `stage=irq` log and logging-only sequence/DONE/error guard|DMA_DONE/error IRQs after command sequence starts, plus first3. Uses existing raw status, no new hardware read in this print. IRQ timestamp/sequence and `tbx04_irq` remain.|
|`dsi_host_transfer`, 1885–1890|Direct `stage=xfer` log, tx-buffer predicate/formatting, timestamp|Each nonempty TX, no sequence cap. Actual command mutex, sequence increment for B2, begin/end and manager command submission remain in order.|
|`msm_dsi_host_xfer_prepare`, 2297–2327|Direct `xfer_pm`, `xfer_rate`, `xfer_enable` logs and three timestamp sites|First3 or failing operations. Removes logging-only clk_get_rate(pixel), clk_get_rate(byte), clk_get_parent(pixel)+clk_get_rate(parent), and three __clk_is_enabled queries. Original PM/rate/enable calls, provider snapshots and error unwinds unchanged.|

This ordinarily removes about three direct emissions per successful initialization command (transfer/result/IRQ), plus bounded detailed first-command observations. Not a measured execution-time reduction. Normal kernel error/debug reporting is not B1 and remains. No command data, packet header, wait, timeout, IRQ acknowledgment or functional PM/OPP operation belongs to B1.

## B2: unchanged provider/kprobe and sparse power/PHY observations

Keep `dsi/tbx_probe04_trace.h` byte-identical, every existing tbx04 callsite/condition/window assignment and its relative functional boundary intact. The entire provider-buffer capture is indivisible in this experiment: although its composite records include DSI/DMA/IRQ context, their first-two-command snapshots, `tbx04_dma` bounded bytes, pre/post-kick/timeout snapshot calls and IRQ records are B2 support, not the ordinary direct B1 duplicate dump. No B2 record or measurement is newly added.

Eight targets, all using `tbx04_entry` / `tbx04_return`, maxactive16, initially disabled:

1. `update_config` (TBX_UPDATE)
2. `clk_pixel_set_rate` (TBX_RATE)
3. `clk_byte2_set_rate` (TBX_RATE)
4. `clk_byte2_determine_rate` (TBX_DETERMINE)
5. `clk_pixel_determine_rate` (TBX_DETERMINE)
6. `clk_rcg2_configure` (TBX_CONFIG)
7. `regmap_read` (TBX_POLL)
8. `regmap_mmio_write` (TBX_WRITE; observes original writes, makes no diagnostic write)

Callbacks/helpers retained: reserve/on/word/core/rcg/snapshot, entry/return, setup/cleanup, arm/begin/end/flush, irq, DMA-byte capture and exported `msm_dsi_tbx04_pll_trace`. Registration occurs once during host setup; all eight enable/disable calls around each first-two transfer remain; provider/IRQ paths collect without printing there, buffer flush after packet2 or failure remains. Poll entries counted but only two successful-return samples hooked. No loop-print flood.

Buffers/state retained: 192 `tbx04_event` records, four IRQ records, eight probe objects, per-instance `tbx04_call`, window/owner/order/used/dropped/update pointers, atomic IRQ-used count, DMA pointer/length. Nofault bounded CCF/name/DMA copies remain. Timestamps remain at reservation, provider return, snapshot end and IRQ; deferred packet2 flush and hook-ready/window/missed logs remain.

Provider MMIO retained:

- GCC pixel RCG offsets 0x4d000/004/008/00c/010 (CMD/CFG/M/N/D); byte CMD/CFG 0x4d044/048.
- Six CBCR offsets 0x4d084, 0x4d094, 0x4d098, 0x4d07c, 0x4d080, 0x4d088.
- PHY 0x3e0/3f0/3f8/3e8/060/2e8/048; cached CCF rates, parent, prepare/enable counts and PM usage-count read only.
- Composite DSI STATUS0, INTR_CTRL, DMA_LEN, TRIG_DMA, CLK_STATUS, TRIG_CTRL, CLK_CTRL, LANE_STATUS, DLN0_PHY_ERR, CMD_DMA_CTRL, FIFO_STATUS.
- IRQ record post-ack INTR_CTRL, STATUS0, CLK_STATUS and PHY STAT0; published with smp_store_release and read with smp_load_acquire.

Sparse B2 retained: generic PHY VCCA enabled/voltage getters and log after real bulk enable; 12nm VCO-before/after callback and PLL lock log; host power_pm/power_rate/power_enable logs; bounded host-enable DSI snapshot and TBX06 deferred logger/counters. Post-PHY group and all SET_A runtime activity stay absent. No VCCA vote, PLL programming, OPP behavior or PM reference is removed.

## Synchronization and shared infrastructure

The known-good local kernel source was inspected, not inferred from printk: `kernel/kprobes.c` enable/disable take kprobe_mutex; register/unregister and relevant cleanup paths include RCU synchronization; arm64 `arch_arm_kprobe`/`arch_disarm_kprobe` call `aarch64_insn_patch_text`, whose `arch/arm64/kernel/patching.c` implementation uses stop_machine_cpuslocked and irqsave patch locking. Up to32 enable/disarm operations occur around two transfers if all eight probes transition each time. Actual per-operation latency/contention is UNKNOWN. Trap/return-hook callbacks add execution and potentially exception/preemption/IRQ-context effects; no claim of a measured fixed preemption duration or every path taking an RCU wait. B2 adds substantial synchronization beyond logging and is explicitly retained.

Existing cmd_mutex, B2 owner gating, atomic IRQ slots, READ_ONCE/WRITE_ONCE and release/acquire record publication remain. All functional intr_lock, DMA wmb and completion semantics remain. Diagnostic getters do not hold an added clock/PM vote. GCC mapping/OF lookup/node-put, devm cleanup and nofault copies remain.

Shared infrastructure is not cosmetic cleanup: keep tbx_trace_seq increments, tbx_irq_seq and unconditional IRQ ktime timestamp feeding the B2 collector; preserve host structure layout, DMA/GCC/PHY fields, logger includes and provider header. Two legacy error-clear counter increments/field also stay unchanged, outside the ordinary direct-log B1 scope (sampler consumer already removed); their retention is explicitly accounted for rather than silently changed. Thus B1 removal is not a claim that every command-path timestamp/counter or MMIO read disappears—B2's original shared/composite capture remains.

## Choice and constraints

Remove only B1. Keep B2 unchanged to test high-frequency ordinary command overhead independently of provider synchronization. Full current-working source comparison, exact diff, functional/B2 operation equality and git diff --check are mandatory before build. No tablet access until static/build/ABI/package gates pass. No new instrumentation replaces removed B1 measurements; FIFO/frame/MDP observations removed with SET_A remain UNKNOWN.
