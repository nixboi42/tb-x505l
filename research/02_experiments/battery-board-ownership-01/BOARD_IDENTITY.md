# Board identity and variant boundaries

| Evidence object | Model / product | PCB number / revision | WWAN/WLAN | Date / revision | Classification |
| --- | --- | --- | --- | --- | --- |
| This tablet, prior stock artifacts | TB-X505X; LLG35003; lxf_p400_b01; p400_pcb | Etched PCB number/revision UNKNOWN | Stock LTE identity | S001149, 2022-10-18; software build revision | UNKNOWN physical board match |
| FCC photo report pages 79-98 | Lenovo TB-X505F | Page 81: LLGM402 REV:B3-3 CA-F122B; visible marking 1903 4-1 | WLAN model on page headers | EP912606 Rev. 01, 2019-04-25 | SAME_FAMILY_BOARD |
| HalabTech X505X repair package | Listing says TB-X505X | UNKNOWN; contents unavailable | UNKNOWN from archive contents | Listing 2022-07-07; board document date UNKNOWN | UNKNOWN |
| HalabTech / FirmwareDrive X505 schematics | Listing says TB-X505 | UNKNOWN | UNKNOWN | Listing 2019-11-27 / 2024-03-29; document dates UNKNOWN | UNKNOWN |
| EasyFirmware schematic, BOM, CAD | Listing says TB-X505 | UNKNOWN | UNKNOWN | Listing 2022-04-22; document dates UNKNOWN | UNKNOWN |
| Manufacturer family parts catalog / PSREF | X505F/L/X family | Assembly catalog, no revision-matched PCB identity | Mixed variants | Family catalog/specification | SAME_FAMILY_BOARD |
| X505X reseller assembly | TB-X505X, 2+32G, 5B28C14718 / 6818AA000290 | Assembly identifier; etched PCB/revision UNKNOWN | Seller model label implies LTE, not independently inspected | UNKNOWN board date | UNKNOWN |
| Newegg LLGM402 compatible-board advertisement | F/L/X compatibility claim; 11AA001311; 5B28C14563/564 | LLGM402; revision UNKNOWN in text | Mixed marketing fit list | Listing metadata only | SAME_FAMILY_BOARD claim; shared routing unproved |

No candidate qualifies as EXACT_TB_X505X_BOARD or SHARED_X505L_X505X_BOARD for this unit's safety-critical routing. In particular, a common outline, processor, connector fit, kernel configuration or compatibility advertisement does not establish equal power nets or equal populated options. LLGM402 is a newly recovered family silkscreen identifier, not a replacement for this unit's unresolved PCB identity.

The 1903 4-1 silkscreen is transcribed without decoding it as a manufacturing date. The PCB Rev:B3-3 is distinct from the report Rev.01. The software name lxf_p400_b01 is not automatically etched board revision B01. The unrelated Lenovo P400 notebook LA-9601P Rev2A is rejected entirely.
