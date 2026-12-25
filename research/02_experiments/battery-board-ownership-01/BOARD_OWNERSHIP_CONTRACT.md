# Board ownership contract: not complete

| Domain | Physical path / owner / limit / acknowledgement |
| --- | --- |
| USB | Connector-to-protection/mux/charger/BAT/system route UNKNOWN. Complete current limiter/owner UNKNOWN. No max validated board current; 2 A is preserved stock policy, not physical ceiling proof. |
| Pogo | Voltage/polarity/pins, protection, current limiter and destination UNKNOWN. Hardware owner/arbitration UNKNOWN. USB coexistence UNKNOWN. |
| PMI632 | Preserved stock SMB5 role and software controls for ICL/FCC/FV are established context. Exact controlled physical nets, branch coverage, stop effect and inherited state are not validated. |
| SMB1355 | Count UNKNOWN (0/1/2 unexcluded), both candidate nodes UNKNOWN population. VIN/BAT/refdes/sense/enable/IRQ/role/current contribution UNKNOWN. |
| Secondary voltage | Donor VOLTAGE_MAX dispatches to battery-OV parameter. Physical sensed node, threshold action and relation to regulation UNKNOWN; no validated float control translation. |
| Inhibit | 0x1042 charge-enable and 0x1340 USB suspend are candidates. No exact mechanism with proven all-source/all-peer battery-charge stop. External controls untraced. |
| Acknowledgement | Command readback = REGISTER_CONFIG_ACK_ONLY candidate. Independent all-path physical acknowledgement unavailable. |
| Total battery current | No exact validated ownership formula/constraint. PMI632 FCC=2 A cannot be treated as <=2 A total. |

No maximum validated current is synthesized from the 5V/2A adapter label. No unknown chip is classified DNP. No software vote, DT node or family photograph is used as proof of physical routing. The desired 2 A USB, 2 A aggregate battery and 4.4 V battery limits remain safety obligations, not achieved board contracts.

The eight documentary gate entries are all open. Phase-05 software integration/counterexample obligations also persist independently. Even a completed future board contract would not by itself prove the still-unimplemented hard production invariants.
