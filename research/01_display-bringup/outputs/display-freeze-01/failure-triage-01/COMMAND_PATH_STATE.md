# Old OPP/RCG/DMA failure recurrence

Retained production Probe-05 command behavior and normal vote-removing shutdown were already statically audited. No source change or new instrumentation was made here.

Clean native initialization succeeded and correct image appeared. Existing clock summaries retain VCO1713600000, pixel71400000, byte53550000Hz. Pre-test and later idle snapshots have enable0; cached rate is not an electrical active-rate measurement. No logged RCG UPDATE stuck/-EBUSY, clock-set warning or command DMA timeout accompanies the clean brightness failure.

| Required live observation | Result |
|---|---|
| Pixel CMD_RCGR UPDATE |UNKNOWN; no raw-register sample|
| Byte CMD_RCGR UPDATE |UNKNOWN|
| Per-command OPP vote/rate-drop at failed write |UNKNOWN|
| Command PM reference returns at failed write |UNKNOWN|
| DMA kick/DONE at failed write |UNKNOWN|
| Clock CCF rates |Expected cached values; clocks disabled at idle snapshots|
| Old OPP→pixel UPDATE→DMA timeout recurrence |NOT OBSERVED IN LOGS; actual recurrence UNKNOWN|

Do not infer recurrence from brightness shell exit or absence from stripped diagnostics. A host-off EINVAL would return before this chain. Probe-12 later brightness IRQ-DONE after Goodix failure is a counterexample to unconditional coupling. No added reader, sleep, DSI command, clock vote, retry or instrumentation was used to resolve missing dynamic facts.
