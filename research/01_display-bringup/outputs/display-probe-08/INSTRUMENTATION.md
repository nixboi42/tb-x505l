# Probe-08 trace contract

INSTRUMENTATION-ONLY BEHAVIORAL DELTA. Existing Probe-07 FB samples and Probe-04/05/06 traces remain. New video buffer uses `TBX505X_TRACE: probe=08`.

`fine_summary`: requested10..55 first-frame window, line-step gate2,25us timer wakeup/80us initial arm, <=40candidate callbacks/1ms,8us compact-read budget, actual maximum cost, fine-record/candidate counts, stop reason and first-overflow record. Stop reasons1overflow/2line>55/3frame-change/4tick-cap/5time-cap/6read-budget/7unavailable. Dropped/catch-up count is reported separately; no catch-up loop or extra sample after the first overflow.

`fine_sample`: initial/end frame/line, monotonic begin/fine_end/end, FIFO read-completion timestamp, secondary timeout read timestamp, busy/interrupt/lane state, original-clear count, source address/stride, INTF enabled, CTL flush, software pending, raw MDP IRQ and underrun. Every clean record is a potential LAST_CLEAN control snapshot. Expanded first-fault reads begin only after fine_end_ns and have separate expanded_begin_ns; their later hardware readback must not be called simultaneous with the FIFO edge.

Actual line progress gates storage. Timer periods do not promise actual2-line resolution: preemption/IRQ/MMIO costs are measured and gaps remain visible. Stop at an8us over-budget read is diagnostic only. Full hardware state is sampled only before/after input, immediately after first fault, at later coarse500us records/natural boundaries. Deferred emission occurs after closed immutable capture, not in the fine path. Interpret captured *_ns, not printk prefixes.

Per-lane masks decode EMPTY/FULL/OVERFLOW independently; one first-fault mask cannot prove electrical simultaneity. Partial initial overflow followed by a larger expanded mask may prove sampled ordering only within read skew. Packetizer sub-state/HS-active/numeric occupancy remain NOT_EXPOSED unless verified. Retained video-start register readback is configuration, not proof of transmitted packet headers.

Post-run read-only framebuffer inspection will dynamically resolve native fbdev/active FB and inspect <=4KiB distributed cachelines after natural rendering time. It never writes a pattern or scans the full4MiB. All-black windows are not a whole-frame black claim.
