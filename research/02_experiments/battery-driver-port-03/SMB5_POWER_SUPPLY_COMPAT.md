# SMB5 property compatibility at the stop

**Implemented private adaptations: 0. Global enum additions: 0. Aliases: 0. Core changes: 0.**

The Phase-A list of 59 absent properties is reused and classified against only the six SMB5 C files and six local headers. Counts: {"CROSS_DRIVER_REQUIRED": 15, "DEFERRED_QG_PROPERTY": 10, "EXISTING_STANDARD_EQUIVALENT": 1, "INTERNAL_COMPAT_PROPERTY": 3, "UNUSED_ON_TBX505X": 1, "USERSPACE_VISIBLE_REQUIRED": 29}. The table is a requirements inventory, not a completed compatibility implementation. USERSPACE_VISIBLE_REQUIRED denotes a candidate needed to preserve the donor's descriptor contract; it does not establish that stock X505X userspace requires every such property.

Existing standard properties retain their native API only where donor units and meaning match: PRESENT, ONLINE, VOLTAGE_NOW, CURRENT_NOW, TEMP, STATUS, HEALTH, CAPACITY, CONSTANT_CHARGE_CURRENT_MAX, CONSTANT_CHARGE_VOLTAGE_MAX, INPUT_CURRENT_LIMIT, CHARGE_CONTROL_LIMIT/MAX. Actual/settled current is not an input limit, INPUT_SUSPEND is not an arbitrary charge behavior, and recharge-SOC operations are not merely a standard threshold assignment. Standard get/set callback signatures do not authorize passing donor private enum IDs to the core.

Missing private charger types (POGO, THUB, USB_FLOAT, HVDCP variants), Type-C role/mode constants and parallel mode values are additional enum/semantic gaps beyond the 59 property tokens. They need scoped internal enums and truthful standard reporting. No global type enum modification was made.

Proposed boundary: typed per-device master/main operations for limits, settled readings and parallel state; typed gauge operations for battery-ID/readiness/debug state/recharge, paired with native standard measurements. No QG implementation, SOC/current/capacity fallback, or fake success endpoint was supplied. Missing provider must remain an error and retain an independent charge inhibit in a future port.

Property-translation behavior is UNTESTED because no adapter exists. Tests exercised unchanged donor policy and Phase-A election semantics, not a fabricated property translator.

| Missing donor property | Classification | SMB5 files | Decision |
| --- | --- | --- | --- |
| `POWER_SUPPLY_PROP_BATTERY_CHARGING_ENABLED` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_BATTERY_TYPE` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_BATT_FULL_CURRENT` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_BATT_PROFILE_VERSION` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_BOOST_CURRENT` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_BUCK_FREQ` | CROSS_DRIVER_REQUIRED | smb5-lib.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_CHARGE_DONE` | CROSS_DRIVER_REQUIRED | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_CHARGING_ENABLED` | CROSS_DRIVER_REQUIRED | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_CONNECTOR_TYPE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_CTM_CURRENT_MAX` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_CYCLE_COUNTS` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_DEBUG_BATTERY` | CROSS_DRIVER_REQUIRED | smb5-lib.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_DIE_HEALTH` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_DP_DM` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_ESR_ACTUAL` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_ESR_NOMINAL` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_FCC_DELTA` | USERSPACE_VISIBLE_REQUIRED | battery.c, qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_FCC_STEPPER_ENABLE` | CROSS_DRIVER_REQUIRED | battery.c, qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_FLASH_ACTIVE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_FLASH_TRIGGER` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_HVDCP_OPTI_ALLOWED` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_HW_CURRENT_MAX` | USERSPACE_VISIBLE_REQUIRED | battery.c, qpnp-smb5.c, smb5-lib.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_LIMITED` | CROSS_DRIVER_REQUIRED | battery.c, qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_NOW` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c, smb5-lib.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_SETTLED` | CROSS_DRIVER_REQUIRED | battery.c, qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_INPUT_SUSPEND` | USERSPACE_VISIBLE_REQUIRED | battery.c, qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_INPUT_VOLTAGE_SETTLED` | CROSS_DRIVER_REQUIRED | battery.c, qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_MIN_ICL` | INTERNAL_COMPAT_PROPERTY | battery.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_MOISTURE_DETECTED` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_PARALLEL_BATFET_MODE` | CROSS_DRIVER_REQUIRED | battery.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PARALLEL_DISABLE` | CROSS_DRIVER_REQUIRED | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PARALLEL_FCC_MAX` | CROSS_DRIVER_REQUIRED | battery.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PARALLEL_MODE` | CROSS_DRIVER_REQUIRED | battery.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PD_ACTIVE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_PD_CURRENT_MAX` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_PD_IN_HARD_RESET` | INTERNAL_COMPAT_PROPERTY | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PD_USB_SUSPEND_SUPPORTED` | INTERNAL_COMPAT_PROPERTY | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PD_VOLTAGE_MAX` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_PD_VOLTAGE_MIN` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_PE_START` | CROSS_DRIVER_REQUIRED | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_PR_SWAP` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_QC_OPTI_DISABLE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_REAL_TYPE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_RECHARGE_SOC` | CROSS_DRIVER_REQUIRED | qpnp-smb5.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_RERUN_AICL` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_RESISTANCE` | EXISTING_STANDARD_EQUIVALENT | smb5-lib.c, step-chg-jeita.c | Read RESISTANCE -> native INTERNAL_RESISTANCE only if identical microOhm semantics; no writable alias; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_RESISTANCE_CAPACITIVE` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_RESISTANCE_ID` | CROSS_DRIVER_REQUIRED | smb5-lib.c, step-chg-jeita.c | NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply |
| `POWER_SUPPLY_PROP_RESISTANCE_NOW` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_SDP_CURRENT_MAX` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_SET_SHIP_MODE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_SOC_REPORTING_READY` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_SOH` | DEFERRED_QG_PROPERTY | none | No SMB5 C/header consumer in this closure; defer gauge ABI |
| `POWER_SUPPLY_PROP_STEP_CHARGING_ENABLED` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c, step-chg-jeita.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_SW_JEITA_ENABLED` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c, step-chg-jeita.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_SYSTEM_TEMP_LEVEL` | UNUSED_ON_TBX505X | qpnp-smb5.c | Not an operative consumer here; SYSTEM_TEMP_LEVEL is orphan writeability case, use existing CHARGE_CONTROL_LIMIT for thermal level |
| `POWER_SUPPLY_PROP_TYPEC_CC_ORIENTATION` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_TYPEC_MODE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
| `POWER_SUPPLY_PROP_TYPEC_POWER_ROLE` | USERSPACE_VISIBLE_REQUIRED | qpnp-smb5.c | Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED |
