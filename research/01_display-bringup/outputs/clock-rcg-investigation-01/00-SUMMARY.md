# CLOCK/RCG investigation after NATIVE_STAGE_B_02

Decision: **A — INSTRUMENT ONLY FIRST.** No corrective or instrumentation patch applied or produced. No tablet connection, probe, reboot, unload, build, panel edit, timeout edit, or PHY constant edit during this investigation.

## Finding

The failure is `pclk0_clk_src -> clk_pixel_set_rate -> clk_rcg2_configure -> update_config`, where CMD_RCGR.UPDATE remains set throughout the driver's 500-read poll and the function returns `-EBUSY`. Packet 1 DONE precedes two such warnings during packet 2 preparation; both precede packet 2's DMA kick. Why the update does not acknowledge is not yet established.

The first warning originates inside byte-clock OPP programming; the second inside the explicit pixel-clock request. CCF's `clk_change_rate()` ignores the provider's set-rate return, explaining public API success. A source arithmetic model predicts a hidden shared-PLL down/up excursion: byte OPP targets 35.7 MHz / VCO 1.1424 GHz, then pixel programming restores 71.4 MHz / VCO 1.7136 GHz. These are **predicted transient rates, not measured hardware rates**. Final `clk_get_rate()` values conceal this possibility and are not waveform measurements or proof of RCG acknowledgment.

DSI clock status differs meaningfully: pre-kick packet 1 `0x67cf`, packet 2 `0x47cf`, losing bit 13 CMD_PCLK_ACTIVE. Packet 1 kick additionally sets bit 12 DYN_CMD_PCLK_ACTIVE; packet 2 does not. That can be a cause or consequence of command-engine inactivity, not proof of GCC branch gating.

`phyerr=0x88888` sets bits 3/7/11/15/19. None is defined by the inspected lane-0 error register definition; all five named error bits are clear. It was identical during successful packet 1. No evidence justifies calling this lane-3 errors, expected reset state, or a new PHY failure.

The inter-packet OPP drop is relevant: cleanup calls `dev_pm_opp_set_rate(0)` without checking its result, potentially disabling the OPP table's vote and defeating its same-OPP early return on the next command. Power-on still owns baseline clock/PM references; per-command prepare/disable calls do not necessarily physically gate branches. Restoring an OPP vote is not equivalent to restoring clock enable references.

## Revised causal confidence

| Hypothesis | Confidence | Reason |
| --- | --- | --- |
| CLOCK / OPP / shared-PLL transition | Medium-high; leading | Two correctly placed pixel-RCG failures, coherent rounding/OPP model, command-clock status change. Missing live RCG/PLL transition snapshots. |
| DMA_ENGINE / command-control re-arm | Medium; control hypothesis | Packet 2 has no sampled busy/FIFO activity; TRIG_CTRL and actual DMA bytes not captured. Packet 1 proves the engine can work. |
| IRQ_HANDLING as primary cause | Low, not eliminated | Packet 1 mask/handler/completion work; packet 2 DONE clear both immediately and at timeout. A transient/lost/cleared DONE remains possible between samples. |
| PHY_STATE | Low-medium | Initial PLL lock and VCCA success; no post-retune lock or lane-state capture. Unknown PHYERR bits do not establish failure. |

These are qualitative rankings, not calibrated probabilities. CLOCK is not yet a proven root cause; PLL/PHY disruption could be an intermediate clock-transition failure mode.

## Scope, identity, evidence

Input report: [NATIVE_STAGE_B_02_INPUT_RESULT.md](NATIVE_STAGE_B_02_INPUT_RESULT.md). All 256 original manifest entries verified; prior bundle SHA256 `0c7e13d13ab6b1262d2107fec018706c15f705848ef529400a841a198185b1ac`. Raw kernel stream SHA256 `a6b8bbb8063833de9ef736d918847724e01cd5f17d333003514cc761f5426352`.

Boot ID `<UUID>`; deployed MSM SHA256 `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7`; reviewed DTB SHA256 `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`. Loader accepted; this_module 0x500. ABI issue remains resolved. VCCA enable 0, 1,140,000 uV; PM 0; native DRM partial; simpledrm replaced; screen unreported. No new screen inference.

Custom module code is backed by its deployed disassembly. Exact live stock CCF/OPP/GCC source identity remains **RELATED_SOURCE**, not proven identical. Matching warning function names, line, and stack support source correlation but do not establish exact revision. Snapshot Git HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`; dirty canonical files preserved. Source snapshots, hashes, reviewed DTB decompilation, complete warning index, first-two-packet raw events, and reproducible arithmetic model are included.

## Reports

- [Timeline](PACKET_TIMELINE.md), [clock callgraph](CLOCK_CALLGRAPH.md), [RCG](RCG_ANALYSIS.md), [API returns](CLOCK_API_RETURNS.md).
- [Packet comparison](PACKET1_VS_PACKET2.md), [PHYERR](PHYERR_88888.md), [OPP and rate model](OPP_TRANSITION.md), [DMA/IRQ reassessment](DMA_IRQ_REASSESSMENT.md).
- [Exact next instrumentation](NEXT_INSTRUMENTATION.md), [patch decision](NEXT_PATCH_DECISION.md).

Next observation must bracket packet-1 restore/OPP drop, both individual packet-2 rate operations, provider update entry/exit, and A–G transfer stages for both packets. See the instrumentation report for addresses, return capture, and feasibility. No next run has been authorized or executed by this analysis.
