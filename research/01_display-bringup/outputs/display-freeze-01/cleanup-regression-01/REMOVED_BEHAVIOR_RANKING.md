# Removed behavior ranking after the positive exact Probe-12 control

Classification prescribed for this result: CLEANUP_REGRESSION_CONFIRMED. High confidence that the frozen stack works on this control boot while the same clean artifacts failed visually twice. Confidence in any **individual** timing/readback mechanism remains at most MEDIUM. A one-positive/two-negative experiment is not an exhaustive elimination of nondeterministic/environmental confounding.

| Rank | Candidate removed behavior | Strength | Evidence and limit |
|---|---|---|---|
|1|Post-PHY-enable analog/status/timing register readback and logging; VCCA/PLL surrounding observations|MEDIUM|Immediately follows real rail/PHY/PLL state transitions and precedes continuous video. Ordered MMIO may flush/serialize posted writes; observations add settling time. Real writes/waits are identical. No clean event timestamps or demonstrated clear-on-read behavior isolate this effect.|
|2|Before-interface snapshot/prepare and atomic/SSPP/LM readbacks|MEDIUM|Powered DSI/DPU reads and an irqsave sampler prepare lie immediately before the unchanged interface timing-enable call. Both successful runs have display-on→interface about11.53ms; clean duration UNKNOWN. No proof those reads, rather than their latency, are causal.|
|3|Per-command transfer/packet-result/IRQ logs and first-two-command kprobe synchronization/buffer flush|MEDIUM|Diagnostic activity throughout209-command initialization and rate transitions is real execution overhead. Hook enable/disable adds synchronization; packet2 buffered dump can materially space following commands. No explicit sleep was removed and stock command waits remain; printk alone is not established causal.|
|4|Early video hrtimer/IRQ observation and deferred work scheduling|WEAK to MEDIUM|Timer arm130us, fine9us and coarse500us sampling changes early CPU/IRQ load. This working control missed the fine line15–18 window entirely (zero fine records), weakening an explanation that requires those exact six fine reads from original success; coarse/natural snapshots remain. No hardware/PM/clock write in sampler.|
|5|Atomic/FB dma_resv_trylock sampling, CPU memory reads and imageblit wrapper|WEAK|Real locking/cache/read traffic at setup and commit is removed; rendering callback remains identical. No fence/cache-flush/pin/refcount change or missing rendered content proved. A startup scheduling effect remains possible.|

PM/CLOCK_REFERENCE_CHANGE as a removed functional vote ranks WEAK: the actual PM and branch operations/OPP retention are preserved; diagnostic getters read counts/rates rather than holding refs. ERROR_PATH_CHANGE on the target is also WEAK: the new board/ID guard accepts this reviewed target and native DRM initialized on both clean failures. No functional barrier was removed, but ordered MMIO observations can themselves add ordering.

## Environmental controls and unisolated concurrency

Current frozen control begins with cached brightness40, same as the failed rechecks, then user reports working brightness/backlight off. Ordinary brightness transactions interleave with panel startup: seq202 `51 00 28` occurs during the page2 120ms wait before the page0 init tail. Original success also included an auxiliary brightness getter during its sleep-out wait. The agent did not issue these transactions in the control. Host command-mutex serialization does not prove an entire panel sequence cannot be interleaved. This is a separate startup-race/control concern, not grounds to reinterpret packet2 or modify the stock209 sequence.

No missing stock60/120/10ms wait was found; the separately parsed stock1ms post-init property has no proven missing mandatory phase in this Linux path. No new delay is recommended as an assumed fix.

## One recommended next experiment — NOT implemented or performed

An exact-Probe-12-based **single-boundary reduction control**: remove only the post-PHY-enable `analog_on` and `stock_timing_pre_video` readback/logging group, leaving every functional write/wait and all other instrumentation byte-equivalent. Compare visual startup against this positive frozen control, with initial cached brightness and ordinary userspace activity recorded consistently. A negative result would narrow the significant group to that boundary, but would still not distinguish readback ordering from logging latency; subsequent isolation would need separate authorization. A positive result would downgrade rank1 and move to another individually reviewed control later.

This is a recommendation for review, not a patch, build, deployment, or authorization to continue. No code is changed. No speculative sleep, timing-byte, clock, sequence or GPU fix is proposed.
