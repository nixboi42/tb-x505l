# Battery profiles

Two full device-family profiles are embedded in stock SDM429 candidate-001 and recovered exactly, including FCC-vs-temperature LUTs, OCV/percentage-vs-temperature tables, impedance/resistance-related z/y tables, JEITA data and thermistor properties.

| Node | Type string | ID | Capacity evidence | Applicability |
| --- | --- | --- | --- | --- |
| /qcom,battery-data/qcom,atl_4850mah | "ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019" | 56 kohm | 4850 mAh in name (not a measured target capacity) | X505L_ONLY |
| /qcom,battery-data/qcom,sunwoda_4850mah | "LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019" | 21 kohm | 4850 mAh in name (not a measured target capacity) | X505L_ONLY |

X505L_ONLY means verified availability in the supplied X505L image, without evidence that the target pack accepts it. The same bytes also occur in SDA429 family candidate-000; that is evidence of shared stock family configuration, not a reason to promote either profile to EXACT_TARGET_CONFIRMED. The broader profile inventory below marks unselected candidates UNKNOWN. No profile is validated for deployment.

Selector: `/qcom,battery-data` qcom,batt-id-range-pct=15, phandle=0xcd; both SMB5 and QG reference it. ATL ID is 56 kohm, Sunwoda 21 kohm. Profile names encode 4850 mAh. FCC LUTs contain temperature-dependent measured/model capacities, not a validated X505X design-capacity property. Max voltage is encoded as 0x432380 (4400000 µV), and fast-charge current 0x7d0 (2000 mA); these are stock evidence only. Nominal/design voltage was not identified as an explicit property in these selected profiles. Raw thermistor beta, 10 kohm nominal thermistor, soft/hard JEITA thresholds, all tables and exact values are preserved under stock/boot/candidate-001.{dtb,dts,json}. No safety/current/voltage/profile value was changed.

The running bat_id ADC value 673313 cannot yet be mapped to 56/21 kohm without validating channel units, bias/reference circuitry, scaling and exact target selector semantics. It does not identify the battery vendor. Obtain exact X505X stock/profile and pack-ID evidence before any use.

All 9 distinct profile subtrees and occurrences (including other PMIC/SoC candidates): `stock/battery-profile-inventory.json`. Hashes here identify canonical property-hex JSON, not the original FDT byte range.
