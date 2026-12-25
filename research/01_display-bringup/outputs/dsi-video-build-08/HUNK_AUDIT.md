# Probe-08 per-hunk review

Every hunk in probe08-only.patch is TRACE_ONLY. No removed/replaced functional driver line.

1. dsi_host.c header include: diagnostics only. New helper: existing powered-host guard, five previously audited status reads/two monotonic timestamps and original-clear trace-private counter read. No writes or changed functional return.
2. tbx_probe08.h new file: compact record/prototype/deferred macro, no hardware behavior.
3. tbx_probe07_video.h includes/constants/record/global fields: fixed trace-private storage/capture limits; no driver fields or hardware settings changed.
4. Fine collector: frame/line-gated bounded status/control reads, fixed records, measured overhead, diagnostic-only stop flags. No polling loop/hardware write/CCF/allocation/printk/sleep. First overflow disables high-resolution sampling BEFORE expanded reads. Compact last-clean control is retained rather than reconstructed later.
5. Deferred emission changes: probe08 labels, summary/fine records and retained coarse full records. Runs only on closed buffer; no hardware reads in emitter. Fine and expanded timestamps separate.
6. Timer callback changes: selects compact versus original coarse diagnostic collector, diagnostic-only counters/stop caps/25us versus500us wakeups. Changes observation scheduling only; no controller timeout, clock or driver wait changed.
7. Diagnostic init/start changes: error label only, arm fine trace after original input enable with same cleanup guard. Baseline existing-overflow path does not pretend a clean edge.
8. Diagnostic VSYNC helper: skips costly full diagnostic read while fine sampler owns first-window capture; original encoder VSYNC callback/IRQ clear/wakeup and Probe06 traces remain byte-identical.

Existing lifecycle cancellation guards retained before power-off/mapping release. Compact gate reads included in measured8us budget; one expanded read occurs after fault and is exempt from the compact budget because fine capture is already stopped. All critical unrelated source/config/parent patch comparisons pass. Timing overhead is bounded and measured, not asserted absent.
