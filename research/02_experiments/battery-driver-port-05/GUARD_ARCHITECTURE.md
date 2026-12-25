# Required six-layer design

Invariant applies to all production requests: USB<=2,000,000uA, aggregate FCC<=2,000,000uA andregulatedbatteryFV<=4,400,000uV. These are board limits, notPMICelectricalratings. Lower protocol/thermal/JEITA budgets still apply. A register code bound does not alone prove physical current when modes/peer scan select another path.

| Layer | Necessary design / enforcement |
| --- | --- |
| 1 Mandatory safety configuration | Validate DT 2 A/2A/4.4V plus profile, batt-id, thermal and topology; fail missing/malformed/unidentified data. Do not use hardware default as configuration. |
| 2 Conservative internal defaults | Remove persistent 3 A boardfallback; start permission false, unknown limits invalid; do not initialize firmware UNKNOWN as 0/off. |
| 3 Votable output | Immutable board budget, bounds before checked 64 bit split; reject INT_MAX/negative/no-valid-owner; forceandvoteremovalstillpassthroughguard; failed callback marks dirty. |
| 4 Parameter/mode setter | Board bound before custom encoder/mode branch; FV min/quantizationverified; SDP/HC/override/AICL/unsuspendareonecoordinatedtransaction, notjustnumericclamp. |
| 5 Exclusive hardware guard | Identity=(controller, USID/address, peripheral, field). Validate full byte, masked merge and each bulk byte before any write; protectedmode/enable writes need transaction token; guarded peer aggregate and GPIO owner. Noexportedrawescape/debug force. |
| 6 Post-write readback | Uncached encoded limit plus mode/status/peer/route verification. Synchronousbuscompletionisnotphysicalstop. Enable only after verified generation and external stop contract. |


Coordinator states: UNOWNED ->INHIBITING ->VALIDATING ->INHIBITED ->ARMED; SUSPENDED/FAULT/REMOVED revoke permission. Register-read failure, generation change orprovideruncertainty marks desired!=applied!=verified. All IRQ/work/property/debug/init/PM callbacks en queue bounded policy; no callback directlyunsuspends/enables. Freeze or serialize events during transaction, donotrelyonindependentvoterlocks to serialize whole charger. No mutexshouldspanbackcalls into other votables/providers without a lock order; need explicit workqueue/epoch design.

Two-phase budget handover under verified primary/peer inhibit: set/verify all finite allocation limits, mode/OV/route; verify aggregate for actual nonstacked/stacked topology; release only valid paths. Optional missing peer safe-degradationallowed only when board absence/disable can be proved; physical UNKNOWN is not optional absence. Per-peer 2 A caps do not bound aggregate 2 A. Read-onlynodepermissions alone are not debug code exclusion.

Hostspecification tests these request/permission rules under explicit physical contracts. Real contract defaults UNKNOWN, so noI/O/enable permission. No guardexistsinproductionSMB5. Architecturedoesnotreplace missing PMIC/board evidence and gate staysCLOSED.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
