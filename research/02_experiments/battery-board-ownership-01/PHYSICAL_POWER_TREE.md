# Physical power tree: evidence table

No exact/shared-board circuit nets were recovered. The table deliberately leaves each missing link unconnected. The required physical sequence is Source -> Protection/Switch -> Charger -> Battery/System; it is a tracing requirement, not an asserted topology.

| Source / endpoint | Protection / switch / sense | Charger connection | Battery / system destination | Evidence status |
| --- | --- | --- | --- | --- |
| USB connector VBUS on this unit | IC/refdes, input FETs, sense element, OV/UV device, mux all UNKNOWN | PMI632 input pins UNKNOWN; peer branches UNKNOWN | BAT+ and system rail nets UNKNOWN | Untraced |
| Pogo/dock input on this unit | Polarity, voltage, protection, mux/load switch/ideal diode, sense and limit all UNKNOWN | PMI632 vs SMB1355 vs another path UNKNOWN | BAT+/system destination UNKNOWN | Untraced |
| PMI632 described by stock | Chip presence supported by prior software; visible on X505F family photo only | Input nets and charge FET topology UNKNOWN for this unit | Physical controlled battery/system paths UNKNOWN | Software context + family photo, not circuit proof |
| SMB1355 candidate @8 | Actual part, refdes, VIN and sense UNKNOWN | UNKNOWN | BAT/VOUT/system connection UNKNOWN | Software description only |
| SMB1355 candidate @c | Actual part, refdes, VIN and sense UNKNOWN | UNKNOWN | BAT/VOUT/system connection UNKNOWN | Software description only |
| Battery connector positive | Pin number, sense resistor, isolation/charge FET UNKNOWN | UNKNOWN | Battery vs system branching UNKNOWN | Untraced |

Family photos show PCB connectors, discrete components and a PMI632 marking; photographs do not disclose buried layers, BGA pin connectivity or electrical polarity. No component can be labeled an input FET, ideal diode, current limiter or charger-current sense element here without a netlist or matching authoritative part identification.

No inferred USB-to-PMI632 or pogo-to-peer arrow is used. No assumption about dock adapter voltage at the tablet pins is made. Even a dock's external adapter rating would not establish its converted pogo output voltage.
