# Direct-write bypass disposition

Countdefinition: four named primary control write sites to the requested five settings bypass numeric parameter encoding: threecharge-enable an done input suspend. **Two sites (soft-JEITA off/on) bypassCHG_DISABLE election**. Ordinary enable callback and suspend helper are known policy helpers but not guarded/readback transactions. Zero separately named direct numeric USB/FCC/FV writes were found in the five-file primary set. The generic encoder'sdynamicparam->reg write is one shared numeric rawsink, not an additional field-specificbypass.

| Site | Class / current behavior | Required production disposition | Result |
| --- | --- | --- | --- |
| smb5-lib.c:1338 CHG_DISABLEcallback | NORMAL_SETTER ->0x1042 bit 0; no final verify | Route through shared permission transaction; enable only after verified generation | OPEN |
| smb5-lib.c:2804 soft JEITA off | ERROR_RECOVERY ->full 0x1042=0 | Replace with held disable token under coordinator; preserve other fields by proved mask | OPEN |
| smb5-lib.c:2810 soft JEITA on | ERROR_RECOVERY ->full 0x1042=1 without vote | Remove direct enable; re-elect guards and verify before permission | OPEN |
| smb5-lib.c:548 USB suspend | MODE_TRANSITION ->0x1340 bit 0; negatives/0/INT_MAXunsuspend | Guard suspend clear together with limit/mode ownership; read status | OPEN |
| smb5-lib.c:103/109/114 full/bulk/mask wrappers | DIRECT_RAW_WRITE generic addresses unrestricted | Single device-awareprotectedwrite API; preflight every address/mask/span | OPEN |
| main setter numeric /INT_MAX mode | NORMAL_SETTER bypassesvotable; INT_MAX skips code | Mandatory clamps before mode branch plus raw encoder guard | OPEN |
| mode/APSD/AICL/JEITA/watchdog/STAT/flash | INITIALIZATION/MODE/IRQ restores and commands | All inventorysitesclassified; define per field allowed transitions/fixed-safe proof | UNPROVEN fixed-safety |
| SMB1355 enable/ICL/FCC/OV andsecureunlock | PARALLEL_PATH separatebus/limits/pin control | Guard aggregate/device identity/enable order and separate OV contract | OPEN |
| GPIO94/130andPHY94 | MODE_TRANSITION multipleowners | Exclusive board route owner and verified interlock | OPEN |
| donor/target force interface | DEBUG_INTERFACE callback outside MIN | Remove production force or enforce guard downstream;0444aloneinsufficient | OPEN |
| factory/runin/ship property | FACTORY_TEST/normal property modes | No enableorunsuspend outside coordinator; explicitlyreviewshipandfactorybits | OPEN |
| native regmap debugfs write | Not compiled: #undef REGMAP_ALLOW_WRITE_DEBUGFS | No active generic debug write atpinnedtarget; read-onlyregisterview | EXCLUDED |
| otherMFD/direct SPMI helpers | UNKNOWN kernel-wideownership | Audit/block alternative access toprotecteddevice/peripheral | NOT EXCLUDED |


Broaderinventory:168 sites includingnumeric, mode, transport, secondary and GPIOs; not 168 independentcorebypasses. Per-siteclass/conditional/address/mask argument inREGISTER_WRITER_CLOSURE.md and queries/writers.json. Rawunknownsarekeptopen. No productionremoval/rerouteis claimed: user permits prototype only after complete proof, whichhasfailed.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
