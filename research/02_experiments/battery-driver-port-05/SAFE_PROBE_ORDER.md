# Proposed probe order; blocked physical prerequisite

Candidate source commands: masked 0x1042 bit 0=0 stops primary charge permission; masked 0x1340 bit 0=1 requests USB input suspend. Donor uses both and reads charger/power-path status, but supplies no authoritative safety proof for issuing either first with inherited USB/OTG/pogo/secondary state, stop latency, accessible power rail, peer pin control or autonomous restart. `CHGR_CFG2.CHARGER_INHIBIT_BIT` is voltage-threshold configuration, not a justified substitute. **No safe early-inhibit mechanism is proven from available evidence.** Therefore the following is a conditional specification, not code to execute.

1. Acquire exact PMI632 USID2 register identity, required providers and exclusive policy ownership; gate all callbacks/debug/master/peer/routing actors before publication. Do not expose writable supply/regulator APIs yet.
2. Using an authoritative board/silicon stop contract, inhibit primary, USB input and all physically possible peers/routes in its proved order. Check each bus result and uncached command/status acknowledgements. If this contract is absent, remain UNOWNED and fail probe; no assumed-safe writes.
3. Once physically inhibited, snapshot limits, mode, override, APSD/AICL/JEITA/watchdog, STAT/peer enable and routing states. These describe inherited state, never replace mandatory validated stock data.
4. Validate all mandatory DT caps/profile/batt-id/thermal table and topology; keep the existing approved conservative thermal semantics. Missing/unknown data fail closed.
5. Install immutable 2 A USB/2 A FCC/4.4 V FV guards and conservative defaults before initializing any voter callback. Replace stale 3 A ceiling; reject unknown/negative/INT_MAX values before arithmetic or mode changes.
6. Initialize votes/providers privately with a held inhibit token; prohibit direct raw and externally forced callbacks from changing enable permission. Bind peer by board identity, not global name.
7. Reconcile requested and inherited mode under inhibit; program primary and peer limits using checked aggregate budgets and proper parameter meanings. Keep autonomous mode controls in the proved restricted state.
8. Uncached readback verifies encoded limits, active mode, suspend/charge status and peer allocation/enable state for one generation. Re-read if asynchronous status changes; command echo alone is insufficient.
9. Publish interfaces/IRQs only with guard enforcement active. Release inhibit once configuration, mode, limits, aggregate and readback are verified. Every asynchronous transition must use the same coordinator.
10. On suspend/remove/error, revoke permission and invalidate generation; acquire confirmed inhibit if transport allows. On resume re-read/reprogram/reverify before re-enabling; retry cannot reuse an unverified cached vote.

Stop-contract unknown or failed ack ->no permission; physical state UNKNOWN if access fails. This prevents new unbounded Linux requests but does not retroactively bound firmware. Kernel prototype remains prohibited.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
