# Applicability

Overall decision: **X505L_POWER_CONFIG_IDENTICAL_AND_REUSABLE** for the S001149 ROW stock configuration. Reusability means the corresponding original configuration is valid exact-X505X evidence for future design; it does not mean the downstream DT format can directly bind the current kernel or that deployment is approved by this task.

| Component / fact | Classification | Scope / limit |
| --- | --- | --- |
| X505X product/build identity and recovered firmware payloads | EXACT_X505X_CONFIRMED | Verified internal build.prop + kernel, public mirror; publisher signature not independently verified |
| PM8953/PMI632 topology, SMB5/QG compatible/resources/IRQs | SHARED_X505L_X505X_CONFIRMED | All84 corresponding raw FDTs identical; live USIDs align |
| Charger float/FCC/ICL/termination/recharge/thermal cells | SHARED_X505L_X505X_CONFIRMED | Exact stock bytes; missing timer overrides do not prove runtime defaults |
| ATL/Sunwoda profile IDs,15%tolerance, JEITA/FCC/OCV/impedance | SHARED_X505L_X505X_CONFIRMED | Both valid in exactX505X stock; retain both and selection |
| Vendor thermal-engine.conf | SHARED_X505L_X505X_CONFIRMED | Corresponding file byte-identical |
| Source selector integer boundaries/fallback implementation | SAME_FAMILY_ONLY | Related4.9.122 source; exact4.9.205 source not recovered |
| Existing live battery-ID raw samples / DT mapping | EXACT_X505X_CONFIRMED | Actual user's tablet read-only samples; mapping0x4b recorded |
| Estimated ID ~56kohm and ATL selector match | SAME_FAMILY_ONLY for source interpretation | Strong consistency evidence using recovered voltage/model; not independently calibrated against stock |
| Physical pack manufacturer, silicon revision | UNKNOWN | No pack marking/stock battery-type result or revision register audit |
| Generic overlay SMB1355 physical population | UNKNOWN | A DT description alone does not prove presence |
| Exact production source / kernel executable equivalence / omitted-policy defaults | UNKNOWN | Different kernel binary; matched source unavailable |

Safety-critical values have exact/shared stock authority before any proposal to use them. Future design must retain encoded values and model semantics and resolve current-driver API mapping. An exact profile may be reused without guessing a physical vendor if the original validated multi-profile selector is implemented; single-profile hard-coding remains unsupported. No safety value was guessed, patched or deployed.
