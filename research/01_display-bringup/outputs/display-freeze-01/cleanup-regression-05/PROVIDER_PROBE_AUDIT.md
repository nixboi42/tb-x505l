# Pre-change audit: remove B2-PROBE only

Canonical incoming source is cleanup-regression-build-04: frozen Probe-12 minus post-PHY group, SET_A and B1. Incoming MSM SHA256 `168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd`; package `994af390b2c59d098511218d07ef7cb17600c83336aa7bb06b3280c691913857`; evidence `9b9f3e0bfd21d51a5709521bab960b6e338865df19152efccbf8a5bf56d82b88`. Those three local artifacts were rehashed before any source modification. Host hash `32c132702eb2a910df0c42e5ba89441956368b16d5d6a562c788dd1083cc6b8a`, header `323cf9a7e83057a298d8e8630fc479f1e1a101c81ca2b16201c903ec21cab42f`. Full source/mode/symlink gate must pass independently before build. Tablet untouched during audit/build/package phase.

## Eight targets and callback execution

All are kretprobes with framework entry pre-handler dispatch to `tbx04_entry` and return dispatch to `tbx04_return`; no custom post-handler. Initially KPROBE_FLAG_DISABLED, maxactive16 per target, sizeof(tbx04_call) instance data. Eight global target objects, not per-CPU diagnostic buffers. Registered during DSI0 setup, enabled before command1 and2, disabled after each. Calls on other CPUs/tasks may still trap while armed, but owner/host/interrupt checks reject their diagnostic capture. Counts below are records in the previous successful capture, not all global trap invocations.

|Target|Diagnostic kind / path|Entry / return actions|Prior retained capture frequency|
|---|---|---|---|
|update_config|RCG update acknowledgment during provider configure/set-rate|Entry resolves offset and stores active update-instance pointer; captures RCG before. Return captures after, signed return, poll/write counters and timestamp; clears pointer.|0 execution records; hook registration success is not an execution return.|
|clk_pixel_set_rate|Pixel provider set_rate|Argument rate/parent and cached core fields/name, RCG before/after, signed return/end timestamp.|0 execution records.|
|clk_byte2_set_rate|Byte provider set_rate|Same bounded provider capture for byte CMD/CFG.|0 execution records.|
|clk_byte2_determine_rate|Byte determine_rate in OPP request|Reads request frequency at entry; calculated/parent frequency at return; before/after RCG.|2 records, one in each first-two command window.|
|clk_pixel_determine_rate|Pixel determine_rate during restoration|Same determine-rate capture.|2 records.|
|clk_rcg2_configure|Configure path underlying RCG rate programming|Offset/core identity, before/after RCG and signed return; observes configure but is not update_config itself.|0 execution records.|
|regmap_read|Read wrapper potentially used by UPDATE polling, and other callers globally|Only active update-instance and matching offset qualify; count entries, hook at most first2 read returns, nofault copy successful read output into shared active update counters.|Global entries UNKNOWN; no update execution record in prior capture, so no diagnostic poll samples. Does not instrument internal _regmap_read.|
|regmap_mmio_write|MMIO regmap write backend, potentially UPDATE/config operations|Only active update-instance/matching offset qualify; save write argument; successful return increments update write counter/value.|Global entries UNKNOWN; no update execution record in prior capture. Observes original writes, performs no new hardware write.|

None is a direct clock enable/disable probe. They can execute within determine/set/config operations caused by link/OPP handling. Global wrapper traps can occur for unrelated regmap users in enabled windows, even if rejected immediately.

### Diagnostic side effects common to eligible provider entries

`tbx04_reserve` writes a shared192-slot process buffer under existing cmd_mutex/owner gating (no added handler mutex). Updates used/order/drop counters; timestamps ktime_get_ns, raw CPU/pid. Provider entries copy kernel words/name bounded-nofault, inspect cached old/new rate and request, read RCG pixel5 registers or byte2 registers. Returns perform another matching RCG read, signed return store and end timestamp. Provider-only update pointer uses WRITE_ONCE; regmap handlers update ordinary per-instance counters. No diagnostic handler atomic operation or explicit barrier is added beyond READ_ONCE/WRITE_ONCE; kernel framework synchronization is separate. No printing inside callbacks; provider records print during existing end-of-packet2/error flush. Probe-only registration, arm/disarm and missed-counter print sites also execute outside callbacks.

## Framework effects (verified from matching local source)

kernel/kprobes.c enable_kprobe/disable_kprobe take kprobe_mutex. arm64 arch_arm_kprobe patches BRK64_OPCODE_KPROBES; arch_disarm_kprobe restores the instruction. aarch64_insn_patch_text uses stop_machine_cpuslocked and patching uses irqsave locks. Four8-target enable/disable windows can produce up to32 transitions for the first two commands when all targets transition; exact measured text-patch count/latency UNKNOWN. Registration allocates/initializes framework instance/return-hook state; unregister/cleanup paths have synchronization including RCU. Do not infer RCU waits on every enable/disable call.

Trap processing uses architecture per-CPU current_kprobe/control-block state and exception/return-hook execution, unlike the global diagnostic buffer. This can alter instruction execution latency, exception/preemption/interrupt context, provider-call timing and lock contention. It can change temporal ordering relative to devices/IRQs even without driver register writes. Handler reads/nofault copies add latency and possible readback effects. Framework synchronization can affect all CPUs during text patching. Actual contention, time added, preemption interval and causal mechanism are UNKNOWN; do not equate this with a simple fixed delay.

## Split and shared support

### Remove B2-PROBE

- kprobes include; probe-only core NEW_RATE/RCG_HW constants and kprobe ABI assertions.
- tbx04_call, active update pointer, probe-kind enum, probe object type, TBX_PROBE constructor, eight-object array.
- tbx04_entry / tbx04_return callbacks including all probe-only provider reads/counters/writes.
- tbx04_arm, its begin/end calls and hook_window log; registration/unregistration loops, hook registration/ready-success/missed logs.
- Provider-kind flush branch only. Remove no snapshot flush statement.
- Setup locals used only to count/log registrations and probe-only cleanup loop.

Provider records share the event array with snapshots, so do NOT remove/repack tbx04_event or192-slot array. Its fields requested/calculated are also PLL observations; old_rate/polls/clock are also DMA-byte metadata. Preserve even unused provider-only field storage to avoid cosmetic layout changes. This is a shared buffer, not a remaining probe-only buffer. No separate probe-only buffer remains after tbx04_call/objects are removed.

### Retain B2-SNAPSHOT

|Behavior|Classification|Retained exact operations|
|---|---|---|
|tbx04_on/reserve/core/word|COUNTER, TIMESTAMP, SYNCHRONOUS_READ, OTHER|First-two/owner/interrupt gating, bounded nofault cached core reads, slot/order/drop accounting, timestamp/cpu/pid.|
|tbx04_snapshot/rcg|SYNCHRONOUS_READ, TIMESTAMP|Pixel CMD/CFG/M/N/D at GCC4d000..010; byte CMD/CFG4d044/048; CBCR4d084/094/098/07c/080/088; PHY3e0/3f0/3f8/3e8/060/2e8/048;11 DSI registers, cached rates/counts/parents and atomic PM count, entry/end times.|
|tbx04_dma|SYNCHRONOUS_READ, OTHER|Existing pre-kick snapshot and bounded up-to8 nofault DMA-byte copy; no formatting/submission change.|
|tbx04_irq|SYNCHRONOUS_READ, COUNTER, OTHER|Four-slot atomic IRQ reservation; post-ack INTR_CTRL/STATUS0/CLK_STATUS/PLLSTAT0; supplied IRQ timestamp; smp_store_release / smp_load_acquire publication.|
|PLL callback msm_dsi_tbx04_pll_trace|SYNCHRONOUS_READ, OTHER|Existing snapshot plus requested/quantized fields.|
|tbx04_flush|SPARSE_LOG, SYNCHRONOUS_READ|Two original lines per snapshot in existing order, IRQ lines, existing summary; same packet2/error trigger. Provider-only lines disappear. No replacement telemetry.|
|Sparse VCCA/PLL/PHY/power/TBX06|SYNCHRONOUS_READ, SPARSE_LOG, TIMESTAMP, COUNTER|Existing regulator enabled/voltage observations, PLL-lock/VCO logs, PM/rate/enable logs, bounded host-enable video state and sparse counters, unchanged source.|
|GCC mapping/setup cleanup|OTHER|Same OF resource validation/mapping/node-put, host publication, devm cleanup, iounmap and owner/host clearing. Successful hook-registration log removed without a new replacement.|

### Retained synchronization and structure

cmd_mutex, intr_lock, WRITE_ONCE/READ_ONCE owner and host, atomic IRQ slots and PM count, release/acquire publication, functional DMA barrier/completion and all window assignments remain. First-two capture eligibility and begin/end snapshots remain; only arm/disarm calls disappear. Host struct layout/sequence/IRQ timestamp/DMA/GCC/PHY state remain. Existing legacy error-clear counters remain outside this delta. No clocks/OPP/PM/PHY/panel/provider functional source changes. Removing provider records naturally changes buffer occupancy/order numbers and deferred total printing volume; no snapshot added/reordered/replaced.

## Experimental choice

Remove B2-PROBE, retain B2-SNAPSHOT. Full file/mode/symlink identity; exact one-header diff; byte-identical retained function bodies, snapshot flush statements, host and PHY files; no probe operations/symbols in source/binary; diff-check; ABI/package gates required before tablet access. One hardware boot/insertion only. If working, tiny read-only existing GPU-node/log snapshot is allowed; no GPU bring-up.
