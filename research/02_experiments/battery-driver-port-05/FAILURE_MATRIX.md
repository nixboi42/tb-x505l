# Sixteen required failure modes

Each failure makeschargingpermissionfalse. PROBE_FAIL describes Linux result, not physical firmware off. Ifalreadyownedwithverifiedinhibit, retain it; if access/stop contract is unknown mark physical UNKNOWN and issue no assumed-safe commands. Every runtime failure attempted stop must use proved contract. No safety-criticalcaseisALLOWEDbydefault.

| Failure | Disposition | Reason / handling |
| --- | --- | --- |
| DT missing | PROBE_FAIL | No authoritativecaps; do not read firmware default |
| DT malformed | PROBE_FAIL | Types/ranges/structure must validate |
| batt-id missing | PROBE_FAIL | No safe profile selection |
| batt-id unknown | PROBE_FAIL | No nearest/guessed profile |
| profile not found | PROBE_FAIL | No hardware/default profile fallback |
| thermal table missing | PROBE_FAIL | Approvedlatchrequiresvalidatedtable |
| USB limit missing | PROBE_FAIL | No 3 A fallback |
| FCC missing | PROBE_FAIL | No firmware FCC fallback |
| FV missing | PROBE_FAIL | No firmware FV fallback |
| raw write failure | CHARGING_INHIBITED | Revoke permission; dirty generation; physicalUNKNOWNifstopunconfirmed |
| readback mismatch | CHARGING_INHIBITED | No enable; reconcile only under proved stop |
| vote failure | CHARGING_INHIBITED | Cached vote is not applied; retriesmustperformI/O |
| charger-master missing | PROBE_FAIL | Callback no-op success cannot establish limits |
| secondary charger missing | CHARGING_INHIBITED | DT described/possible peer; require physical absence/inhibit proof |
| pogo state unknown | CHARGING_INHIBITED | No guesswhichinputorrouteisenabled |
| resume restore failure | CHARGING_INHIBITED | Suspend generation invalid; no resume permission |


SAFE_DEGRADED_MODE may be specified later for a peer proven physically absent/disabled or a pogo input proven isolated, with independently validated primary caps/route and readback. Current evidence allows no such exemption. ALLOWED is only fullyvalidatedconfigurationandverifiedtransactionwithnownfault, valid profile, known inputs and aggregate contract. Donor callbacks of ten return success when main absent/negative vote, or ignore errors: that behavior fails thismatrix.

Hostmodel configurationvalidity consolidates all mandatory DT/profile/batt-id/thermal failures into invalid config; stage faults/mismatches exhaust transport/ack failures. Missing main/peer and unknown pogo requiretheadditionalprovider/routegates, not only config bool. Hardwarephysicalinhibitionstillrequiresunresolvedackcontract.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
