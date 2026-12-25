# Probe-06 instrumentation side-effect audit

STATIC_INSTRUMENTATION_REVIEW_PASS. INSTRUMENTATION-ONLY BEHAVIORAL DELTA relative to accepted Probe-05; its clock workaround is retained unchanged.

The saved checkpoint full diff SHA256 is cdcd46338950aeab5431aa7248e9a08832f3e7af2962ce37b5eb32f4bca1c60f. Checkpoint status/full/11-file-only diffs are preserved separately. The existing source was neither discarded nor recreated. Two build-only corrections: DSI ownership resolved through dpu_kms->base.dsi rather than dev_private; unexported _printk_deferred replaced with its identical exported vprintk_emit(0, LOGLEVEL_SCHED, NULL, fmt, args) backend. Both are trace-only.

Reviewed all hunks of probe06-only.patch against the accepted Probe-05 tree:

| File | Observation / side-effect review |
|---|---|
| msm_atomic.c | First four tail/modeset snapshots of existing atomic objects and modes; no mutation, extra commits or MMIO before runtime PM. Objects remain within original commit lifetime. |
| msm_fbdev.c | Allocation metadata; first two imageblit calls sampled at bounded eight-byte CPU-mapped offsets. Original generated imageblit/render/damage callback executes exactly once with unchanged arguments. Fillrect/copyarea callbacks match fb.h's original macro. No extra framebuffer write/flush or FBINFO change. |
| msm_mdss.c | First three display child0 IRQs, using existing status value; no new status read, clear, mask or IRQ enable. |
| tbx_probe06.h | Board-scoped diagnostic counters and monotonic timestamp/CPU/PID; deferred legacy-console emission avoids synchronous fbcon recursion. No worker, timer, sleep, busy loop or instrumentation polling. |
| dsi/dsi.h | Internal trace-helper declaration only. |
| dsi/dsi_host.c | At most twelve powered-host snapshots of control/timing/status registers through existing 6G-offset accessor. No clocks/OPP/PHY writes or refcounts; no clock-framework query in IRQ context. Existing Probe-05 OPP helper and call sites are byte-identical. |
| dpu_plane.c | First four post-programming selected SSPP readbacks and layout intent; no write/address modification. |
| dpu_crtc.c | First four existing mixer/CTL routing readbacks, catalog-selected instances; no flush/stage modification. |
| dpu_encoder_phys_vid.c | At most twelve INTF/CTL/top snapshots at existing enable/kickoff/wait and natural VSYNC1/2/8; only status/config/count reads. Vblank refcount/return observations do not change ordering or values. Original IRQ callback, pending decrement, wakeup and frame-done calls stay ordered. Original 50ms wait and return handling unchanged. |
| dpu_hw_interrupts.c | First four nonzero top0 status values from existing pre-clear reads; original W1C write/mask/callback order untouched. |
| dpu_kms.c | Same single pm_runtime_get_sync invocation; its previously ignored return is only logged, with no new handling/reference. |

Register offsets checked against this tree's dpu_hw_sspp/ctl/lm/intf and generated DSI definitions. Reads are selected configuration/status/counter registers, not controller-wide dumps, FIFOs or clear-on-read data ports. INTF PANEL_FORMAT=0x90, COUNT_EN=0xa8, FRAME=0xac, LINE=0xb0. Top pre-clear raw status is preserved separately from later possibly cleared snapshots. No modern CTL_ACTIVE_CFG reads on the old MSM8937 catalog.

Static checks: git diff --check; same tracked file set as checkpoint; staged/build source byte equality; original Probe-05 tracked diff/module hash unchanged. Custom PHY, previous tracing header, panel, UBWC and reviewed board DT source cmp unchanged. No new register writes, clock/rate/OPP operations, waits, retries, timeout changes, packet mutation, IRQ clear/mask changes, PHY programming, forced VSYNC or synthetic rendering. Original draw callback writes remain original behavior, not instrumentation.

Diagnostic counters/log-ring records are the only added state changes. Readbacks/logging inevitably impose bounded timing overhead; this is not a claim of zero timing perturbation or hardware validation. Existing Probe-04 tracing is retained rather than broadened. New detail is capped to early events (roughly under 100 lines on this single-CRTC target); no per-frame unbounded output.

Kernel logger semantics were read directly in kernel/printk/printk.c: vprintk_deferred delegates to vprintk_emit with LOGLEVEL_SCHED, which suppresses direct legacy-console printing. vprintk_emit is exported in preserved Module.symvers. No logging/export changes to the live kernel are required. Module build/link and ABI checks remain separate deployment gates.
