# Decision A — DSI VIDEO INSTRUMENTATION ONLY

No source patch, build, transfer or hardware experiment is authorized by this analysis deliverable. This is a proposed follow-up requiring review. Preserve Probe-05 clock behavior, panel sequence, PHY programming, all timeouts, OPP behavior, packetization, IRQ masks/clears and clock ordering.

Why A: per-lane HS transmit events are real register observations, but their onset ordering versus HS timeout and effective HS duty cycle is unknown. Source arithmetic shows no rounding drift or software timing mismatch. It does not prove the automatic packetizer or link is healthy. B/C/D would change behavior without isolating cause; E alone could explain black content but not the new transport latches. Include E's small read-only content control within A, not as another experiment.

## Minimal instrumentation proposal

1. **One pre-video configuration snapshot**, after normal setup and immediately before MDP input enable. Capture existing CTRL, VID_CFG0/1, timings, FIFO/TIMEOUT/STATUS, LANE_STATUS/CTRL/SWAP, CLK_STATUS, EOT_PACKET_CTRL, ERR_INT_MASK0, HS_TIMER_CTRL and LP_TIMER_CTRL. Record escape-clock rate, existing CLKOUT_TIMING_CTRL, PLL loop0/1/VCO_CTRL/PLL_CTRL, actual pixel-divider SSC9 and SSC0 enable state, plus pixel/byte RCG CMD/CFG. Read only already documented registers. No new force-on/refcount manipulation; skip if the runtime power/mapping contract is not safe.
2. **Bounded first-frame timeline**, armed at the existing first input-enable boundary: preallocated array, at most72samples, target500us spacing, absolute ceiling36ms and stop after the two-frame observation window. Each sample: kernel monotonic start/end ns, FIFO, TIMEOUT, STATUS0, LANE_STATUS, CLK_STATUS, INTR_CTRL, MDP frame/line. No per-sample printk, allocation, blocking wait or recovery write. Record actual spacing and missed samples. Dump buffered records only after sampling in safe deferred context. A new timer/sampling mechanism needs separate static review for power/locking/IRQ latency; it is not behavior-free simply because it reads registers.
3. **Sparse source/transport controls** at pre-enable, first observed FIFO/timeout change, and final sample: PLL STAT0 lock, pixel/byte RCG CMD/CFG, decisive SSPP address/stride/source-format, INTF enable/CFG, CTL flush and raw MDP underrun status. Reading sticky status must not clear it. Reuse existing event boundaries where possible; no extra IRQ enable/clear or forced BTA transaction.
4. **Actual packetization observability**: first audit whether this exact controller exposes documented video packet count/WC, serializer progress or relevant datatype readbacks. Add only proven-supported read-only fields. No guessed offsets, whole register blocks, command/DSC counters mislabeled as video, or active test-generator configuration. If no such counters exist, explicitly mark on-wire packet sizes/duty cycle unknown and state that a passive lane capture may eventually be needed; do not claim software reads fully prove serialized bytes.
5. **FB control**, once in safe process/deferred context, nine64-byte windows as FRAMEBUFFER_CONTENTS specifies; optional one repeat. No pattern, checksum of unrelated memory, framebuffer mutation or manual cache manipulation.

500us sampling bounds onset within approximately40line periods, not a precise failing line. MMIO reads are sequential, not atomic: save start/end timestamps and do not infer first-event order when both change in one sample or within its read skew. Use stored MMIO timing rather than journal printk timestamps. Stop/reset sampler memory on the next clean run only; do not clear hardware latches just to obtain a clean measurement. Natural pre-input values must be captured.

## Discriminating outcomes

| Future observation | Supported interpretation |
|---|---|
| HS timeout first, then synchronized four-lane overflow; timer control unexpectedly small/uninitialized | Timer/state-machine explanation strengthened; still verify units and normal expiry semantics before a fix |
| Lane active transmission stops first, input/frames continue, PLL/RCG unchanged | Shared HS handshake/serializer/state transition strengthened |
| No stall but measured serialized bytes plus transitions exceed line budget | Effective throughput/rate or packet scheduling explanation strengthened |
| New rate/divider transition precedes errors | Revisit hardware clock relationship using actual register state, not only CCF |
| All FB samples black | Lack of image remains confounded; does not explain transport flags or prove whole frame black |
| Nonblack FB and observed source fetch, correct packet traffic but panel still blank | Panel-side timing/acceptance becomes stronger |

One future clean-boot controlled native insertion, off-tablet kernel capture and immediate evidence preservation would be required. No retry or behavioral repair in the same boot. This report does not execute or newly authorize that run.
