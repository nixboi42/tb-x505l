# Supplier battery policy remains separate

All profile findings reuse bringup-02 PROFILE_SELECTION.md and Phase-A preserved bytes. No new supplier selection, conversion or profile merge was performed. raw/selected-contract-nodes.json retains both exact profile properties for this audit.

| Property | ATL | Sunwoda/LWN |
|---|---|---|
| battery-type | ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 |
| nominal batt-id |56 kohm |21 kohm |
| thermistor |10 kohm, beta3435 |10 kohm, beta3380 |
| JEITA soft raw codes |0x257d /0x0fb3 |0x2554 /0x0fdc |
| JEITA hard raw codes |0x3733 /0x0d93 |0x36b9 /0x0dbf |
| shared maximum FCC/FV |2 A /4.4 V |2 A /4.4 V |

Retain separate supplier identity, LUT/OCV/impedance data, thermistor conversion, thresholds, initialization and truthful readiness. Shared software temperature ranges do not make raw thermistor codes interchangeable. The existing profile selector's related-source integer tolerance behavior is not newly asserted to be the exact production boundary algorithm.

The display-triggered THERMAL_DAEMON vote uses the board's six-cell mitigation budget. Battery SW JEITA, hard/soft battery thresholds, die mitigation and connector configuration are different safety layers. A stronger retained board mitigation vote can only add a restriction; it must not release a supplier JEITA vote, disable battery protection, choose a profile or write thermistor tables. Temperature cannot be inferred from display, PM state or a requested budget level. Typed actual provider readings and exact profile conversion must be available before charging is enabled.

Exact stock enables HW die mitigation and SW JEITA/step charging; connector100 kohm pull is present, but qcom,hw-connector-mitigation is absent. This does not establish an enabled connector mitigation policy. A charger-temperature or connector substitute is NOT_EQUIVALENT to the quiet thermal budget unless independently proven; none is chosen here.
