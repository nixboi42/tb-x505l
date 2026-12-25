# B1_NOT_CAUSAL_AS_A_GROUP

The one authorized subtraction test reproduced the working display. User reported “Fully functional”, then confirmed “exactly as before, all functional and smooth: backlight, brightness, 16.67ms”. This includes image, brightness and backlight controls. The 16.67ms figure is the user's observation, not an independently measured frame interval. Touch is outside the criterion.

Canonical working baseline is now frozen Probe-12 minus post-PHY group minus SET_A minus audited B1. B2 and explicitly preserved shared support remain. See NEW_WORKING_SUBTRACTION_BASELINE.json for reconstruction and identities. Prior Probe-12/clean/02/03 artifacts are untouched.

## Exact experimental delta

One file, `drivers/gpu/drm/msm/dsi/dsi_host.c`, 64 deletions, zero additions; b1-only.patch is the full exact diff. Nine ordinary direct pr_info sites and their logging-only guards were removed:

1. `tbx_dsi_trace_regs`: direct stage register dump; twelve DSI register-read argument callsites plus timestamp. Its original tbx04_snapshot remains.
2. `dsi_cmds2buf_tx`: packet metadata/payload/time log.
3. Same: packet_result metadata/payload/time log.
4. Same: packet_timeout metadata/payload/time log.
5. `dsi_host_irq`: direct raw/DONE/mask log and its logging-only guard.
6. `dsi_host_transfer`: ordinary transfer metadata/payload/time log and its logging-only guard.
7. `msm_dsi_host_xfer_prepare`: xfer_pm return/time log.
8. Same: xfer_rate return/request/current/parent/time log; three clock-rate queries and parent lookup removed.
9. Same: xfer_enable return/time log; three enable-state queries removed.

Eight explicit ktime_get_ns argument callsites were removed. No functional counter, locking/barrier/write/delay/wait was removed. Actual DMA bytes/submission/completion, panel's verified command sequence/waits, IRQ clearing/masking, functional PM/clocks/OPP and stock PHY timing remain unchanged. Frequencies and individual registers are enumerated in B1_B2_AUDIT.md. Full source identity, exact nine-block removal reconstruction, ordered functional/B2 call equality and git diff --check passed before build.

## Retained B2 and shared support

B2 is unchanged: eight probes target update_config, clk_pixel_set_rate, clk_byte2_set_rate, clk_byte2_determine_rate, clk_pixel_determine_rate, clk_rcg2_configure, regmap_read, regmap_mmio_write. Their entry/return callbacks, setup/cleanup, arm/begin/end/flush, first-two-command buffered windows, 192 event/four IRQ records, per-instance data, MMIO mapping, bounded nofault DMA/CCF/name copies, timestamps and release/acquire IRQ publication remain. Composite original DSI/DMA/IRQ context is B2 support, not a replacement B1 measurement.

Original provider snapshots retain pixel CMD/CFG/M/N/D, byte CMD/CFG, six CBCRs, PHY/PLL state, CCF rates/parents/counts and PM count. Sparse VCCA getters/logs, PLL/VCO logs, power_pm/rate/enable and host-enable TBX06 snapshot remain. No new readback was added. B1_B2_AUDIT.md lists offsets and callback/buffer/synchronization details.

Shared support retained: host layout/includes, command sequence, IRQ sequence and timestamp, DMA/GCC/PHY fields, owner/window/order/buffer/drop state, atomic IRQ slots, cmd_mutex/intr_lock and existing barriers/completions. Two legacy error-clear counter increments and field remain unchanged outside the ordinary direct-log delta; their sampler consumer was already removed.

Framework caveat: local arm64 kprobe arm/disarm paths reach text patching with stop_machine_cpuslocked and irqsave patch locking; enable/disable takes kprobe_mutex. This synchronization is a concrete remaining behavioral influence, not proof of the causal mechanism. Latency/contention was not measured. No global clock behavior was changed.

## Build and deployment identities

Clang 22.1.8 / pahole 1.31; separate source/build/objects-subtract04; module-only; no post-build stripping. Config unchanged. Source relationship RELATED_SOURCE, not exact proven stock identity.

- MSM SHA256: `168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd`
- Package SHA256: `994af390b2c59d098511218d07ef7cb17600c83336aa7bb06b3280c691913857`
- AArch64, release `7.1.3-msm89x7`, this_module `0x500`.
- Vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; KCFI init `0x6fbb3035`, 241 type IDs; MODVERSIONS disabled both sides.
- Frozen UBWC, panel and reviewed DTB reused byte-identically. Complete package paths/count/modes/hashes and on-tablet ABI pass. No Image/boot.img. Deployment BTF absent as in the working baseline; BTF_MODULES remains configured to preserve struct module layout.

## One controlled boot and insertion

Prior working boot and full existing logs/state were preserved off-tablet before reboot; PRE_REBOOT_GATE.md records checksums. Exactly one reboot issued. Brief SSH unavailability resolved through read-only authorized range discovery; pinned host key matched at .27. No second reboot.

Fresh boot: `<UUID>`.

Before transfer, Stage-B baseline PASS: kernel/architecture, reviewed DTB, one modprobe.blacklist and no kernel blacklist, MSM/UBWC/panel absent, simpledrm/card0 active, no stock probe, boot/config/module-tree hashes unchanged. The on-tablet baseline/package/ABI gates passed again before loading.

Host journal stream was confirmed by a pre-probe marker before loading. Five ordinary support dependencies each rc=0, with MSM/UBWC-absence guards. Exact-path UBWC rc=0; panel rc=0; MSM rc=0. MSM start/end `2026-10-05T18:32:13+03:00` (uptime 420.58 to 420.66). One insertion-attempt flag only, no unload/reload or retry. Native DRM initialized on minor1; passive captures show connector/mode/framebuffer state and usable SSH.

## Retained observations and limits

139 TBX505X_TRACE lines in the final host stream. B1 direct strings and SET_A/post-PHY markers absent. Retained first-two-command capture: 50 event records, zero dropped, two IRQ records, all probe entry/return missed counters zero, all eight arm/disarm operations report failed=0.

VCCA acquisition/enable trace: ret=0, enabled=1, 1,140,000uV. Sparse power PM/rate/enable succeeds. PLL lock is1 in all 48 retained snapshots. Pixel 71,400,000Hz; byte 53,550,000Hz; VCO CCF 1,713,600,000Hz. Final passive clk_summary agrees with active pixel/byte/escape clocks; escape19.2MHz.

Pixel UPDATE zero in46 snapshots; byte UPDATE zero in46. Pixel CMD0, CFG0x100, M1/N0xff/D0xff; byte CMD0/CFG0x101. Pixel/byte/escape CBCR0x1 with enable1/off0 in the command snapshots. Four provider records are rate-determination callbacks, all signed ret=0. Byte calculation35.7MHz is a candidate, NOT evidence of an actual hardware drop: snapshot CCF-visible byte remains53.55MHz and VCO1.7136GHz. No update_config/set-rate execution record occurred in these windows; do not confuse hook-registration ret=0 with a provider execution return.

First two retained transfer exits ret8 and ret4, respectively; IRQ snapshots each show raw0xa220aa03, DONE1/mask1, post-ack0xa220aa02, CMD_PCLK_ACTIVE1, PLLlocked1. Full209-command completion is UNKNOWN from diagnostics because B1 logging was intentionally removed; successful native image is user evidence, not a regenerated packet audit.

FIFO early-video overflow, MDP underrun sampling and frame progression remain UNKNOWN because SET_A measurements were removed. Standard kernel logs were preserved; no explicit overflow/underrun, DMA timeout, BUG/Oops/panic report found. This is not equivalent to a hardware-counter proof of absence. Sparse host-enable timeout field was0; no HS-timeout investigation performed. PHY error0x88888 remains a comparison value, not a leading failure indicator.

User control observations coincide with later normal power/re-enable traces; no agent-induced brightness/blanking experiment occurred. Passive cached brightness changed from1188 to674/4095 and final bl_power0. No actual_brightness/DCS getter was read. No button/brightness tests were requested after clarification.

## Decision and next split — proposal only

`B1_NOT_CAUSAL_AS_A_GROUP`: high confidence for this single tested boot and audited group removal. Ordinary synchronous direct command diagnostics are not required together for successful startup while B2 remains. This does not prove universal independence, eliminate interactions or identify a specific mechanism.

Resulting primary search set: B2 plus explicitly preserved shared support. Preserve this new successful subtraction as canonical.

Proposed next split: separate the eight provider kprobe registration/arm/disarm/trap/return callback execution paths from ordinary retained synchronous snapshots/buffer flushing and sparse PHY/VCCA/PLL/power observations. A future static audit must establish shared-support boundaries before choosing a coherent subtraction; prioritize framework synchronization as one candidate, not a proven fix. No patch, complementary experiment or next build has been implemented.

Stopped after evidence preservation. No further reboot, unload/reload, retry, delay/readback/barrier, clock manipulation, production-tree modification or GPU work.
