# TB-X505X board ownership investigation

Primary classification: **MULTIPLE_BOARD_GAPS_REMAIN**. Resume gate: **CLOSED**.
Date: 2026-10-06. Documentary/static investigation only.

No electrical schematic, boardview or BOM contents were recovered for an exact or verified shared X505L/X505X PCB. The named [HalabTech repair package](https://support.halabtech.com/index.php?a=downloads&b=file&id=641497) is listed as 1.53 GB, dated 2022-07-07 10:17:47; its ordinary download redirects to login. Its contents remain unknown. Two smaller schematic listings were also found, but their downloads require login or return 403. Filename and category do not establish authenticity, revision, or contents.

A public FCC photo PDF was recovered and inspected: Sporton EP912606, Rev. 01, issued 2019-04-25, report pages 79-98 of 208. It identifies **TB-X505F**, and page 81 shows **LLGM402 REV:B3-3 CA-F122B** and a readable **PMI632** package marking. Classification: SAME_FAMILY_BOARD, not a verified shared board. High confidence in the photographed family board identifier; no confidence sufficient to transfer its wiring or population to this tablet. See [PHOTO_CORRELATION.md](PHOTO_CORRELATION.md).

This unit's exact etched PCB number/revision remains UNKNOWN. Preserved stock software identifies LLG35003, lxf_p400_b01 and p400_pcb; these are not an observed etched PCB revision. A reseller's X505X assembly listing names 5B28C14718 / 6818AA000290, but does not prove this unit uses that assembly or map its charger nets.

| Requested result | Finding |
| --- | --- |
| USB physical route / independent limiter | UNKNOWN; stock 2 A is a software policy value, not proof of a board-level physical ceiling |
| Pogo physical route / input voltage / limiter | UNKNOWN; family pogo FPC exists in Lenovo's parts catalog |
| USB + pogo coexistence / arbitration | UNKNOWN |
| SMB1355 physical count | UNKNOWN: zero, one and two remain unexcluded |
| SMB1355 exact role and current contribution | UNKNOWN |
| Aggregate charge-current ownership | No validated formula; PMI632 FCC = 2 A does not establish <=2 A total |
| Secondary VOLTAGE_MAX | Prior software maps it to a battery-OV parameter; board/IC sense node and physical effect remain unverified; not a validated float-voltage control |
| Physical inhibit mechanism | Charge-enable and USB suspend are software candidates only; all-path physical effect and inherited-state handoff remain unproved |
| Inhibit acknowledgement | REGISTER_CONFIG_ACK_ONLY candidates; STRONG_PHYSICAL_ACK unavailable |
| Phase-05 failed obligations closed | **0 of 13**; all individually retained as STILL_OPEN |
| Eight board resume conditions closed | **0 of 8** |

All 6,286 files listed in the seven prior FILE_SHA256SUMS manifests verify unchanged. The Phase-B checkout remains clean at 30570021083af89e2deb4803f2d8d7eff1ca71cd, and its accepted build configuration hash matches Phase 05. No source audit, firmware extraction, kernel build, tablet access, DT change, charger write or deployment was performed.

**One next action:** obtain authorized copies of the TB-X505 circuit schematic, PCBA SBOM and motherboard CAD bundle for title-block and variant verification. [NEXT_ACTION.md](NEXT_ACTION.md) defines the acceptance evidence and the exact physical observation needed if records cannot establish this unit's identity.
