# Probe-09 side-effect audit

STATIC_TRACE_ONLY_PASS and independent review PASS. Exact new three-file delta is probe09-only.patch (SHA256 `48ffb4a23a6c951893fcb595ff46ea613e1c48c083c120f8bc735585aeb0dfbe`). Every one of15 diff hunks is TRACE_ONLY; see HUNK_AUDIT.md and INDEPENDENT_REVIEW.md.

Host changes are insertion-only: one include and a powered-host one-FIFO-read helper. All parent functional host lines conserved. The only replaced code is the prior diagnostic sampler header; the new header holds trace structure/prototype/macro. Actual DPU encoder hooks, hardware enable/write order, original IRQ clear/mask, packet data, return values, wait duration, PM/OPP/refcounts, clocks, PHY analog setup, DT, panel and UBWC source remain byte-identical.

No new writel/dsi_write/DPU_REG_WRITE, sleep/delay, allocation, CCF/rate/OPP operation. Fixed128-record storage; at most32 fine callbacks/400us, frame1/14..19 only, 4us compact-read guard. First overflow disables fine capture before one full expansion; no catch-up loop. At most two small clean controls (first eligible15/16 each), separately timed with FIFO-after check. Existing bounded coarse tracing/cleanup retained.

Reads use acquired maps and known offset semantics from REGISTER_READ_AUDIT.md; FIFO/TIMEOUT reads do not clear. Original-error clear count observed without modification. Unavailable fields are not substituted with speculative reads or writes.

Observational does not mean timing-free: timer/IRQ-disabled diagnostic lock/MMIO have finite cost. Report measured fast min/median/max, pre-expansion prefix and mini-control/full-expansion costs, sample spacing, gaps, overruns and line-read brackets. max_read_ns does not include lock acquisition or entire timer callback; frame_cached is not a second frame-counter read. A clean-control that spans overflow is not a clean-state proof. No claim of zero perturbation is authorized by this audit.
