# Probe-04 instrumentation side-effect audit — PASS

Static gate result: **PASS FOR ONE CONTROLLED HARDWARE PROBE**.

Final MSM SHA256: `b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2`.

Scope: the complete diff from accepted Probe-03 behavior to the disposable Probe-04 source. The accepted VCCA fix, DSI error propagation, panel data and prior tracing remain unchanged. Every additional hunk is classified `TRACE_ONLY` in `HUNK_CLASSIFICATION.md`.

## Verified non-behavioral properties

- No added clock-controller, DSI, PHY, DMA, IRQ-mask or packet-data write exists. The helper uses only bounded `readl`, cached-field reads and `copy_from_kernel_nofault`.
- No added rate, parent, enable, disable, regulator, OPP or runtime-PM operation exists. The pre-existing ignored `dev_pm_opp_set_rate(..., 0)` call is still executed exactly once in the same order; Probe-04 only stores its otherwise ignored return for observation and never branches on it.
- No original return value, argument, decision, timeout, wait, completion, IRQ acknowledgment, error path, packet byte or clock ordering is changed.
- Probe handlers do not sleep, allocate, acquire explicit locks, call printk, call CCF/regmap APIs, alter arguments/returns, or introduce delays. They perform bounded nofault/cached/MMIO reads and fixed-array stores only.
- Provider events are held in a preallocated 192-entry buffer. Overflow, kprobe entry misses and kretprobe misses are reported; no record allocation occurs.
- `regmap_read` entry interception counts every matching update poll but installs return capture for only the first two reads. It never prints 500 iterations. The final `CMD_RCGR` is read once when `update_config` returns, so the trace distinguishes first/second samples from final state.
- All eight kretprobes are registered disabled. They are armed only from normal process context for packet 1, disabled after its complete transfer/restore, then separately armed for packet 2 and disabled after it. The owner task, DSI0 and sequence 1/2 filters guard detailed collection.
- Provider records are printed only after hooks are disabled and packet 2 finishes (or after an earlier transfer failure), outside provider callbacks and IRQ context.
- IRQ capture is a four-entry preallocated buffer. It runs after the original interrupt acknowledgment and completions, adds no printk before completion, and records only safe owned DSI/PHY MMIO.
- Direct DSI/PHY snapshots require `power_on`; the last restore snapshot occurs before runtime-PM release. No post-release aperture read was added.
- DMA bytes are copied once, bounded to eight bytes, while the existing GEM vmap is still held in the builder. No remap, reference-count or coherency operation was added. Read failure is explicitly recorded.
- Diagnostic field reads carry an `invalid` counter so a failed nofault read is not silently presented as a trustworthy zero.

## ABI and hook checks

- Live BTF and build-time assertions agree on: `struct kprobe=120`, `struct kretprobe=160`, `kretprobe_instance.data=48`, handler offsets 120/128, `rph=24`, and `kretprobe_holder.rp=0`.
- The five CCF/RCG private offsets used by the observer were separately checked against preserved live BTF.
- All eight intended hook symbols and the required helper exports were confirmed in preserved live symbols/Module.symvers.
- Built artifact: AArch64, exact `7.1.3-msm89x7` vermagic, `.gnu.linkonce.this_module=0x500`, KCFI module-init type `0x6fbb3035`, MODVERSIONS disabled, module BTF absent as in the accepted deployment artifact.

## Known observational perturbation

Kprobes necessarily add entry/return traps, and compact MMIO snapshots add bounded latency. This experiment cannot claim zero timing effect. Exposure is restricted to each first-two-packet transfer window, provider printk is eliminated, polling prints are eliminated, and the trace records start/end timestamps, missed events and overflow. Any sequence change from Probe-03 must be treated as a possible instrumentation effect, not automatically as hardware causality.

Runtime hook-registration failure or lost/overflowed evidence makes the result incomplete; instrumentation never changes MSM initialization behavior to hide or repair such a failure.
