# First deployment / charge-enable gate

Current result: **NO_CHARGER_ENABLE**. Static stock values are confirmed; port/runtime behavior has not been implemented or verified.

| Requirement | Existing evidence | Remaining port/hardware acceptance |
| --- | --- | --- |
| FV exact4400000uv | Confirmed DT/profile cell | Decode/sign/width proof, bounded writer paths, verified actual programmed value; warm JEITA lower4150000uv preserved |
| Max FCC2000000ua | Confirmed DT and profile2000ma | No generic3A/subtype/profile/default/user request can exceed board ceiling; election + direct-register path checks |
| Max USBICL2000000ua | Confirmed DT; detection can select lower limits | No HVDCP/Type-C/USB/weak-adapter override exceeds2A; no unconditional2A on an input with lower capability |
| Thermal2A/1.5A/1A/.8A/.5A/.2A | Confirmed cells; donor levels0–6 behavior identified | Exact index mapping, active external policy, thermal disable at6, supplier HW JEITA and die temp; OEM UI policy resolved |
| Both profiles/select tolerance | Confirmed IDs56/21kohm and15% | Donor integer boundaries/null/no-match tested; one profile owner; no forced ATL; physical manufacturer remains UNKNOWN |
| Readable battery temperature | Donor30k supplier tables identified | Current ADC raw/30k support, units and NTC-missing criteria calibrated/validated; no25C synthetic success |
| Readable battery ID | Prior safe live ~56k estimate | Exact channel/reference/pull-up/scaling and failure handling in new consumers; no double scaling |
| Charger/QG IRQ resources | Exact stock tuples/names preserved | Current child/parent IRQ mapping, polarity/wake/thread handling and unplug/fault transitions validated |
| Correct revid/workarounds | Current MFD API exists; silicon revision previously UNKNOWN | Read trustworthy revision via existing infrastructure in authorized stage; map donor revision semantics; reject unsupported revision |
| Signed termination/recharge/watchdog/timer | Confirmed termination0xffffff56/-170ma, QG270ma,4350mV/99SOC; absent timer override | Preserve distinct meanings, signed BE conversion, lower threshold default and related watchdog semantics; resolve exact timer/default behavior |
| No fallback exceeds stock limits | Donor contains generic3A/DT-default paths | Require valid limits/profile/temp before writes; all notifications/votes/callbacks/userspace writes bounded; invalid data keeps inhibit |
| Truthful SOC/counter | Kernel userspace data channel identified | Working algorithm consumer/runtime data validation; omit unavailable/stale attributes rather than fake50%SOC or0counter |
| No accidental probe side effects | Normal probes/getters proven write-capable | Distinct observation contract, pre-write inhibit, error unwind, IRQ/work/suspend/shutdown audit |

Unknown safety-critical default/temperature/profile/resource/policy => NO_CHARGER_ENABLE. Stock source 4.9.122 and exact shipped source/runtime mismatch are not waived by DT equality. Safe basic charging requires complete protection behavior, not only top-level voltage/current constants. Observational/package-only phases do not authorize active charger initialization. No check above was claimed passed through a hardware test in this task.
