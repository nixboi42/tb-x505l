# Readback and acknowledgement design

Native parent regmap: qcom-spmi-pmic.c uses 16-bit register/8-bit value, max 0xffff anddefaultREGCACHE_NONE; per SPMI device USID identity matters. regmap-spmi extendedwrite is synchronous throughSPMIarbiter; pmic_arb_wait_for_done polls DONE/error for up to 1000 us and returns denied/failure/dropped/timeout errors. This is completion of a bus command, not proof that charger current has ceased or a new mode has settled. Both raw sources and queries are preserved.

| Setting | Readback/decode evidence | Need before permission / autonomous caveat |
| --- | --- | --- |
| USB numeric 0x1370 | smblib_get_charge_param reads byte; decode code*50mA | <=40, verified mode/override and SDP bits; AICL settled/max status separately read; INT_MAX getter return not actual current |
| FCC 0x1061 | code*50mA | <=40 plus JEITA compensation/engine and actual peer aggregate |
| FV 0x1070 | 3.6V+code*10mV | <=80; hardware JEITA voltage behavior and secondary voltage coupling needed |
| charge enable 0x1042 bit 0 | generic regmap read possible; donor status 1/5 getters | Command echo plus 0x1006 status disabled/inhibited etc with documented latency; donornomandatoryhandshake |
| USB suspend 0x1340 bit 0 | command plus power-path 0x110b bit 6 source-read | Confirm status, active input and peer paths; physical stop not assumed from bit alone |
| ICL mode 0x1366 /override 0x1365 | SDP getter andloadconfigreadexist | Verify selected mode/priority/HCnumericownership; AICL/autonomous behavior cannot be decoded from numeric byte alone |
| APSD/QC/AICL commands | status 0x1307/08/09,0x1106-0a | Self-clearing commands notcomparedasstaticbyte; require documented completion andboundsduringtransition |
| JEITA threshold/engine | readableviaregmap;16-bit BE thresholds | Verify batch span andprofilemapping; autonomous reduction scan change effective current |
| secondary STAT 0x1648 | read command bits | Need peer pin/STAT state plus secondary cfg/enable ack; hardware follower may change |
| watchdog 0x1643/51/53 | config readable; petcommandcanpulse | Needrevalidateafterbite/reset; configurationdoesnotprovepersistentlimits |
| SMB1355ICL/FCC/OV | providerget_charge_param and props; different encodings | Verifyidentifiedpeer and aggregate; OV not FV; cacheddisabledshortcutnotphysicalack |
| GPIO pogo/OTG | GPIO level read possible | Level!=electrical route proof; board interlock/settling/current path needed |


All numericdescriptors allow reliable donor decode for values in range; reserved/out-ofdescriptorcodes must reject, not be clamped into valid readback. Read actual uncached bytes after each write andagainattransactioncommit; check generation and mode-stability. No maskoverwriteofunrelatedbitwithoutcurrentvalidimage. Ifbuswrite succeedsbutreadmismatch/failure, clear permission, mark fault, attempt only proved safe inhibit; if that fails actual physical state UNKNOWN. TimeoutstocheckstatusmustcomefromauthoritativePMICsemantics ratherthanarbitrarydelay.

Alternateevidence forself-clearing commands is documented status completion; for physical stop is documented charger/power path/secondary ack (possibly independentvalidatedroutingmonitor). None is proven complete here. AICL settled observationdoesnotguarantee a future up per bound; changingcable or route requires revalidation. No hardware readback was performed.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
