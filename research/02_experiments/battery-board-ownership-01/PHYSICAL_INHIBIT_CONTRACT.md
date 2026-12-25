# Physical inhibit contract: unresolved

The available software candidates do not define an accepted physical contract. No mechanism below has a proved all-path stop effect on this PCB.

| Candidate mechanism, preserved from Phase 05 | Software meaning | Physical charge / input effect | Pogo / SMB1355 effect | Readback / firmware behavior |
| --- | --- | --- | --- | --- |
| PMI632 charge command 0x1042 bit0 cleared | Charge-enable control candidate | Battery stop extent, latency, residual energy and system-input behavior unverified | UNKNOWN | Configuration readback candidate only; inherited state and other owners unexcluded |
| PMI632 USB command 0x1340 bit0 set | USB input-suspend candidate | Input shutdown vs battery/system behavior unverified on complete topology | UNKNOWN | Configuration readback candidate; firmware defaults/override behavior unproved |
| PMI632 status 0x110b bit6 | Power-path suspend indication in prior register analysis | Candidate observation, not a stop mechanism | Coverage UNKNOWN | Truth conditions, latency and independence unproved |
| SMB1355 charging enable/disable | Related software peer control | Actual device/population and disable extent UNKNOWN | UNKNOWN | Cached disabled shortcut and error/ordering issues remain; no strong physical ack |
| GPIO130 pogo-enable / GPIO25 OVP | DT labels / routing policy | Switch/IC/polarity/net/effect UNKNOWN | UNKNOWN | GPIO request/read level would not prove FET state or battery-current cessation |
| GPIO94 OTG-enable | Independent USB PHY software owner | Power-path effect / direction UNKNOWN | UNKNOWN | Separate owner; not a validated inhibit control |
| External battery disable, charge/input FET, load switch or ideal diode | No exact part/net identified | UNKNOWN | UNKNOWN | UNKNOWN |

No undocumented external GPIO or FET is asserted to exist. Command readback cannot prove every physical charger is stopped, especially with an independently energized peer or pogo path. No authoritative evidence establishes that Linux can inhibit inherited bootloader charging before configuration, or that retained autonomous/watchdog state cannot re-enable a path.

Contract acceptance requires all physically contributing charging paths and all owners to be enumerated; a stop operation must be linked to each path, a bounded settling interval and an independent readable physical-state condition. On read/write/error/mismatch, charging must remain inhibited. This is a future proof requirement, not an implemented or approved probe sequence.
