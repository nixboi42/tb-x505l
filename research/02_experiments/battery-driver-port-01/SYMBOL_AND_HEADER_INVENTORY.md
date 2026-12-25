# Header and symbol inventory

Every driver build source and private/direct header edge is in raw/dependency-graph.json. The lexical inventory records 670 SMB5/QG symbol entries (separate per stack), including internal calls, macros and callbacks. It does not pretend to be an ELF undefined-symbol list: preprocessing and a real build must resolve conditional branches, macros and function pointers. UNKNOWN entries are retained rather than assigned guessed providers. References are capped at12 per symbol, while all distinct names remain listed. Source header presence alone is classified PRESENT_API_DIFFERENT pending signature review; reviewed compatible APIs are separately identified in API_COMPATIBILITY.md.

## Headers

| Stack | Header | Classification | Same path in current snapshot? |
| --- | --- | --- | --- |
| SMB5 | `drivers/power/supply/qcom/battery.h` | MISSING_SMALL | No |
| SMB5 | `drivers/power/supply/qcom/schgm-flash.h` | MISSING_SMALL | No |
| SMB5 | `drivers/power/supply/qcom/smb5-lib.h` | MISSING_SMALL | No |
| SMB5 | `drivers/power/supply/qcom/smb5-reg.h` | MISSING_SMALL | No |
| SMB5 | `drivers/power/supply/qcom/step-chg-jeita.h` | MISSING_SMALL | No |
| SMB5 | `drivers/power/supply/qcom/storm-watch.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/alarmtimer.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/batterydata-lib.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/bitops.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/debugfs.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/delay.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/device.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/errno.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/extcon.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/fb.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/gpio.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/interrupt.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/irq.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/irqreturn.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/kernel.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/ktime.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/list.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/log2.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/module.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/mutex.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/notifier.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/of.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/of_batterydata.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/of_gpio.h` | UNKNOWN | No |
| SMB5 | `include/linux/of_irq.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/platform_device.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/pm_wakeup.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/pmic-voter.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/power_supply.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/printk.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/qpnp/qpnp-adc.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/qpnp/qpnp-revid.h` | MISSING_SMALL | No |
| SMB5 | `include/linux/regmap.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/regulator/consumer.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/regulator/driver.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/regulator/machine.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/regulator/of_regulator.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/slab.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/spinlock.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/string.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/types.h` | PRESENT_API_DIFFERENT | Yes |
| SMB5 | `include/linux/workqueue.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `drivers/power/supply/qcom/fg-alg.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-battery-profile.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-core.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-defs.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-profile-lib.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-reg.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-sdam.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-soc.h` | MISSING_SMALL | No |
| QG | `drivers/power/supply/qcom/qg-util.h` | MISSING_SMALL | No |
| QG | `include/linux/alarmtimer.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/batterydata-lib.h` | MISSING_SMALL | No |
| QG | `include/linux/bitops.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/cdev.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/debugfs.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/device.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/err.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/errno.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/fcntl.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/fs.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/interrupt.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/kernel.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/ktime.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/list.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/module.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/mutex.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/of.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/of_batterydata.h` | MISSING_SMALL | No |
| QG | `include/linux/of_irq.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/platform_device.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/pmic-voter.h` | MISSING_SMALL | No |
| QG | `include/linux/power_supply.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/printk.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/qpnp/qpnp-adc.h` | MISSING_SMALL | No |
| QG | `include/linux/qpnp/qpnp-revid.h` | MISSING_SMALL | No |
| QG | `include/linux/ratelimit.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/regmap.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/regulator/consumer.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/rtc.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/slab.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/sort.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/spinlock.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/string.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/linux/uaccess.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/uapi/linux/ioctl.h` | PRESENT_API_DIFFERENT | Yes |
| QG | `include/uapi/linux/qg-profile.h` | MISSING_SMALL | No |
| QG | `include/uapi/linux/qg.h` | MISSING_SMALL | No |

## Call/macro names and observed providers/exports

Stock/current exports are indexed from actual EXPORT_SYMBOL/EXPORT_SYMBOL_GPL declarations in recovered sources; absence here means not observed in this snapshot, not proof of absent symbols throughout the full kernel. Full stock exports and provider/reference details are in raw/symbol-inventory.json. A definition is not an exported modular provider. Stock-private board globals and pmic-voter linkage need particular attention.

| Stack | Symbol | Kind | Classification | Stock definition candidates | Current exported-provider evidence |
| --- | --- | --- | --- | --- | --- |
| SMB5 | `ARRAY_SIZE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `BIT` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `CHGR_JEITA_THRESHOLD_BASE_REG` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `DEFINE_SIMPLE_ATTRIBUTE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `DEFINE_SPINLOCK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ERR_PTR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:23` |  |
| SMB5 | `GENMASK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ICL` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `INIT_DELAYED_WORK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `INIT_WORK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `IS_BETWEEN` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `IS_ERR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:33` |  |
| SMB5 | `IS_ERR_OR_NULL` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:38` |  |
| SMB5 | `IS_USBIN` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `LIST_HEAD` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `MODULE_DESCRIPTION` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `MODULE_LICENSE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `PTR_ERR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:28` |  |
| SMB5 | `RAW_TERM_CURR` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `STATUS` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `VBAT_TO_VRAW_ADC` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `__ATTR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `__ATTR_RO` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `__pm_relax` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:181` |  |
| SMB5 | `__pm_stay_awake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:177` |  |
| SMB5 | `abs` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `aicl_status_dump` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:118` |  |
| SMB5 | `alarm_cancel` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:422` |
| SMB5 | `alarm_init` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:337` |
| SMB5 | `alarm_start_relative` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:370` |
| SMB5 | `alarmtimer_get_rtcdev` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:80` |
| SMB5 | `batt_temp_changed_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:2977` |  |
| SMB5 | `be32_to_cpup` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `callback` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `cancel_delayed_work_sync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/workqueue.c:4562` |
| SMB5 | `cancel_work_sync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/workqueue.c:4525` |
| SMB5 | `chg_state_change_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:2956` |  |
| SMB5 | `class_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `container_of` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `create_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:572` |  |
| SMB5 | `d` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `debugfs_create_dir` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:179` |  |
| SMB5 | `debugfs_create_file` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:164` |  |
| SMB5 | `debugfs_create_u32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:247` |  |
| SMB5 | `debugfs_remove_recursive` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:203` |  |
| SMB5 | `destroy_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:676` |  |
| SMB5 | `dev_err` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `dev_get_regmap` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1147` | `drivers/base/regmap/regmap.c:1525` |
| SMB5 | `device_init_wakeup` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:165` |  |
| SMB5 | `devm_extcon_dev_allocate` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/extcon.h:345` | `drivers/extcon/devres.c:87` |
| SMB5 | `devm_extcon_dev_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/extcon.h:329` | `drivers/extcon/devres.c:138` |
| SMB5 | `devm_free_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/devres.c:194` |
| SMB5 | `devm_kzalloc` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/device.h:662` |  |
| SMB5 | `devm_power_supply_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:883` | `drivers/power/supply/power_supply_core.c:1749` |
| SMB5 | `devm_regulator_get` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regulator/consumer.h:288` |  |
| SMB5 | `devm_regulator_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `devm_request_threaded_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/devres.c:110` |
| SMB5 | `disable_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:727` |
| SMB5 | `disable_irq_nosync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:705` |
| SMB5 | `disable_irq_wake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/interrupt.h:389` |  |
| SMB5 | `div64_s64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `div_s64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `duV` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `enable_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:821` |
| SMB5 | `enable_irq_wake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/interrupt.h:384` |  |
| SMB5 | `entries` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `extcon_set_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/extcon.h:382` | `drivers/extcon/extcon.c:756` |
| SMB5 | `extcon_set_state_sync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/extcon.h:365` | `drivers/extcon/extcon.c:608` |
| SMB5 | `fb_register_client` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/fb.h:183` |  |
| SMB5 | `fb_unregister_client` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/fb.h:188` |  |
| SMB5 | `find_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:454` |  |
| SMB5 | `for_each_available_child_of_node` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `get_client_id` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:149` |  |
| SMB5 | `get_client_str` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:172` |  |
| SMB5 | `get_client_vote` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:248` |  |
| SMB5 | `get_client_vote_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:234` |  |
| SMB5 | `get_effective_client_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:311` |  |
| SMB5 | `get_effective_result` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:283` |  |
| SMB5 | `get_effective_result_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:275` |  |
| SMB5 | `get_fcc_split` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:421` |  |
| SMB5 | `get_fcc_stepper_params` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:473` |  |
| SMB5 | `get_proc` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `get_revid_data` | EXTERNAL_CALL_OR_MACRO | MISSING_SMALL | `include/linux/qpnp/qpnp-revid.h:278`, `drivers/platform/msm/qpnp-revid.c:107` |  |
| SMB5 | `get_rp_based_dcp_current` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:2470` |  |
| SMB5 | `get_sdp_current` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:1048` |  |
| SMB5 | `get_settled_split` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:132` |  |
| SMB5 | `get_step_chg_jeita_setting_from_profile` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:202` |  |
| SMB5 | `get_val` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:358` |  |
| SMB5 | `get_valid_pullup` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-smb5.c:350` |  |
| SMB5 | `gpio_direction_output` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/gpio.h:141` |  |
| SMB5 | `gpio_get_value` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/gpio.h:53`, `include/linux/gpio.h:151` |  |
| SMB5 | `gpio_is_valid` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/gpio.h:99` |  |
| SMB5 | `gpio_to_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/gpio.h:68`, `include/linux/gpio.h:205` |  |
| SMB5 | `handle_battery_insertion` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:616` |  |
| SMB5 | `handle_jeita` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:503` |  |
| SMB5 | `handle_main_charge_type` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1294` |  |
| SMB5 | `handle_parallel_in_taper` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1422` |  |
| SMB5 | `handle_settled_icl_change` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1350` |  |
| SMB5 | `handle_step_chg_config` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:439` |  |
| SMB5 | `handle_usb_change` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1451` |  |
| SMB5 | `icl_change_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3088` |  |
| SMB5 | `ilog2` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `int` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `is_batt_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:960`, `drivers/power/supply/qcom/qpnp-qg.c:246`, `drivers/power/supply/qcom/step-chg-jeita.c:102` |  |
| SMB5 | `is_between` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `is_bms_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:113` |  |
| SMB5 | `is_client_vote_enabled` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:212` |  |
| SMB5 | `is_client_vote_enabled_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:201` |  |
| SMB5 | `is_flash_active` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/schgm-flash.c:104` |  |
| SMB5 | `is_main_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:950` |  |
| SMB5 | `is_parallel_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1229`, `drivers/power/supply/qcom/qg-util.c:274` |  |
| SMB5 | `is_storming` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/storm-watch.c:23` |  |
| SMB5 | `is_usb_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:251`, `drivers/power/supply/qcom/step-chg-jeita.c:124` |  |
| SMB5 | `kfree` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `kstrdup` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `kstrtoul` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/kernel.h:295` |  |
| SMB5 | `ktime_get` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ktime_get_boottime` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ktime_sub` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ktime_to_ms` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:211` |  |
| SMB5 | `ktime_us_delta` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:216` |  |
| SMB5 | `kzalloc` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/slab.h:634` |  |
| SMB5 | `lct_register_powermanger` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-smb5.c:3072` |  |
| SMB5 | `lct_unregister_powermanger` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-smb5.c:3082` |  |
| SMB5 | `length` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `list_add` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:61` |  |
| SMB5 | `list_del` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:105` |  |
| SMB5 | `list_empty` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:187` |  |
| SMB5 | `list_for_each_entry` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `lock_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:180` |  |
| SMB5 | `max` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `mdelay` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `memset` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/string.h:270` |  |
| SMB5 | `min` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `module_param_named` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `module_platform_driver` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `ms_to_ktime` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:302` |  |
| SMB5 | `msecs_to_jiffies` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `msleep` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `mutex_init` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `mutex_lock` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `mutex_unlock` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `of_batterydata_get_best_profile` | EXTERNAL_CALL_OR_MACRO | STOCK_PRIVATE | `include/linux/of_batterydata.h:58`, `drivers/of/of_batterydata.c:317` |  |
| SMB5 | `of_find_node_by_name` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:545` |  |
| SMB5 | `of_find_node_by_phandle` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:576` |  |
| SMB5 | `of_find_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:632` |  |
| SMB5 | `of_get_named_gpio` | EXTERNAL_CALL_OR_MACRO | MISSING_SMALL | `include/linux/of_gpio.h:140` |  |
| SMB5 | `of_get_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:699` |  |
| SMB5 | `of_irq_get_byname` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of_irq.h:66` |  |
| SMB5 | `of_node_put` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:130` |  |
| SMB5 | `of_parse_phandle` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:725` |  |
| SMB5 | `of_property_count_elems_of_size` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:647` |  |
| SMB5 | `of_property_for_each_string` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `of_property_read_bool` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:1016` |  |
| SMB5 | `of_property_read_string` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:685` |  |
| SMB5 | `of_property_read_u32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:1038` |  |
| SMB5 | `of_property_read_u32_array` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:463`, `include/linux/of.h:671` |  |
| SMB5 | `pl_config_init` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1546` |  |
| SMB5 | `pl_dbg` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `pl_determine_initial_status` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1540` |  |
| SMB5 | `pl_register_notifier` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1526` |  |
| SMB5 | `platform_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/platform_device.h:211` |  |
| SMB5 | `platform_set_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/platform_device.h:216` |  |
| SMB5 | `pm_relax` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:183` |  |
| SMB5 | `pm_stay_awake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:179` |  |
| SMB5 | `pogo_path_enable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:1435` |  |
| SMB5 | `power_supply_changed` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:112` | `drivers/power/supply/power_supply_core.c:162` |
| SMB5 | `power_supply_get_by_name` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:380` | `drivers/power/supply/power_supply_core.c:483` |
| SMB5 | `power_supply_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:962` | `drivers/power/supply/power_supply_core.c:1777` |
| SMB5 | `power_supply_get_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:494` | `drivers/power/supply/power_supply_core.c:1279` |
| SMB5 | `power_supply_reg_notifier` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:553` | `drivers/power/supply/power_supply_core.c:1489` |
| SMB5 | `power_supply_set_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:508` | `drivers/power/supply/power_supply_core.c:1336` |
| SMB5 | `power_supply_unreg_notifier` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:559` | `drivers/power/supply/power_supply_core.c:1495` |
| SMB5 | `pr_debug` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `pr_err` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `pr_err_ratelimited` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `pr_fmt` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `pr_info` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `pr_warn` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `printk` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `qcom_batt_deinit` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/battery.c:1686` |  |
| SMB5 | `qcom_batt_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/battery.c:1561` |  |
| SMB5 | `qcom_step_chg_deinit` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:810` |  |
| SMB5 | `qcom_step_chg_init` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:740` |  |
| SMB5 | `qpnp_get_vadc` | EXTERNAL_CALL_OR_MACRO | MISSING_MAJOR | `include/linux/qpnp/qpnp-adc.h:2289`, `drivers/hwmon/qpnp-adc-voltage.c:1931` |  |
| SMB5 | `qpnp_vadc_read` | EXTERNAL_CALL_OR_MACRO | MISSING_MAJOR | `include/linux/qpnp/qpnp-adc.h:2126`, `drivers/hwmon/qpnp-adc-voltage.c:2196` |  |
| SMB5 | `queue_work` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/workqueue.h:474` |  |
| SMB5 | `rdev_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `read_otg_id_adc` | EXTERNAL_CALL_OR_MACRO | STOCK_PRIVATE | `drivers/usb/phy/phy-msm-usb.c:3551` |  |
| SMB5 | `read_range_data_from_node` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:135` |  |
| SMB5 | `regmap_bulk_read` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1042` | `drivers/base/regmap/regmap.c:3226` |
| SMB5 | `regmap_bulk_write` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1021` | `drivers/base/regmap/regmap.c:2407` |
| SMB5 | `regmap_read` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1028` | `drivers/base/regmap/regmap.c:2879` |
| SMB5 | `regmap_update_bits` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `regmap_write` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:993` | `drivers/base/regmap/regmap.c:1993` |
| SMB5 | `regulator_disable` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regulator/consumer.h:381` |  |
| SMB5 | `regulator_enable` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regulator/consumer.h:376` |  |
| SMB5 | `regulator_is_enabled` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regulator/consumer.h:397` |  |
| SMB5 | `request_threaded_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:2204` |
| SMB5 | `rerun_election` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:438` |  |
| SMB5 | `reset_storm_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/storm-watch.c:61` |  |
| SMB5 | `schedule_delayed_work` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/workqueue.h:590` |  |
| SMB5 | `schedule_work` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/workqueue.h:533` |  |
| SMB5 | `schgm_flash_get_vreg_ok` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/schgm-flash.c:109` |  |
| SMB5 | `schgm_flash_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/schgm-flash.c:178` |  |
| SMB5 | `schgm_flash_parse_dt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/schgm-flash.c:76` |  |
| SMB5 | `schgm_flash_torch_priority` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/schgm-flash.c:155` |  |
| SMB5 | `seq_printf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `set_proc` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `set_sdp_current` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:994` |  |
| SMB5 | `sign_extend32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/bitops.h:160` |  |
| SMB5 | `single_open` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `smb5_chg_config_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:283` |  |
| SMB5 | `smb5_configure_internal_pull` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:376` |  |
| SMB5 | `smb5_configure_iterm_thresholds` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2026` |  |
| SMB5 | `smb5_configure_iterm_thresholds_adc` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1962` |  |
| SMB5 | `smb5_configure_micro_usb` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1871` |  |
| SMB5 | `smb5_configure_mitigation` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1918` |  |
| SMB5 | `smb5_configure_typec` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1789` |  |
| SMB5 | `smb5_create_debugfs` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2932`, `drivers/power/supply/qcom/qpnp-smb5.c:2964` |  |
| SMB5 | `smb5_determine_initial_status` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2461` |  |
| SMB5 | `smb5_disable_interrupts` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2890` |  |
| SMB5 | `smb5_free_interrupts` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2875` |  |
| SMB5 | `smb5_get_adc_data` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:578` |  |
| SMB5 | `smb5_get_irq_index_byname` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2750` |  |
| SMB5 | `smb5_get_prop_batt_iterm` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1353` |  |
| SMB5 | `smb5_init_batt_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1680` |  |
| SMB5 | `smb5_init_dc_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1295` |  |
| SMB5 | `smb5_init_hw` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2041` |  |
| SMB5 | `smb5_init_usb_main_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1191` |  |
| SMB5 | `smb5_init_usb_port_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1039` |  |
| SMB5 | `smb5_init_usb_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:941` |  |
| SMB5 | `smb5_init_vbus_regulator` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1709` |  |
| SMB5 | `smb5_init_vconn_regulator` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:1751` |  |
| SMB5 | `smb5_parse_dt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:402` |  |
| SMB5 | `smb5_post_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2430` |  |
| SMB5 | `smb5_request_interrupt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2762` |  |
| SMB5 | `smb5_request_interrupts` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2830` |  |
| SMB5 | `smb5_show_charger_status` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-smb5.c:2969` |  |
| SMB5 | `smblib_batch_read` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:95` |  |
| SMB5 | `smblib_batch_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:106` |  |
| SMB5 | `smblib_configure_hvdcp_apsd` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:708` |  |
| SMB5 | `smblib_configure_wdog` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2085` |  |
| SMB5 | `smblib_create_votables` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4494` |  |
| SMB5 | `smblib_dbg` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `smblib_deinit` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4679` |  |
| SMB5 | `smblib_destroy_votables` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4577` |  |
| SMB5 | `smblib_disable_hw_jeita` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2063` |  |
| SMB5 | `smblib_dm_pulse` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1964` |  |
| SMB5 | `smblib_dp_dm` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1990` |  |
| SMB5 | `smblib_dp_pulse` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1950` |  |
| SMB5 | `smblib_err` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `smblib_force_vbus_voltage` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1978` |  |
| SMB5 | `smblib_get_apsd_result` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:356` |  |
| SMB5 | `smblib_get_charge_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2850` |  |
| SMB5 | `smblib_get_charge_param` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:232` |  |
| SMB5 | `smblib_get_icl_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1170` |  |
| SMB5 | `smblib_get_jeita_cc_delta` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:127` |  |
| SMB5 | `smblib_get_pe_start` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2429` |  |
| SMB5 | `smblib_get_prop_batt_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1547` |  |
| SMB5 | `smblib_get_prop_batt_charge_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1798` |  |
| SMB5 | `smblib_get_prop_batt_charge_type` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1677` |  |
| SMB5 | `smblib_get_prop_batt_health` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1708` |  |
| SMB5 | `smblib_get_prop_batt_present` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1529` |  |
| SMB5 | `smblib_get_prop_batt_status` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1562` |  |
| SMB5 | `smblib_get_prop_dc_online` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2126` |  |
| SMB5 | `smblib_get_prop_dc_present` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2110` |  |
| SMB5 | `smblib_get_prop_dfp_mode` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2301` |  |
| SMB5 | `smblib_get_prop_die_health` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2436` |  |
| SMB5 | `smblib_get_prop_fcc_delta` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2827` |  |
| SMB5 | `smblib_get_prop_from_bms` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:676` |  |
| SMB5 | `smblib_get_prop_from_bq27541` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:690` |  |
| SMB5 | `smblib_get_prop_input_current_limited` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1778` |  |
| SMB5 | `smblib_get_prop_input_current_settled` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2389` |  |
| SMB5 | `smblib_get_prop_input_suspend` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1520` |  |
| SMB5 | `smblib_get_prop_input_voltage_settled` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2396` |  |
| SMB5 | `smblib_get_prop_pd_in_hard_reset` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2422` |  |
| SMB5 | `smblib_get_prop_pr_swap_in_progress` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4120` |  |
| SMB5 | `smblib_get_prop_system_temp_level` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1764` |  |
| SMB5 | `smblib_get_prop_system_temp_level_max` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1771` |  |
| SMB5 | `smblib_get_prop_typec_cc_orientation` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2239` |  |
| SMB5 | `smblib_get_prop_typec_mode` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2330` |  |
| SMB5 | `smblib_get_prop_typec_power_role` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2349` |  |
| SMB5 | `smblib_get_prop_ufp_mode` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2273` |  |
| SMB5 | `smblib_get_prop_usb_online` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2172` |  |
| SMB5 | `smblib_get_prop_usb_present` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2156` |  |
| SMB5 | `smblib_get_prop_usb_voltage_max` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2197` |  |
| SMB5 | `smblib_get_prop_usb_voltage_max_design` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2219` |  |
| SMB5 | `smblib_get_pulse_cnt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:983` |  |
| SMB5 | `smblib_get_usb_suspend` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:255` |  |
| SMB5 | `smblib_handle_apsd_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3583` |  |
| SMB5 | `smblib_handle_hvdcp_3p0_auth_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3456` |  |
| SMB5 | `smblib_handle_hvdcp_check_timeout` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3473` |  |
| SMB5 | `smblib_handle_hvdcp_detect_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3495` |  |
| SMB5 | `smblib_handle_rp_change` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3814` |  |
| SMB5 | `smblib_handle_sdp_enumeration_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3387` |  |
| SMB5 | `smblib_handle_slow_plugin_timeout` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3380` |  |
| SMB5 | `smblib_handle_usb_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2505` |  |
| SMB5 | `smblib_hvdcp_adaptive_voltage_change` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3397` |  |
| SMB5 | `smblib_icl_override` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:165` |  |
| SMB5 | `smblib_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4589` |  |
| SMB5 | `smblib_masked_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:112` |  |
| SMB5 | `smblib_micro_usb_plugin` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3140` |  |
| SMB5 | `smblib_notify_device_mode` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:212` |  |
| SMB5 | `smblib_notify_extcon_props` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:195` |  |
| SMB5 | `smblib_notify_usb_host` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:220` |  |
| SMB5 | `smblib_read` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:83` |  |
| SMB5 | `smblib_recover_from_soft_jeita` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2779` |  |
| SMB5 | `smblib_register_notifier` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:823` |  |
| SMB5 | `smblib_request_dpdm` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:725` |  |
| SMB5 | `smblib_rerun_apsd` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:765` |  |
| SMB5 | `smblib_rerun_apsd_if_required` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:959` |  |
| SMB5 | `smblib_run_aicl` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1920` |  |
| SMB5 | `smblib_set_adapter_allowance` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:577` |  |
| SMB5 | `smblib_set_charge_param` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:499` |  |
| SMB5 | `smblib_set_dc_suspend` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:564` |  |
| SMB5 | `smblib_set_icl_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1070` |  |
| SMB5 | `smblib_set_moisture_protection` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1212` |  |
| SMB5 | `smblib_set_opt_switcher_freq` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:476` |  |
| SMB5 | `smblib_set_prop_batt_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1844` |  |
| SMB5 | `smblib_set_prop_batt_status` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1854` |  |
| SMB5 | `smblib_set_prop_boost_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2608` |  |
| SMB5 | `smblib_set_prop_input_current_limited` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1913` |  |
| SMB5 | `smblib_set_prop_input_suspend` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1820` |  |
| SMB5 | `smblib_set_prop_pd_active` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2704` |  |
| SMB5 | `smblib_set_prop_pd_current_max` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2492` |  |
| SMB5 | `smblib_set_prop_pd_in_hard_reset` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2760` |  |
| SMB5 | `smblib_set_prop_pd_voltage_max` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2684` |  |
| SMB5 | `smblib_set_prop_pd_voltage_min` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2664` |  |
| SMB5 | `smblib_set_prop_pr_swap_in_progress` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4127` |  |
| SMB5 | `smblib_set_prop_sdp_current_max` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2590` |  |
| SMB5 | `smblib_set_prop_ship_mode` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2744` |  |
| SMB5 | `smblib_set_prop_system_temp_level` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:1874` |  |
| SMB5 | `smblib_set_prop_typec_power_role` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:2626` |  |
| SMB5 | `smblib_set_usb_pd_allowed_voltage` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:612` |  |
| SMB5 | `smblib_set_usb_suspend` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:536` |  |
| SMB5 | `smblib_stat_sw_override_cfg` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:178` |  |
| SMB5 | `smblib_suspend_on_debug_battery` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:937` |  |
| SMB5 | `smblib_update_jeita` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:4389` |  |
| SMB5 | `smblib_update_usb_type` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:777` |  |
| SMB5 | `smblib_usb_plugin_hard_reset_locked` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3149` |  |
| SMB5 | `smblib_usb_plugin_locked` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:3268` |  |
| SMB5 | `smblib_uusb_removal` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:872` |  |
| SMB5 | `smblib_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/smb5-lib.c:101` |  |
| SMB5 | `snprintf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `spin_lock_irqsave` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `spin_unlock_irqrestore` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/spinlock.h:360` |  |
| SMB5 | `split_settled` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:213` |  |
| SMB5 | `sprintf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `sscanf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `status_change_work` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1479`, `drivers/power/supply/qcom/step-chg-jeita.c:649` |  |
| SMB5 | `step_chg_register_notifier` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/step-chg-jeita.c:726` |  |
| SMB5 | `strcmp` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `sysfs_create_file` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `sysfs_remove_file` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `typec_attach_detach_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3899` |  |
| SMB5 | `typec_or_rid_detection_change_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3839` |  |
| SMB5 | `typec_rp_med_high` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| SMB5 | `typec_sink_insertion` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3682` |  |
| SMB5 | `typec_sink_removal` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3725` |  |
| SMB5 | `typec_src_insertion` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3696` |  |
| SMB5 | `typec_src_removal` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3736` |  |
| SMB5 | `typec_state_change_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3873` |  |
| SMB5 | `unlock_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:185` |  |
| SMB5 | `update_storm_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/storm-watch.c:68` |  |
| SMB5 | `update_sw_icl_max` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3502` |  |
| SMB5 | `usb_plugin_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3367` |  |
| SMB5 | `usb_source_change_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:3613` |  |
| SMB5 | `usecs_to_jiffies` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| SMB5 | `validate_parallel_icl` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:190` |  |
| SMB5 | `vote` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:352` |  |
| SMB5 | `vote_max` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:131` |  |
| SMB5 | `vote_min` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:100` |  |
| SMB5 | `vote_set_any` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:74` |  |
| SMB5 | `wakeup_source_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:140` |  |
| SMB5 | `wakeup_source_unregister` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:145` |  |
| SMB5 | `wdog_bark_irq_handler` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/smb5-lib.c:4052` |  |
| QG | `ARRAY_SIZE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `CAP` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `DECIUV_TO_UV` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `DEFINE_SIMPLE_ATTRIBUTE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `DEFINE_SPINLOCK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `DIV_ROUND_CLOSEST` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ERR_PTR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:23` |  |
| QG | `ESR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ESR_CHG_MIN_IBAT_UA` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `GENMASK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `INIT_DELAYED_WORK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `INIT_WORK` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `IS_ERR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:33` |  |
| QG | `IS_ERR_OR_NULL` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:38` |  |
| QG | `I_RAW_TO_UA` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `LIST_HEAD` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `MODULE_DESCRIPTION` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `MODULE_LICENSE` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `PTR_ERR` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/err.h:28` |  |
| QG | `SD` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `UV_TO_DECIUV` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `V_RAW_TO_UV` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `abs` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `alarm_cancel` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:422` |
| QG | `alarm_init` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:337` |
| QG | `alarm_start_relative` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:370` |
| QG | `alarmtimer_get_rtcdev` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/time/alarmtimer.c:80` |
| QG | `alloc_chrdev_region` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `awake_voter` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `be32_to_cpup` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `callback` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `cancel_delayed_work_sync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/workqueue.c:4562` |
| QG | `cancel_work_sync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/workqueue.c:4525` |
| QG | `cap_learning_begin` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:418` |  |
| QG | `cap_learning_done` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:468` |  |
| QG | `cap_learning_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:680` |  |
| QG | `cap_learning_post_process` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:312` |  |
| QG | `cap_learning_post_profile_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:628` |  |
| QG | `cap_learning_process_full_data` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:379` |  |
| QG | `cap_learning_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:506` |  |
| QG | `cdev_add` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `cdev_del` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `cdev_init` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `charge_full` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `check_y_cable_status` | EXTERNAL_CALL_OR_MACRO | STOCK_PRIVATE | `drivers/usb/phy/phy-msm-usb.c:3558` |  |
| QG | `class_create` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `class_destroy` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `container_of` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `copy_from_user` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `copy_to_user` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `create_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:572` |  |
| QG | `cycle_count_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:286` |  |
| QG | `cycle_count_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:155` |  |
| QG | `debugfs_create_dir` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:179` |  |
| QG | `debugfs_create_file` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:164` |  |
| QG | `debugfs_create_u32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:247` |  |
| QG | `debugfs_remove_recursive` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/debugfs.h:203` |  |
| QG | `destroy_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:676` |  |
| QG | `dev_err` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `dev_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/device.h:920` |  |
| QG | `dev_get_regmap` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1147` | `drivers/base/regmap/regmap.c:1525` |
| QG | `device` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `device_create` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `device_destroy` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `devm_kfree` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `devm_kzalloc` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/device.h:662` |  |
| QG | `devm_power_supply_register` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:883` | `drivers/power/supply/power_supply_core.c:1749` |
| QG | `devm_request_threaded_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/devres.c:110` |
| QG | `disable_irq_nosync` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:705` |
| QG | `disable_irq_wake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/interrupt.h:389` |  |
| QG | `div64_s64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `div64_u64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `div_s64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `div_u64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `enable_irq` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  | `kernel/irq/manage.c:821` |
| QG | `enable_irq_wake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/interrupt.h:384` |  |
| QG | `find_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:454` |  |
| QG | `for_each_available_child_of_node` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `get_batt_id_ohm` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:2435` |  |
| QG | `get_bucket_cycle_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:200` |  |
| QG | `get_cc_soc` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `get_client_id` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:149` |  |
| QG | `get_client_str` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:172` |  |
| QG | `get_client_vote_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:234` |  |
| QG | `get_cycle_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:255` |  |
| QG | `get_cycle_counts` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:223` |  |
| QG | `get_effective_client_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:311` |  |
| QG | `get_effective_result_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:275` |  |
| QG | `get_fifo_done_time` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:220` |  |
| QG | `get_fifo_length` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:130` |  |
| QG | `get_learned_capacity` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `get_length` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-battery-profile.c:229` |  |
| QG | `get_next_update_time` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-soc.c:82` |  |
| QG | `get_revid_data` | EXTERNAL_CALL_OR_MACRO | MISSING_SMALL | `include/linux/qpnp/qpnp-revid.h:278`, `drivers/platform/msm/qpnp-revid.c:107` |  |
| QG | `get_rtc_time` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:187` |  |
| QG | `get_sample_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:153` |  |
| QG | `get_sample_interval` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:170` |  |
| QG | `get_time_to_full_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:799` |  |
| QG | `get_ttf_param` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `ibat` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ilog2` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `init_waitqueue_head` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `int` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `interpolate_single_row_lut` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-profile-lib.c:29` |  |
| QG | `interpolate_slope` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-profile-lib.c:235` |  |
| QG | `interpolate_soc` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-profile-lib.c:66` |  |
| QG | `interpolate_var` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-profile-lib.c:158` |  |
| QG | `is_batt_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:960`, `drivers/power/supply/qcom/qpnp-qg.c:246`, `drivers/power/supply/qcom/step-chg-jeita.c:102` |  |
| QG | `is_battery_present` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:68` |  |
| QG | `is_between` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `is_client_vote_enabled_locked` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:201` |  |
| QG | `is_debug_batt_id` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:82` |  |
| QG | `is_parallel_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/battery.c:1229`, `drivers/power/supply/qcom/qg-util.c:274` |  |
| QG | `is_parallel_enabled` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:286` |  |
| QG | `is_scaling_required` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-soc.c:119` |  |
| QG | `is_sticky_register` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:28` |  |
| QG | `is_usb_available` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:251`, `drivers/power/supply/qcom/step-chg-jeita.c:124` |  |
| QG | `is_usb_present` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-util.c:263` |  |
| QG | `kcalloc` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/slab.h:591` |  |
| QG | `kfree` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `kmalloc_array` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/slab.h:576` |  |
| QG | `kstrdup` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ktime_get` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ktime_get_boottime` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ktime_ms_delta` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:221` |  |
| QG | `ktime_to_ms` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:211` |  |
| QG | `kzalloc` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/slab.h:634` |  |
| QG | `linear_interpolate` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-profile-lib.c:19` |  |
| QG | `list_add` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:61` |  |
| QG | `list_del` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:105` |  |
| QG | `list_empty` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/list.h:187` |  |
| QG | `list_for_each_entry` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `lock_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:180` |  |
| QG | `lookup_soc_ocv` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-battery-profile.c:397` |  |
| QG | `maint_soc_timeout` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-soc.c:144` |  |
| QG | `max` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `memcpy` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/string.h:280` |  |
| QG | `memset` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/string.h:270` |  |
| QG | `min` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `min_ibat` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `module_param_named` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `module_platform_driver` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ms_to_ktime` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/ktime.h:302` |  |
| QG | `msecs_to_jiffies` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `msleep` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `mutex_destroy` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/mutex.h:99` |  |
| QG | `mutex_init` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `mutex_lock` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `mutex_unlock` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `of_batterydata_get_best_profile` | EXTERNAL_CALL_OR_MACRO | STOCK_PRIVATE | `include/linux/of_batterydata.h:58`, `drivers/of/of_batterydata.c:317` |  |
| QG | `of_find_node_by_name` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:545` |  |
| QG | `of_find_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:632` |  |
| QG | `of_irq_get_byname` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of_irq.h:66` |  |
| QG | `of_node_put` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:130` |  |
| QG | `of_parse_phandle` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:725` |  |
| QG | `of_property_for_each_string` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `of_property_read_bool` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:1016` |  |
| QG | `of_property_read_string` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:685` |  |
| QG | `of_property_read_u32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:1038` |  |
| QG | `of_property_read_u32_array` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/of.h:463`, `include/linux/of.h:671` |  |
| QG | `platform_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/platform_device.h:211` |  |
| QG | `platform_set_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/platform_device.h:216` |  |
| QG | `pm_relax` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:183` |  |
| QG | `pm_stay_awake` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/pm_wakeup.h:179` |  |
| QG | `poll_wait` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `power_supply_changed` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:112` | `drivers/power/supply/power_supply_core.c:162` |
| QG | `power_supply_get_by_name` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:380` | `drivers/power/supply/power_supply_core.c:483` |
| QG | `power_supply_get_drvdata` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:962` | `drivers/power/supply/power_supply_core.c:1777` |
| QG | `power_supply_get_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:494` | `drivers/power/supply/power_supply_core.c:1279` |
| QG | `power_supply_reg_notifier` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:553` | `drivers/power/supply/power_supply_core.c:1489` |
| QG | `power_supply_set_property` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `drivers/power/supply/power_supply_core.c:508` | `drivers/power/supply/power_supply_core.c:1336` |
| QG | `pr_debug` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `pr_err` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `pr_fmt` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `pr_info` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `pr_warn` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `pr_warn_ratelimited` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `prime_cc_soc` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `process_resume` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:3555` |  |
| QG | `process_rt_fifo_data` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:465` |  |
| QG | `process_suspend` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qpnp-qg.c:3482` |  |
| QG | `put_user` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `qg_adjust_sys_soc` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-soc.c:49` |  |
| QG | `qg_alg_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:3070` |  |
| QG | `qg_battery_status_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2088` |  |
| QG | `qg_batterydata_exit` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-battery-profile.c:495` |  |
| QG | `qg_batterydata_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-battery-profile.c:430` |  |
| QG | `qg_charge_full_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1865` |  |
| QG | `qg_dbg` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `qg_determine_pon_soc` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2606` |  |
| QG | `qg_esr_estimate` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:855` |  |
| QG | `qg_get_battery_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1529` |  |
| QG | `qg_get_battery_current` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:363` |  |
| QG | `qg_get_battery_temp` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:312` |  |
| QG | `qg_get_battery_type` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1509` |  |
| QG | `qg_get_battery_voltage` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:398` |  |
| QG | `qg_get_irq_index_byname` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2998` |  |
| QG | `qg_get_learned_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1387` |  |
| QG | `qg_get_nominal_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-battery-profile.c:412` |  |
| QG | `qg_handle_battery_insertion` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2039` |  |
| QG | `qg_handle_battery_removal` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2021` |  |
| QG | `qg_hw_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2780` |  |
| QG | `qg_init_psy` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2226` |  |
| QG | `qg_load_battery_profile` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2472` |  |
| QG | `qg_masked_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:93` |  |
| QG | `qg_master_hold` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:175` |  |
| QG | `qg_notify_charger` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:199` |  |
| QG | `qg_parallel_status_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1969` |  |
| QG | `qg_parse_battery_profile` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-battery-profile.c:252` |  |
| QG | `qg_parse_dt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:3178` |  |
| QG | `qg_post_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2979` |  |
| QG | `qg_process_accumulator` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:378` |  |
| QG | `qg_process_esr_data` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:749` |  |
| QG | `qg_process_fifo` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:287` |  |
| QG | `qg_process_rt_fifo` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:437` |  |
| QG | `qg_read` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:36` |  |
| QG | `qg_read_ocv` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:91` |  |
| QG | `qg_read_raw_data` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:114` |  |
| QG | `qg_register_device` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2389` |  |
| QG | `qg_request_interrupt` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:3010` |  |
| QG | `qg_request_irqs` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:3048` |  |
| QG | `qg_retrieve_esr_params` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:666` |  |
| QG | `qg_scale_soc` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-soc.c:288` |  |
| QG | `qg_sdam_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:245` |  |
| QG | `qg_sdam_multibyte_read` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:178` |  |
| QG | `qg_sdam_multibyte_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:154` |  |
| QG | `qg_sdam_read` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:123` |  |
| QG | `qg_sdam_read_all` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:201` |  |
| QG | `qg_sdam_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-sdam.c:93` |  |
| QG | `qg_set_wa_flags` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2760` |  |
| QG | `qg_setup_battery` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2563` |  |
| QG | `qg_soc_exit` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-soc.c:351` |  |
| QG | `qg_soc_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-soc.c:337` |  |
| QG | `qg_store_esr_params` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:714` |  |
| QG | `qg_store_learned_capacity` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:1412` |  |
| QG | `qg_store_soc_params` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:261` |  |
| QG | `qg_update_fifo_length` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:142` |  |
| QG | `qg_usb_status_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:2000` |  |
| QG | `qg_vbat_low_wa` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:532` |  |
| QG | `qg_vbat_thresholds_config` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qpnp-qg.c:599` |  |
| QG | `qg_write` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:66` |  |
| QG | `qg_write_monotonic_soc` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/qg-util.c:298` |  |
| QG | `qpnp_get_vadc` | EXTERNAL_CALL_OR_MACRO | MISSING_MAJOR | `include/linux/qpnp/qpnp-adc.h:2289`, `drivers/hwmon/qpnp-adc-voltage.c:1931` |  |
| QG | `qpnp_vadc_read` | EXTERNAL_CALL_OR_MACRO | MISSING_MAJOR | `include/linux/qpnp/qpnp-adc.h:2126`, `drivers/hwmon/qpnp-adc-voltage.c:2196` |  |
| QG | `regmap_bulk_read` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1042` | `drivers/base/regmap/regmap.c:3226` |
| QG | `regmap_bulk_write` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1021` | `drivers/base/regmap/regmap.c:2407` |
| QG | `regmap_raw_read` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1035` | `drivers/base/regmap/regmap.c:3005` |
| QG | `regmap_read` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:1028` | `drivers/base/regmap/regmap.c:2879` |
| QG | `regmap_update_bits` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `regmap_write` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/regmap.h:993` | `drivers/base/regmap/regmap.c:1993` |
| QG | `restore_count` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `restore_cycle_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:60` |  |
| QG | `rtc_class_close` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `rtc_class_open` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `rtc_read_time` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `rtc_tm_to_time` | EXTERNAL_CALL_OR_MACRO | STOCK_PRIVATE | `include/linux/rtc.h:46` |  |
| QG | `rtc_valid_tm` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `scale_soc_stop` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-soc.c:231` |  |
| QG | `schedule_delayed_work` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/workqueue.h:590` |  |
| QG | `schedule_work` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/workqueue.h:533` |  |
| QG | `seq_printf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `sign_extend32` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/bitops.h:160` |  |
| QG | `sign_extend64` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/bitops.h:171` |  |
| QG | `single_open` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `snprintf` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `sort` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `spin_lock_irqsave` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `spin_unlock_irqrestore` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/spinlock.h:360` |  |
| QG | `store_count` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `store_cycle_count` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/fg-alg.c:115` |  |
| QG | `store_learned_capacity` | EXTERNAL_CALL_OR_MACRO | UNKNOWN |  |  |
| QG | `strcmp` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `strlcpy` | EXTERNAL_CALL_OR_MACRO | MISSING_SMALL | `include/linux/string.h:233` |  |
| QG | `strlen` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT | `include/linux/string.h:209` |  |
| QG | `time` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `ttf_circ_buf_add` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:702` |  |
| QG | `ttf_circ_buf_clr` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:709` |  |
| QG | `ttf_circ_buf_median` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:721` |  |
| QG | `ttf_get_time_to_empty` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:1126` |  |
| QG | `ttf_get_time_to_full` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:1042` |  |
| QG | `ttf_lerp` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:749` |  |
| QG | `ttf_tte_init` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:1233` |  |
| QG | `ttf_update` | INTRA_STACK | MISSING_MAJOR | `drivers/power/supply/qcom/fg-alg.c:1199` |  |
| QG | `unlock_votable` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:185` |  |
| QG | `unregister_chrdev_region` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `update_msoc` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/qg-soc.c:169` |  |
| QG | `vote` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:352` |  |
| QG | `vote_max` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:131` |  |
| QG | `vote_min` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:100` |  |
| QG | `vote_set_any` | INTRA_STACK | MISSING_SMALL | `drivers/power/supply/qcom/pmic-voter.c:74` |  |
| QG | `wait_event_interruptible` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `wake_up_interruptible` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
| QG | `work_pending` | EXTERNAL_CALL_OR_MACRO | PRESENT_API_DIFFERENT |  |  |
