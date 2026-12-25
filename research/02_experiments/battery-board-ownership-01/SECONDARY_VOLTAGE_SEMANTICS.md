# Secondary VOLTAGE_MAX semantics

Preserve the Phase-05 software finding: the audited related donor SMB1355 setter maps POWER_SUPPLY_PROP_VOLTAGE_MAX to param.ov, named "battery over voltage", with an encoded range 2.45-5.00 V in 10 mV steps. This was a source characterization, not a recovered board or silicon guarantee. The exact S001149 binary and the related donor source are not silently treated as identical.

| Interpretation | Evidence conclusion |
| --- | --- |
| Battery float-voltage regulation | Not established; property name does not prove this |
| Battery-side OV safety threshold | Supported by the donor parameter name and dispatch only; physical sense node/effect unverified |
| Input OV threshold | Not established; would require IC register specification and traced VIN/sense node |
| Output OV threshold | Not established; would require IC register specification and traced BAT/VOUT/sense node |
| Safety ceiling vs normal regulator target | Software identifies OV; independently enforced physical safety ceiling and fault response remain unproved |

No recovered schematic/BOM establishes which node is sensed or whether changing this threshold also affects regulated voltage. A software FV+50 mV request to the peer is not proof of a corresponding float setpoint or a <=4.4 V battery guarantee. Keep voltage regulation and protection-threshold semantics separate in any future power_supply translation.

Board resume condition SECONDARY_VOLTAGE_SEMANTICS stays open until an identified populated part, exact topology and authoritative IC/register context establish the sensed node, units, range, threshold action, tolerance and interaction with battery regulation. No source-level audit was repeated.
