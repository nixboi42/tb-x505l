# Inhibit acknowledgement

**STRONG_PHYSICAL_ACK: unavailable.** No recovered document links an acknowledgement to every battery-current contribution for this exact PCB and inherited firmware state.

| Observation | Classification | What is established / missing |
| --- | --- | --- |
| Readback of charge-enable or input-suspend command | REGISTER_CONFIG_ACK_ONLY | Requested register state only; physical path effect and other contributors unresolved |
| 0x110b power-path suspend status | INDIRECT, unvalidated candidate | Could strengthen a primary-path observation after authoritative status semantics/latency; currently not proved all-path ack |
| Charge-state machine / STAT signal | UNAVAILABLE | Exact part, signal, truth table, latency and wiring not recovered |
| Charger current ADC | INDIRECT, unvalidated candidate | Sensor placement, offset, resolution, sign, sample age and coverage not established; zero reported value alone not all-path proof |
| Secondary charger status | UNAVAILABLE for board contract | Population/count, actual registers, status coverage and read validity unresolved |
| Cached software disabled flag | INDIRECT | May avoid physical I/O; it cannot acknowledge this unit's hardware state |

The future logical sequence remains inhibit -> confirm physical charger state -> validate policy -> configure -> confirm -> permit charging. This report does not authorize implementing or exercising it. Unknown readback, stale samples, I/O failure and contradictory status cannot be accepted as inhibited.

Required authoritative evidence must define the stopped state, all relevant sources and peers, acknowledgement polarity/meaning, worst-case latency/timeout, reset and watchdog effects, and behavior under partial failures. A schematic alone will not supply undocumented silicon status semantics; matching IC documentation is also needed.
