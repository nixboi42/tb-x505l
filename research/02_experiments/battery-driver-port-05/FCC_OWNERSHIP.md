# FCC: not closed

Primary 0x1061 donor descriptor 0..3 A/50mA; one numeric dispatch in smb5_usb_main_set_prop. A direct main CONSTANT_CHARGE_CURRENT_MAX request bypasses FCC minimum election and accepts 3 A. DT HW_LIMIT2A can bound normal votes only while present and honored; debug force, direct properties and split composition still need final guards.

| Owner/source | Raise/exceed possibility | Route and restore behavior |
| --- | --- | --- |
| DT/profile | Positive profile/property may raise; exact stock 2 A remains required | HW_LIMIT andBATT_PROFILE ->FCC MIN; missing DT donor reads firmware FCC; never accept that as safety config |
| thermal | Restriction/removal can raise; accepted latch retains strongest | FCC/CHG_DISABLE; latch design accepted, not integrated |
| step/JEITA | Profiles/ranges supply FCC; zero JEITA vote abstains; unplug removes votes | step-chg-jeita.c workers ->FCC; reruns/restores normal election |
| hardware JEITA | Donor current delta is non positive (subtracts compensation) | smblib_get_jeita_cc_delta ->FCC_DELTA; disabling HW JEITA removes reduction |
| main user/internal property | 3 A direct request possible | main setter ->encoder ->0x1061 |
| charger master / secondary | Aggregate may exceed 2 A despite 2 A total election | get_fcc_split ->PL_DISABLE callback/stepper ->main+parallel properties |
| debug / factory/runin | Force can bypass minimum; runin USB/DC suspension removal affects charging | voter force, battery property paths and sysfs policy |
| PM/errors/re-election | No explicit master PM transaction; cached election survives callback failure | Repeated same vote may skip retry; negative FCC ignores programming; read/set errors can retain old state |


For well-formed nonstacked policy with 0<=slave_pct<=100, non positive JEITA delta and successful ordered writes, slave<=total and master=total-slave, so algebraic sum=total before quantization. Stacked mode keeps master=total because peer current traverses its BATFET; blindly summing registers is wrong. Neither algebra proves physical topology or intermediate states. `slave_pct_store` does not check 0..100: source test with 200 yields 4 A slave and 0 A master from a 2 A election. Signed multiplies/adds can overflow; unsigned-long-to-int conversion can wrap. Require checked 64 bit budgets and producer validation before split, not per-primary clamps alone.

| Source | Policy function | Vote client / enable / value |
| --- | --- | --- |
| raw/donor/qcom/qpnp-smb5.c:1582 | smb5_batt_set_prop | BATT_PROFILE_VOTER / true / val->intval |
| raw/donor/qcom/qpnp-smb5.c:2185 | smb5_init_hw | HW_LIMIT_VOTER / chip->dt.batt_profile_fcc_ua > 0 / chip->dt.batt_profile_fcc_ua |
| raw/donor/qcom/qpnp-smb5.c:2189 | smb5_init_hw | BATT_PROFILE_VOTER / chg->batt_profile_fcc_ua > 0 / chg->batt_profile_fcc_ua |
| raw/donor/qcom/smb5-lib.c:1906 | smblib_set_prop_system_temp_level | THERMAL_DAEMON_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:1908 | smblib_set_prop_system_temp_level | THERMAL_DAEMON_VOTER / true / chg->thermal_mitigation[chg->system_temp_level] |
| raw/donor/qcom/smb5-lib.c:3168 | smblib_usb_plugin_hard_reset_locked | FCC_STEPPER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3185 | smblib_usb_plugin_hard_reset_locked | FCC_STEPPER_VOTER / true / 1500000 |
| raw/donor/qcom/smb5-lib.c:3293 | smblib_usb_plugin_locked | FCC_STEPPER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3346 | smblib_usb_plugin_locked | FCC_STEPPER_VOTER / true / 1500000 |
| raw/donor/qcom/battery.c:352 | restrict_chg_store | RESTRICT_CHG_VOTER / chip->restricted_charging_enabled / chip->restricted_current |
| raw/donor/qcom/battery.c:381 | restrict_cur_store | RESTRICT_CHG_VOTER / chip->restricted_charging_enabled / chip->restricted_current |
| raw/donor/qcom/battery.c:571 | pl_taper_work | TAPER_STEPPER_VOTER / true / eff_fcc_ua |
| raw/donor/qcom/battery.c:599 | pl_taper_work | TAPER_STEPPER_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:458 | handle_step_chg_config | STEP_CHG_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:479 | handle_step_chg_config | STEP_CHG_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:488 | handle_step_chg_config | STEP_CHG_VOTER / true / fcc_ua |
| raw/donor/qcom/step-chg-jeita.c:518 | handle_jeita | JEITA_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:553 | handle_jeita | JEITA_VOTER / fcc_ua ? true : false / fcc_ua |



Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
