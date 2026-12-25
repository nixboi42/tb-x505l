# Native API adaptation inventory

**Production adaptations implemented in Phase B: 0.** Safety stop preceded production edits. The following mapping records work required after resolution; it is not a claim of successful backporting.

| API | Donor/current incompatibility | Required mapping / status |
| --- | --- | --- |
| power_supply | standard API exists;59 private properties and private types do not | native standard properties; typed private ops; descriptor/user ABI review — UNIMPLEMENTED |
| extcon | provider-side allocate/register/set-state/properties | include native extcon-provider.h, retain capability/exclusivity and notification errors — UNIMPLEMENTED |
| IIO | qpnp_get_vadc/qpnp_vadc_read vendor API absent | device-scoped IIO; validate raw/processed voltage/temperature scale, supplier lookup and error states — UNIMPLEMENTED |
| PMIC revision | qpnp-revid.h/get_revid_data absent | include soc/qcom/qcom-spmi-pmic.h; qcom_pmic_get, map subtype/rev fields, reject unknown revision rather than guess — UNIMPLEMENTED |
| regulator | donor regulator registration/owner conventions | native regulator_config device/of_node/driver data and current devm registration signature; audit enable/disable ownership — UNIMPLEMENTED |
| SPMI/regmap | parent regmap exists | retain exact address/mask/width/error behavior; do not duplicate bus ownership — UNIMPLEMENTED |
| threaded IRQ | native of_irq_get_byname/devm_request_threaded_irq | retain name/trigger/oneshot/wakeup; controlled shutdown/unwind — UNIMPLEMENTED |
| workqueues | APIs exist; donor lifetime incomplete | unregister event producers before synchronous drain of ALL works, including arb_monitor/pl_taper — UNIMPLEMENTED |
| alarmtimer | donor callback return differs from native void callback | use audited Phase-A PM pattern for sleepable work, cancel alarm before work drain — UNIMPLEMENTED |
| wakeup_source | native registration takes device + name | device-scoped registration, balanced hold/release, return allocation failure — UNIMPLEMENTED |
| class/device | legacy owner/class_attrs fields | current class_groups/attribute groups and lifetime cleanup — UNIMPLEMENTED |
| platform probe/remove | current remove callback void | explicit void removal with proper owner drain; no cast of callback type — UNIMPLEMENTED |
| devm actions | native cleanup actions available | preserve failures and add actions only after successful resource creation — UNIMPLEMENTED |
| DT helpers/GPIO | old numeric GPIO/vendor phandles | native named fwnode/OF and descriptor ownership; explicit stock active levels; validate lengths/limits — UNIMPLEMENTED |
| thermal display events | early/unblank/powerdown event identifiers removed | **BLOCKED**, no proven stock-equivalent observer; no macros or no-op helpers used |

Compiler diagnostics: initial donor attempt failed at qpnp-revid.h (three objects) and of_batterydata.h (one). These are known interface gaps, not an instruction to copy vendor headers. The isolated thermal diagnostic then proves the safety event gap with current headers. No warnings were hidden with casts.

Host-only adaptation: APSD for-loop index int -> size_t to eliminate -Wsign-compare against its fixed ten-element array. The original failing diagnostic is retained in tests/smb5-logic/compile-attempt-1.log; the adapted excerpt hash and exact original body hash are in extraction-receipt.json. This change exists only in generated test code and is NOT a Phase-B source patch. Logging-unused parameters are ignored in host-only mocks; safety signedness warnings are not suppressed.
