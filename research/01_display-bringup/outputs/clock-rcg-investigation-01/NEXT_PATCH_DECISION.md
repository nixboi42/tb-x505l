# Decision A: INSTRUMENT ONLY FIRST

No patch produced, applied, built or deployed. Canonical sources unchanged. No hardware action.

Why not B yet: clock hypothesis is strong and source-correlated but actual RCG pre/post registers, OPP drop result, enable counts, running-PLL lock after retuning and loss-of-command-clock timing are absent. Exact live built-in source identity remains RELATED_SOURCE. DMA/control differences are not fully observed. A successful-looking final rate is not a valid skip condition in the predicted coupled-clock path.

Why not C: packet1 completion is acknowledged, packet2 pre busy/DONE clear, and normal source does not require per-command trigger0/reset. No evidence selects a missing re-arm write. Injecting reset can mask a clock problem and would change the experiment.

Evaluated concepts, not implementations:

| Concept | Assessment |
| --- | --- |
| Propagate provider -EBUSY | Improves truth/safety, but generic CCF traversal/unwind is broader than MSM; doesn't repair handshake. Dynamic provider return instrumentation first. |
| Skip redundant rate calls | CCF already skips same rounded target; byte rounded target may actually be35.7MHz. A consumer skip could omit required OPP power vote. Not yet justified. |
| Correct order / jointly program shared parent | Plausible because two rates retune one VCO; need observe each operation/lock/RCG first. |
| Preserve clock-enable references | Baseline already owns references by source. Additional unmatched refs risk leaks and do not necessarily preserve OPP state. |
| Preserve OPP vote / batch ownership | Leading future narrowly scoped hypothesis if measured drop/reprogramming is confirmed; requires power-on/command/restore/power-off ownership and failure unwind review. |
| Repair byte rounding | Offline ceil boundary predicts35.7MHz; selecting a different nearest divider changes behavior/rate contract. Must validate against exact live provider and coupled topology before correcting. |
| PLL re-lock after retune | No measured post-retune lock; could become specific fix only with contradictory lock/state evidence. Do not change analog constants now. |
| DMA reset/re-arm | Unsupported by present status and normal flow. Keep as control, not patch. |

The next run, if separately authorized, should instrument first2 packets and restore/provider boundaries exactly as NEXT_INSTRUMENTATION.md; no panel command edits, timeout increase, analog edits, or bundled behavioral changes. Do not retry this boot. This analysis is complete at the report stage, not authorization to conduct that run.
