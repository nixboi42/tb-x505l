# Writer closure assessment: incomplete production ownership

Inventory includes 428 lexical function definitions,3471 calls,168 register/parameter/GPIO writer sites across the five primary charging files, donor voter, USB PHY and SMB1355 provider. Of these,114 sites are in the five primary files. Each is enumerated below with line, classifier and conditional alternatives. These are source sites, not hardware writes or proven stock-reachable branches. `#if0`, P407, Type-C and shared PM855B paths are retained visibly. UNKNOWN classifiers are unresolved ownership, not silently treated as fixed-safe.

| Field | Primary numeric setter sites | Named property-forwarder sites (main and peer) | Distinct forwarding functions | Functions |
| --- | --- | --- | --- | --- |
| USB_ICL | 1 | 6 | 2 | split_settled, usb_icl_vote_callback |
| FCC | 1 | 10 | 2 | fcc_stepper_work, pl_disable_vote_callback |
| FV | 1 | 2 | 1 | pl_fv_vote_callback |


USB final writer:0x1370 <-regmap_write <-smblib_write <-smblib_set_charge_param <-smblib_set_icl_current <-smb5_usb_main_set_prop(CURRENT_MAX) <-indirect power_supply dispatch <-USB vote callback, split_settled, status/IRQ/USB PHY and external property clients. Numeric dispatch count 1; generic parameter encoder and generic regmap sink each 1. FCC and FV final writers 0x1061/0x1070 use the same encoder <-smb5_usb_main_set_prop <-pl_disable_vote_callback/fcc_stepper_work and pl_fv_vote_callback respectively <-FCC/FV minimum election <-DT/profile/step/JEITA/thermal/user votes. The provider property setter is an externally invocable boundary; lack of a textual caller is not exclusion.

Enable 0x1042 <-smblib_masked_write <-smblib_chg_disable_vote_callback <-CHG_DISABLE SET_ANY (init, user, thermal, recharge/debug). It also <-smblib_write <-smblib_recover_from_soft_jeita <-batt_temp_changed_irq_handler <-initial-status replay or registered battery-temperature IRQ. Input suspend 0x1340 <-smblib_masked_write <-smblib_set_usb_suspend <-smblib_set_icl_current <-both vote and direct property clients. Mode/current interpretation also traverses 0x1366,0x1365,0x1362/63,0x1380, APSD/AICL/STAT/OTG/flash commands.

Peer graph: distinct I2C regmap identity ->secure unlock/full/mask/forced write ->smb1355 parameter/enable helpers ->parallel power_supply callback ->battery.c split, stepper, FV and disable policy; master STAT can drive its pin. USB PHY independently controls routing GPIO94 and publishes USB properties. Donor and target voter force callbacks bypass MIN and call hardware policy callbacks directly.

Evidence [queries/reverse-call-graph.json](queries/reverse-call-graph.json) contains all lexical reverse edges; [queries/callbacks.txt](queries/callbacks.txt) preserves function-pointer registrations; [queries/limits.txt](queries/limits.txt) preserves external property/vote boundaries. [queries/io.txt](queries/io.txt) searches all copied donor C/headers, including sibling QG/raw helpers. Other QG helpers use different bases, but computed addresses and shared parent/SPMI access prevent a whole-kernel exclusivity proof. Native transport/debugfs was separately examined; regmap-debugfs writes are compiled out, not counted as an active bypass.

For every field the final full-byte/mask sites can be mechanically matched against the register/mask arguments below; dynamic `param->reg`, JEITA spans and transport helper addresses require the descriptor/manual resolutions above. The inventory is a lexical audit, not formal C pointer or preprocessor closure. Every field's exclusive production writer, all external property clients and autonomous hardware ownership remain UNPROVEN.

| File:line | Writer function | API and exact argument expression | Class | Conditional scope |
| --- | --- | --- | --- | --- |
| raw/donor/qcom/qpnp-smb5.c:384 | smb5_configure_internal_pull | smblib_masked_write(chg, BATIF_ADC_INTERNAL_PULL_UP_REG, mask, val) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:620 | smb5_get_adc_data | smblib_write(chg, BATIF_ADC_CHANNEL_EN_REG, IBATT_CHANNEL_EN_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:636 | smb5_get_adc_data | smblib_write(chg, BATIF_ADC_CHANNEL_EN_REG, reg) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1134 | smb5_usb_main_set_prop | smblib_set_charge_param(chg, &chg->param.fv, val->intval) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1137 | smb5_usb_main_set_prop | smblib_set_charge_param(chg, &chg->param.fcc, val->intval) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1804 | smb5_configure_typec | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, TYPEC_DISABLE_CMD_BIT, TYPEC_DISABLE_CMD_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1814 | smb5_configure_typec | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, TYPEC_DISABLE_CMD_BIT, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1829 | smb5_configure_typec | smblib_write(chg, TYPE_C_INTERRUPT_EN_CFG_1_REG, TYPEC_CCOUT_DETACH_INT_EN_BIT \| TYPEC_CCOUT_ATTACH_INT_EN_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1838 | smb5_configure_typec | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, EN_TRY_SNK_BIT, EN_TRY_SNK_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1849 | smb5_configure_typec | smblib_masked_write(chg, TYPE_C_VCONN_CONTROL_REG, VCONN_EN_SRC_BIT \| VCONN_EN_VALUE_BIT, VCONN_EN_SRC_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1861 | smb5_configure_typec | smblib_write(chg, TYPE_C_INTERRUPT_EN_CFG_2_REG, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1875 | smb5_configure_micro_usb | smblib_masked_write(chg, TYPE_C_INTERRUPT_EN_CFG_2_REG, MICRO_USB_STATE_CHANGE_INT_EN_BIT, MICRO_USB_STATE_CHANGE_INT_EN_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1887 | smb5_configure_micro_usb | smblib_masked_write(chg, TYPE_C_INTERRUPT_EN_CFG_2_REG, TYPEC_WATER_DETECTION_INT_EN_BIT, TYPEC_WATER_DETECTION_INT_EN_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1897 | smb5_configure_micro_usb | smblib_masked_write(chg, TYPEC_U_USB_CFG_REG, EN_MICRO_USB_FACTORY_MODE_BIT, EN_MICRO_USB_FACTORY_MODE_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1907 | smb5_configure_micro_usb | smblib_write(chg, TYPEC_U_USB_WATER_PROTECTION_CFG_REG, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1937 | smb5_configure_mitigation | smblib_masked_write(chg, MISC_THERMREG_SRC_CFG_REG, THERMREG_SW_ICL_ADJUST_BIT \| THERMREG_DIE_ADC_SRC_EN_BIT \| THERMREG_DIE_CMP_SRC_EN_BIT \| THERMREG_CONNECTOR_ADC_SRC_EN_BIT, src_cfg) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1947 | smb5_configure_mitigation | smblib_masked_write(chg, BATIF_ADC_CHANNEL_EN_REG, CONN_THM_CHANNEL_EN_BIT \| DIE_TEMP_CHANNEL_EN_BIT, chan) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:1998 | smb5_configure_iterm_thresholds_adc | smblib_batch_write(chg, CHGR_ADC_ITERM_UP_THD_MSB_REG, (u8 *)&raw_hi_thresh, 2) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2014 | smb5_configure_iterm_thresholds_adc | smblib_batch_write(chg, CHGR_ADC_ITERM_LO_THD_MSB_REG, (u8 *)&raw_lo_thresh, 2) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2068 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, HVDCP_AUTH_ALG_EN_CFG_BIT \| HVDCP_AUTONOMOUS_MODE_EN_CFG_BIT, HVDCP_AUTH_ALG_EN_CFG_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2086 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, (HVDCP_AUTH_ALG_EN_CFG_BIT \| HVDCP_EN_BIT \| HVDCP_AUTONOMOUS_MODE_EN_CFG_BIT), val) | INITIALIZATION | ifdef POGO_SUPPORT |
| raw/donor/qcom/qpnp-smb5.c:2147 | smb5_init_hw | smblib_masked_write(chg, MISC_SMB_EN_CMD_REG, EN_STAT_CMD_BIT, EN_STAT_CMD_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2167 | smb5_init_hw | smblib_set_charge_param(chg, &chg->param.otg_cl, chg->otg_cl_ua) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2205 | smb5_init_hw | smblib_masked_write(chg, USBIN_AICL_OPTIONS_CFG_REG, USBIN_AICL_ADC_EN_BIT, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2213 | smb5_init_hw | smblib_masked_write(chg, USBIN_AICL_OPTIONS_CFG_REG, 0xff, 0x54) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2231 | smb5_init_hw | smblib_masked_write(chg, OTG_OUTPUT_VOLTAGE, 0xff, 0x2b) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2239 | smb5_init_hw | smblib_masked_write(chg, DCDC_OTG_CFG_REG, OTG_EN_SRC_CFG_BIT, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2253 | smb5_init_hw | smblib_masked_write(chg, SNARL_BARK_BITE_WD_CFG_REG, BITE_WDOG_DISABLE_CHARGING_CFG_BIT \| BARK_WDOG_TIMEOUT_MASK \| BITE_WDOG_TIMEOUT_MASK, val) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2273 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, FLOAT_OPTIONS_MASK, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2277 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, FLOAT_OPTIONS_MASK, FORCE_FLOAT_SDP_CFG_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2281 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, FLOAT_OPTIONS_MASK, FLOAT_DIS_CHGING_CFG_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2285 | smb5_init_hw | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, FLOAT_OPTIONS_MASK, SUSPEND_FLOAT_CFG_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2308 | smb5_init_hw | smblib_masked_write(chg, CHARGE_INHIBIT_THRESHOLD_CFG_REG, CHARGE_INHIBIT_THRESHOLD_MASK, INHIBIT_ANALOG_VFLT_MINUS_50MV) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2313 | smb5_init_hw | smblib_masked_write(chg, CHARGE_INHIBIT_THRESHOLD_CFG_REG, CHARGE_INHIBIT_THRESHOLD_MASK, INHIBIT_ANALOG_VFLT_MINUS_100MV) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2318 | smb5_init_hw | smblib_masked_write(chg, CHARGE_INHIBIT_THRESHOLD_CFG_REG, CHARGE_INHIBIT_THRESHOLD_MASK, INHIBIT_ANALOG_VFLT_MINUS_200MV) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2323 | smb5_init_hw | smblib_masked_write(chg, CHARGE_INHIBIT_THRESHOLD_CFG_REG, CHARGE_INHIBIT_THRESHOLD_MASK, INHIBIT_ANALOG_VFLT_MINUS_300MV) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2328 | smb5_init_hw | smblib_masked_write(chg, CHGR_CFG2_REG, CHARGER_INHIBIT_BIT, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2340 | smb5_init_hw | smblib_masked_write(chg, CHGR_CFG2_REG, RECHG_MASK, (chip->dt.auto_recharge_vbat_mv != -EINVAL) ? VBAT_BASED_RECHG_BIT : 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2354 | smb5_init_hw | smblib_batch_write(chg, CHGR_ADC_RECHARGE_THRESHOLD_MSB_REG, (u8 *)&temp, 2) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2362 | smb5_init_hw | smblib_masked_write(chg, CHGR_NO_SAMPLE_TERM_RCHG_CFG_REG, NO_OF_SAMPLE_FOR_RCHG, 2 << NO_OF_SAMPLE_FOR_RCHG_SHIFT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2372 | smb5_init_hw | smblib_masked_write(chg, CHGR_CFG2_REG, RECHG_MASK, (chip->dt.auto_recharge_soc != -EINVAL) ? SOC_BASED_RECHG_BIT : VBAT_BASED_RECHG_BIT) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2383 | smb5_init_hw | smblib_write(chg, CHARGE_RCHG_SOC_THRESHOLD_CFG_REG, (chip->dt.auto_recharge_soc * 255) / 100) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:2391 | smb5_init_hw | smblib_masked_write(chg, CHGR_NO_SAMPLE_TERM_RCHG_CFG_REG, NO_OF_SAMPLE_FOR_RCHG, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:3291 | smb5_remove | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, BC1P2_SRC_DETECT_BIT, BC1P2_SRC_DETECT_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:3310 | smb5_shutdown | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, TYPEC_POWER_ROLE_CMD_MASK, EN_SNK_ONLY_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:3314 | smb5_shutdown | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, HVDCP_AUTONOMOUS_MODE_EN_CFG_BIT, 0) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:3316 | smb5_shutdown | smblib_write(chg, CMD_HVDCP_2_REG, FORCE_5V_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/qpnp-smb5.c:3319 | smb5_shutdown | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, BC1P2_SRC_DETECT_BIT, BC1P2_SRC_DETECT_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:103 | smblib_write | regmap_write(chg->regmap, addr, val) | DIRECT_RAW_WRITE | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:109 | smblib_batch_write | regmap_bulk_write(chg->regmap, addr, val, count) | DIRECT_RAW_WRITE | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:114 | smblib_masked_write | regmap_update_bits(chg->regmap, addr, mask, val) | DIRECT_RAW_WRITE | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:169 | smblib_icl_override | smblib_masked_write(chg, USBIN_LOAD_CFG_REG, ICL_OVERRIDE_AFTER_APSD_BIT, override ? ICL_OVERRIDE_AFTER_APSD_BIT : 0) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:183 | smblib_stat_sw_override_cfg | smblib_masked_write(chg, MISC_SMB_EN_CMD_REG, SMB_EN_OVERRIDE_BIT, override ? SMB_EN_OVERRIDE_BIT : 0) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:481 | smblib_set_opt_switcher_freq | smblib_set_charge_param(chg, &chg->param.freq_switcher, fsw_khz) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:523 | smblib_set_charge_param | smblib_write(chg, param->reg, val_raw) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:548 | smblib_set_usb_suspend | smblib_masked_write(chg, USBIN_CMD_IL_REG, USBIN_SUSPEND_BIT, suspend ? USBIN_SUSPEND_BIT : 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:568 | smblib_set_dc_suspend | smblib_masked_write(chg, DCIN_CMD_IL_REG, DCIN_SUSPEND_BIT, suspend ? DCIN_SUSPEND_BIT : 0) | SUSPEND_RESUME | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:599 | smblib_set_adapter_allowance | smblib_write(chg, USBIN_ADAPTER_ALLOW_CFG_REG, allowed_voltage) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:716 | smblib_configure_hvdcp_apsd | smblib_masked_write(chg, USBIN_OPTIONS_1_CFG_REG, mask, enable ? mask : 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:771 | smblib_rerun_apsd | smblib_masked_write(chg, CMD_APSD_REG, APSD_RERUN_BIT, APSD_RERUN_BIT) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:919 | smblib_uusb_removal | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, (u8)FLOAT_OPTIONS_MASK, chg->float_cfg) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1029 | set_sdp_current | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, FORCE_FLOAT_SDP_CFG_BIT, FORCE_FLOAT_SDP_CFG_BIT) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1038 | set_sdp_current | smblib_masked_write(chg, USBIN_ICL_OPTIONS_REG, CFG_USB3P0_SEL_BIT \| USB51_MODE_BIT, icl_options) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1099 | smblib_set_icl_current | smblib_set_charge_param(chg, &chg->param.usb_icl, icl_ua) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1127 | smblib_set_icl_current | smblib_masked_write(chg, USBIN_ICL_OPTIONS_REG, USBIN_MODE_CHG_BIT, hc_mode ? USBIN_MODE_CHG_BIT : 0) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1226 | smblib_set_moisture_protection | smblib_masked_write(chg, TYPEC_U_USB_CFG_REG, EN_MICRO_USB_FACTORY_MODE_BIT, 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1235 | smblib_set_moisture_protection | smblib_masked_write(chg, TYPE_C_INTERRUPT_EN_CFG_2_REG, TYPEC_WATER_DETECTION_INT_EN_BIT \| MICRO_USB_STATE_CHANGE_INT_EN_BIT, 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1245 | smblib_set_moisture_protection | smblib_masked_write(chg, TYPEC_U_USB_WATER_PROTECTION_CFG_REG, EN_MICRO_USB_WATER_PROTECTION_BIT \| MICRO_USB_DETECTION_ON_TIME_CFG_MASK \| MICRO_USB_DETECTION_PERIOD_CFG_MASK, EN_MICRO_USB_WATER_PROTECTION_BIT \| MICRO_USB_DETECTION_ON_TIME_20_MS \| MICRO_USB_DETECTION_PERIOD_X_100) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1265 | smblib_set_moisture_protection | smblib_masked_write(chg, TYPE_C_INTERRUPT_EN_CFG_2_REG, TYPEC_WATER_DETECTION_INT_EN_BIT \| MICRO_USB_STATE_CHANGE_INT_EN_BIT, TYPEC_WATER_DETECTION_INT_EN_BIT \| MICRO_USB_STATE_CHANGE_INT_EN_BIT) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1277 | smblib_set_moisture_protection | smblib_write(chg, TYPEC_U_USB_WATER_PROTECTION_CFG_REG, 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1285 | smblib_set_moisture_protection | smblib_masked_write(chg, TYPEC_U_USB_CFG_REG, EN_MICRO_USB_FACTORY_MODE_BIT, EN_MICRO_USB_FACTORY_MODE_BIT) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1338 | smblib_chg_disable_vote_callback | smblib_masked_write(chg, CHARGING_ENABLE_CMD_REG, CHARGING_ENABLE_CMD_BIT, chg_disable ? 0 : CHARGING_ENABLE_CMD_BIT) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1392 | smblib_vconn_regulator_enable | smblib_masked_write(chg, TYPE_C_VCONN_CONTROL_REG, VCONN_EN_VALUE_BIT \| VCONN_EN_ORIENTATION_BIT, VCONN_EN_VALUE_BIT \| orientation) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1410 | smblib_vconn_regulator_disable | smblib_masked_write(chg, TYPE_C_VCONN_CONTROL_REG, VCONN_EN_VALUE_BIT, 0) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1439 | pogo_path_enable | gpio_direction_output(chg->otg_enable_gpio,0) | UNKNOWN | ifdef POGO_SUPPORT |
| raw/donor/qcom/smb5-lib.c:1440 | pogo_path_enable | gpio_direction_output(chg->pogo_enable_gpio,0) | UNKNOWN | ifdef POGO_SUPPORT |
| raw/donor/qcom/smb5-lib.c:1444 | pogo_path_enable | gpio_direction_output(chg->pogo_enable_gpio,1) | UNKNOWN | ifdef POGO_SUPPORT |
| raw/donor/qcom/smb5-lib.c:1445 | pogo_path_enable | gpio_direction_output(chg->otg_enable_gpio,1) | UNKNOWN | ifdef POGO_SUPPORT |
| raw/donor/qcom/smb5-lib.c:1465 | smblib_vbus_regulator_enable | smblib_masked_write(chg, DCDC_CMD_OTG_REG, OTG_EN_BIT, OTG_EN_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1486 | smblib_vbus_regulator_disable | smblib_masked_write(chg, DCDC_CMD_OTG_REG, OTG_EN_BIT, 0) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1943 | smblib_run_aicl | smblib_masked_write(chg, AICL_CMD_REG, stat, stat) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1955 | smblib_dp_pulse | smblib_masked_write(chg, CMD_HVDCP_2_REG, SINGLE_INCREMENT_BIT, SINGLE_INCREMENT_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1969 | smblib_dm_pulse | smblib_masked_write(chg, CMD_HVDCP_2_REG, SINGLE_DECREMENT_BIT, SINGLE_DECREMENT_BIT) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:1982 | smblib_force_vbus_voltage | smblib_masked_write(chg, CMD_HVDCP_2_REG, val, val) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2075 | smblib_disable_hw_jeita | smblib_masked_write(chg, JEITA_EN_CFG_REG, mask, disable ? 0 : mask) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2094 | smblib_configure_wdog | smblib_masked_write(chg, WD_CFG_REG, WATCHDOG_TRIGGER_AFP_EN_BIT \| WDOG_TIMER_EN_ON_PLUGIN_BIT \| BARK_WDOG_INT_EN_BIT, val) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2613 | smblib_set_prop_boost_current | smblib_set_charge_param(chg, &chg->param.freq_switcher, val->intval <= chg->boost_threshold_ua ? chg->chg_freq.freq_below_otg_threshold : chg->chg_freq.freq_above_otg_threshold) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2653 | smblib_set_prop_typec_power_role | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, TYPEC_POWER_ROLE_CMD_MASK, power_role) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2751 | smblib_set_prop_ship_mode | smblib_masked_write(chg, SHIP_MODE_REG, SHIP_MODE_EN_BIT, !!val->intval ? SHIP_MODE_EN_BIT : 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2769 | smblib_set_prop_pd_in_hard_reset | smblib_masked_write(chg, TYPE_C_EXIT_STATE_CFG_REG, EXIT_SNK_BASED_ON_CC_BIT, (chg->pd_hard_reset) ? EXIT_SNK_BASED_ON_CC_BIT : 0) | ERROR_RECOVERY | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2804 | smblib_recover_from_soft_jeita | smblib_write(chg, CHARGING_ENABLE_CMD_REG, 0) | ERROR_RECOVERY | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:2810 | smblib_recover_from_soft_jeita | smblib_write(chg, CHARGING_ENABLE_CMD_REG, CHARGING_ENABLE_CMD_BIT) | ERROR_RECOVERY | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:3041 | usbin_uv_irq_handler | smblib_set_charge_param(chg, &chg->param.aicl_5v_threshold, chg->aicl_5v_threshold_mv + AICL_STEP_MV) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:3049 | usbin_uv_irq_handler | smblib_set_charge_param(chg, &chg->param.aicl_cont_threshold, chg->aicl_cont_threshold_mv + AICL_STEP_MV) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:3323 | smblib_usb_plugin_locked | smblib_set_charge_param(chg, &chg->param.aicl_5v_threshold, chg->aicl_5v_threshold_mv) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:3326 | smblib_usb_plugin_locked | smblib_set_charge_param(chg, &chg->param.aicl_cont_threshold, chg->aicl_cont_threshold_mv) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:3795 | typec_src_removal | smblib_masked_write(chg, USBIN_OPTIONS_2_CFG_REG, (u8)FLOAT_OPTIONS_MASK, chg->float_cfg) | MODE_TRANSITION | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4060 | wdog_bark_irq_handler | smblib_write(chg, BARK_BITE_WDOG_PET_REG, BARK_BITE_WDOG_PET_BIT) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4135 | smblib_set_prop_pr_swap_in_progress | smblib_masked_write(chg, TYPE_C_DEBOUNCE_OPTION_REG, REDUCE_TCCDEBOUNCE_TO_2MS_BIT, val->intval ? REDUCE_TCCDEBOUNCE_TO_2MS_BIT : 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4141 | smblib_set_prop_pr_swap_in_progress | smblib_masked_write(chg, TYPE_C_EXIT_STATE_CFG_REG, BYPASS_VSAFE0V_DURING_ROLE_SWAP_BIT, val->intval ? BYPASS_VSAFE0V_DURING_ROLE_SWAP_BIT : 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4156 | smblib_set_prop_pr_swap_in_progress | smblib_masked_write(chg, TYPE_C_CCOUT_CONTROL_REG, TYPEC_CCOUT_SRC_BIT \| TYPEC_CCOUT_BUFFER_EN_BIT \| TYPEC_CCOUT_VALUE_BIT, TYPEC_CCOUT_SRC_BIT \| TYPEC_CCOUT_BUFFER_EN_BIT \| orientation) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4166 | smblib_set_prop_pr_swap_in_progress | smblib_masked_write(chg, TYPE_C_CCOUT_CONTROL_REG, TYPEC_CCOUT_SRC_BIT, 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4174 | smblib_set_prop_pr_swap_in_progress | smblib_masked_write(chg, TYPE_C_MODE_CFG_REG, TYPEC_POWER_ROLE_CMD_MASK, 0) | NORMAL_SETTER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4227 | smblib_uusb_otg_work | smblib_set_charge_param(chg, &chg->param.freq_switcher, otg ? chg->chg_freq.freq_below_otg_threshold : chg->chg_freq.freq_removal) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4310 | smblib_moisture_protection_work | smblib_write(chg, TYPEC_U_USB_WATER_PROTECTION_CFG_REG, 0) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4317 | smblib_moisture_protection_work | smblib_masked_write(chg, TYPEC_U_USB_CFG_REG, EN_MICRO_USB_FACTORY_MODE_BIT, EN_MICRO_USB_FACTORY_MODE_BIT) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4399 | smblib_update_jeita | smblib_batch_write(chg, base, (u8 *)&temp, 2) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/smb5-lib.c:4409 | smblib_update_jeita | smblib_batch_write(chg, base + 2, (u8 *)&temp, 2) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:49 | schgm_flash_ilim2_irq_handler | smblib_write(chg, SCHGM_FLASH_S2_LATCH_RESET_CMD_REG, FLASH_S2_LATCH_RESET_BIT) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:171 | schgm_flash_torch_priority | smblib_masked_write(chg, SCHGM_TORCH_PRIORITY_CONTROL_REG, TORCH_PRIORITY_CONTROL_BIT, reg) | UNKNOWN | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:186 | schgm_flash_init | smblib_write(chg, SCHGM_SOC_BASED_FLASH_DERATE_TH_CFG_REG, chg->flash_derating_soc) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:196 | schgm_flash_init | smblib_write(chg, SCHGM_SOC_BASED_FLASH_DISABLE_TH_CFG_REG, chg->flash_disable_soc) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:212 | schgm_flash_init | smblib_write(chg, SCHGM_FORCE_BOOST_CONTROL, reg) | INITIALIZATION | unconditional lexical scope |
| raw/donor/qcom/schgm-flash.c:221 | schgm_flash_init | smblib_write(chg, SCHGM_TORCH_PRIORITY_CONTROL_REG, reg) | INITIALIZATION | unconditional lexical scope |
| raw/donor/smb1355-charger.c:289 | smb1355_masked_force_write | regmap_write(chip->regmap, (addr & 0xFF00) \| 0xD0, 0xA5) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:294 | smb1355_masked_force_write | regmap_write_bits(chip->regmap, addr, mask, val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:307 | smb1355_masked_write | regmap_write(chip->regmap, (addr & 0xFF00) \| 0xD0, 0xA5) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:312 | smb1355_masked_write | regmap_update_bits(chip->regmap, addr, mask, val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:326 | smb1355_write | regmap_write(chip->regmap, (addr & ~(0xFF)) \| 0xD0, 0xA5) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:331 | smb1355_write | regmap_write(chip->regmap, addr, val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:352 | smb1355_set_charge_param | smb1355_write(chip, param->reg, val_raw) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:390 | die_temp_work | smb1355_masked_write(chip, SMB2CHG_BATIF_ENG_SMISC_DIETEMP, TDIE_COMPARATOR_THRESHOLD, i) | IRQ_WORKER | unconditional lexical scope |
| raw/donor/smb1355-charger.c:451 | smb1355_handle_wdog_bark | smb1355_write(chip, BARK_BITE_WDOG_PET_REG, BARK_BITE_WDOG_PET_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:724 | smb1355_set_parallel_charging | smb1355_masked_write(chip, WD_CFG_REG, WDOG_TIMER_EN_BIT, disable ? 0 : WDOG_TIMER_EN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:737 | smb1355_set_parallel_charging | smb1355_masked_write(chip, CHGR_CFG2_REG, CHG_EN_POLARITY_BIT \| CHG_EN_SRC_BIT, disable ? 0 : CHG_EN_SRC_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:762 | smb1355_set_parallel_charging | smb1355_masked_write(chip, BANDGAP_ENABLE_REG, BANDGAP_ENABLE_CMD_BIT, disable ? 0 : BANDGAP_ENABLE_CMD_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:790 | smb1355_set_current_max | smb1355_set_charge_param(chip, &chip->param.usb_icl, curr) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:801 | smb1355_clk_request | smb1355_masked_force_write(chip, CLOCK_REQUEST_REG, CLOCK_REQUEST_CMD_BIT, enable ? CLOCK_REQUEST_CMD_BIT : 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:826 | smb1355_parallel_set_prop | smb1355_set_charge_param(chip, &chip->param.ov, val->intval) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:830 | smb1355_parallel_set_prop | smb1355_set_charge_param(chip, &chip->param.fcc, val->intval) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:939 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, BATIF_ENG_SCMISC_SPARE1_REG, EXT_BIAS_PIN_BIT, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:947 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, BATIF_CFG_SMISC_BATID_REG, CFG_SMISC_RBIAS_EXT_CTRL_BIT, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:955 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, MISC_CHGR_TRIM_OPTIONS_REG, CMD_RBIAS_EN_BIT, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:964 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, MISC_THERMREG_SRC_CFG_REG, THERMREG_SKIN_CMP_SRC_EN_BIT, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:976 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, BATIF_ENG_SCMISC_SPARE1_REG, EXT_BIAS_PIN_BIT, EXT_BIAS_PIN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:984 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, BATIF_CFG_SMISC_BATID_REG, CFG_SMISC_RBIAS_EXT_CTRL_BIT, CFG_SMISC_RBIAS_EXT_CTRL_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:993 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, MISC_CHGR_TRIM_OPTIONS_REG, CMD_RBIAS_EN_BIT, CMD_RBIAS_EN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1003 | smb1355_tskin_sensor_config | smb1355_masked_write(chip, MISC_THERMREG_SRC_CFG_REG, THERMREG_SKIN_CMP_SRC_EN_BIT, THERMREG_SKIN_CMP_SRC_EN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1027 | smb1355_init_hw | smb1355_masked_write(chip, WD_CFG_REG, WDOG_TIMER_EN_BIT \| WDOG_TIMER_EN_ON_PLUGIN_BIT \| BITE_WDOG_INT_EN_BIT \| BARK_WDOG_INT_EN_BIT, BITE_WDOG_INT_EN_BIT \| BARK_WDOG_INT_EN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1037 | smb1355_init_hw | smb1355_masked_write(chip, SNARL_BARK_BITE_WD_CFG_REG, BITE_WDOG_DISABLE_CHARGING_CFG_BIT, BITE_WDOG_DISABLE_CHARGING_CFG_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1053 | smb1355_init_hw | smb1355_set_charge_param(chip, &chip->param.fcc, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1060 | smb1355_init_hw | smb1355_masked_write(chip, POWER_MODE_HICCUP_CFG, HICCUP_TIMEOUT_CFG_MASK \| MAX_HICCUP_DUETO_BATDIS_MASK, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1070 | smb1355_init_hw | smb1355_masked_write(chip, CFG_REG, VCHG_EN_CFG_BIT, VCHG_EN_CFG_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1079 | smb1355_init_hw | smb1355_masked_write(chip, CHGR_PRE_TO_FAST_THRESHOLD_CFG_REG, PRE_TO_FAST_CHARGE_THRESHOLD_MASK, 0) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1096 | smb1355_init_hw | smb1355_masked_write(chip, SMB2CHG_BATIF_ENG_SMISC_DIETEMP, TDIE_COMPARATOR_THRESHOLD, (range << DIE_LOW_RANGE_SHIFT) \| val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1113 | smb1355_init_hw | smb1355_masked_write(chip, MISC_THERMREG_SRC_CFG_REG, THERMREG_DIE_CMP_SRC_EN_BIT \| BYP_THERM_CHG_CURR_ADJUST_BIT, val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1127 | smb1355_init_hw | smb1355_masked_write(chip, BATIF_ENG_SCMISC_SPARE1_REG, DIE_TEMP_COMP_HYST_BIT, val) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1135 | smb1355_init_hw | smb1355_masked_write(chip, ANA1_ENG_SREFGEN_CFG2_REG, VALLEY_COMPARATOR_EN_BIT, VALLEY_COMPARATOR_EN_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1143 | smb1355_init_hw | smb1355_masked_write(chip, MISC_CUST_SDCDC_ILIMIT_CFG_REG, LS_VALLEY_THRESH_PCT_BIT, LS_VALLEY_THRESH_PCT_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1152 | smb1355_init_hw | smb1355_masked_write(chip, MISC_CUST_SDCDC_ILIMIT_CFG_REG, PCL_LIMIT_MASK, PCL_LIMIT_MASK) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1169 | smb1355_init_hw | smb1355_masked_write(chip, MISC_CUST_SDCDC_CLK_CFG_REG, SWITCHER_CLK_FREQ_MASK, 0x03) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1181 | smb1355_init_hw | smb1355_masked_write(chip, MISC_ENG_SDCDC_RESERVE3_REG, II_SOURCE_BIT \| SCALE_SLOPE_COMP_MASK, II_SOURCE_BIT) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1191 | smb1355_init_hw | smb1355_masked_write(chip, MISC_ENG_SDCDC_INPUT_CURRENT_CFG1_REG, PROLONG_ISENSE_MASK \| SAMPLE_HOLD_DELAY_MASK, ((uint8_t)0x0C << SAMPLE_HOLD_DELAY_SHIFT)) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1201 | smb1355_init_hw | smb1355_masked_write(chip, MISC_ENG_SDCDC_INPUT_CURRENT_CFG2_REG, INPUT_CURRENT_LIMIT_SOURCE_BIT \| HS_II_CORRECTION_MASK, INPUT_CURRENT_LIMIT_SOURCE_BIT \| 0xC) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1214 | smb1355_init_hw | smb1355_masked_write(chip, ANA2_TR_SBQ_ICL_1X_REF_OFFSET_REG, TR_SBQ_ICL_1X_REF_OFFSET, 0x00) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/smb1355-charger.c:1224 | smb1355_init_hw | smb1355_masked_write(chip, USB_TR_SCPATH_ICL_1X_GAIN_REG, TR_SCPATH_ICL_1X_GAIN_MASK, 0x22) | PARALLEL_PATH | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:1643 | msm_otg_suspend | gpio_direction_output(pdata->vddmin_gpio, 1) | SUSPEND_RESUME | ifdef CONFIG_PM_SLEEP |
| raw/donor/phy-msm-usb.c:2221 | msm_hsusb_vbus_power | gpio_direction_output(94,1) | UNKNOWN | ifndef CONFIG_KERNEL_CUSTOM_P407 |
| raw/donor/phy-msm-usb.c:2237 | msm_hsusb_vbus_power | gpio_direction_output(94,0) | UNKNOWN | ifndef CONFIG_KERNEL_CUSTOM_P407 |
| raw/donor/phy-msm-usb.c:3171 | msm_id_status_w | gpio_direction_output(130,0) | UNKNOWN | ifdef Y_CABLE_SUPPORT |
| raw/donor/phy-msm-usb.c:3197 | msm_id_status_w | gpio_direction_output(motg->pdata->switch_sel_gpio, 1) | UNKNOWN | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:3259 | msm_id_irq | gpio_direction_output(130,1) | IRQ_WORKER | ifdef Y_CABLE_SUPPORT |
| raw/donor/phy-msm-usb.c:4799 | msm_otg_probe | gpio_direction_output( motg->pdata->hub_reset_gpio, 1) | INITIALIZATION | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:4816 | msm_otg_probe | gpio_direction_output( motg->pdata->switch_sel_gpio, 1) | INITIALIZATION | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:4923 | msm_otg_probe | gpio_direction_output( motg->pdata->hub_reset_gpio, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:4927 | msm_otg_probe | gpio_direction_output( motg->pdata->hub_reset_gpio, 1) | INITIALIZATION | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:4939 | msm_otg_probe | gpio_direction_output( motg->pdata->usbeth_reset_gpio, 0) | INITIALIZATION | unconditional lexical scope |
| raw/donor/phy-msm-usb.c:4943 | msm_otg_probe | gpio_direction_output( motg->pdata->usbeth_reset_gpio, 1) | INITIALIZATION | unconditional lexical scope |



Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.


## Per-field writer index

Every captured SMB5 register/field is indexed here. Known constant masks filter sites; dynamic masks conservatively retain all possible fields. The detailed JSON records API arguments, conditional scope, mask uncertainty and reverse direct-call ancestors. This remains lexical evidence, with the indirect callback boundaries described above. Extra JEITA/IRQ/flash/OTG rows use the manual resolutions in the map.

| Address | Field | Direct writer functions / sites | Reverse direct-call ancestors |
| --- | --- | --- | --- |
| 0x1006 | BATTERY_CHARGER_STATUS_MASK | None in bounded source; external ownership not excluded |  |
| 0x1007 | CHARGER_ERROR_STATUS_BAT_OV_BIT | None in bounded source; external ownership not excluded |  |
| 0x100b | ENABLE_TRICKLE_BIT | None in bounded source; external ownership not excluded |  |
| 0x100b | ENABLE_PRE_CHARGING_BIT | None in bounded source; external ownership not excluded |  |
| 0x100b | ENABLE_FULLON_MODE_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_SOFT_LIMIT_MASK | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_HOT_SOFT_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_COLD_SOFT_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_TOO_HOT_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_TOO_COLD_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_TOO_HOT_AFP_BIT | None in bounded source; external ownership not excluded |  |
| 0x100d | BAT_TEMP_STATUS_TOO_COLD_AFP_BIT | None in bounded source; external ownership not excluded |  |
| 0x1042 | CHARGING_ENABLE_CMD_BIT | smblib_chg_disable_vote_callback (raw/donor/qcom/smb5-lib.c:1338; mask=constant evaluated); smblib_recover_from_soft_jeita (raw/donor/qcom/smb5-lib.c:2804; mask=constant evaluated); smblib_recover_from_soft_jeita (raw/donor/qcom/smb5-lib.c:2810; mask=constant evaluated) | batt_temp_changed_irq_handler, smb5_determine_initial_status, smb5_probe, smblib_chg_disable_vote_callback, smblib_recover_from_soft_jeita |
| 0x1051 | RECHG_MASK | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2340; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2372; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1051 | VBAT_BASED_RECHG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2340; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2372; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1051 | SOC_BASED_RECHG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2340; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2372; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1051 | CHARGER_INHIBIT_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2328; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1061 | CHGR_FAST_CHARGE_CURRENT_CFG_REG | smb5_usb_main_set_prop (raw/donor/qcom/qpnp-smb5.c:1137; mask=constant evaluated) | smb5_usb_main_set_prop |
| 0x1067 | CHGR_ADC_ITERM_UP_THD_MSB_REG | smb5_configure_iterm_thresholds_adc (raw/donor/qcom/qpnp-smb5.c:1998; mask=constant evaluated) | smb5_configure_iterm_thresholds, smb5_configure_iterm_thresholds_adc, smb5_init_hw, smb5_probe |
| 0x1068 | CHGR_ADC_ITERM_UP_THD_LSB_REG | None in bounded source; external ownership not excluded |  |
| 0x1069 | CHGR_ADC_ITERM_LO_THD_MSB_REG | smb5_configure_iterm_thresholds_adc (raw/donor/qcom/qpnp-smb5.c:2014; mask=constant evaluated) | smb5_configure_iterm_thresholds, smb5_configure_iterm_thresholds_adc, smb5_init_hw, smb5_probe |
| 0x106a | CHGR_ADC_ITERM_LO_THD_LSB_REG | None in bounded source; external ownership not excluded |  |
| 0x106b | NO_OF_SAMPLE_FOR_RCHG | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2362; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2391; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1070 | CHGR_FLOAT_VOLTAGE_CFG_REG | smb5_usb_main_set_prop (raw/donor/qcom/qpnp-smb5.c:1134; mask=constant evaluated) | smb5_usb_main_set_prop |
| 0x1072 | CHARGE_INHIBIT_THRESHOLD_MASK | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2308; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2313; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2318; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2323; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x107d | CHARGE_RCHG_SOC_THRESHOLD_CFG_REG | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2383; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x107e | CHGR_ADC_RECHARGE_THRESHOLD_MSB_REG | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2354; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x107f | CHGR_ADC_RECHARGE_THRESHOLD_LSB_REG | None in bounded source; external ownership not excluded |  |
| 0x1090 | JEITA_EN_HOT_SL_FCV_BIT | smblib_disable_hw_jeita (raw/donor/qcom/smb5-lib.c:2075; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_disable_hw_jeita |
| 0x1090 | JEITA_EN_COLD_SL_FCV_BIT | smblib_disable_hw_jeita (raw/donor/qcom/smb5-lib.c:2075; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_disable_hw_jeita |
| 0x1090 | JEITA_EN_HOT_SL_CCC_BIT | smblib_disable_hw_jeita (raw/donor/qcom/smb5-lib.c:2075; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_disable_hw_jeita |
| 0x1090 | JEITA_EN_COLD_SL_CCC_BIT | smblib_disable_hw_jeita (raw/donor/qcom/smb5-lib.c:2075; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_disable_hw_jeita |
| 0x1092 | JEITA_CCCOMP_CFG_HOT_REG | None in bounded source; external ownership not excluded |  |
| 0x1093 | JEITA_CCCOMP_CFG_COLD_REG | None in bounded source; external ownership not excluded |  |
| 0x10c0 | CHGR_ITERM_USE_ANALOG_BIT | None in bounded source; external ownership not excluded |  |
| 0x1106 | ICL_MAX_STATUS_REG | None in bounded source; external ownership not excluded |  |
| 0x1107 | ICL_STATUS_REG | None in bounded source; external ownership not excluded |  |
| 0x1108 | AICL_ICL_STATUS_REG | None in bounded source; external ownership not excluded |  |
| 0x110a | SOFT_ILIMIT_BIT | None in bounded source; external ownership not excluded |  |
| 0x110a | AICL_DONE_BIT | None in bounded source; external ownership not excluded |  |
| 0x110b | USBIN_SUSPEND_STS_BIT | None in bounded source; external ownership not excluded |  |
| 0x110b | USE_USBIN_BIT | None in bounded source; external ownership not excluded |  |
| 0x110b | USE_DCIN_BIT | None in bounded source; external ownership not excluded |  |
| 0x110b | POWER_PATH_MASK | None in bounded source; external ownership not excluded |  |
| 0x110b | VALID_INPUT_POWER_SOURCE_STS_BIT | None in bounded source; external ownership not excluded |  |
| 0x1140 | OTG_EN_BIT | smblib_vbus_regulator_enable (raw/donor/qcom/smb5-lib.c:1465; mask=constant evaluated); smblib_vbus_regulator_disable (raw/donor/qcom/smb5-lib.c:1486; mask=constant evaluated) | smblib_vbus_regulator_disable, smblib_vbus_regulator_enable |
| 0x1150 | DCDC_FSW_SEL_REG | smblib_set_opt_switcher_freq (raw/donor/qcom/smb5-lib.c:481; mask=constant evaluated); smblib_set_prop_boost_current (raw/donor/qcom/smb5-lib.c:2613; mask=constant evaluated); smblib_uusb_otg_work (raw/donor/qcom/smb5-lib.c:4227; mask=constant evaluated) | smb5_determine_initial_status, smb5_probe, smb5_usb_set_prop, smblib_hvdcp_adaptive_voltage_change, smblib_set_opt_switcher_freq, smblib_set_prop_boost_current, smblib_set_prop_pd_voltage_max, smblib_set_prop_pd_voltage_min, smblib_set_usb_pd_allowed_voltage, smblib_usb_plugin_locked, smblib_uusb_otg_work, usb_plugin_irq_handler, usb_source_change_irq_handler |
| 0x1152 | DCDC_OTG_CURRENT_LIMIT_CFG_REG | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2167; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1153 | OTG_EN_SRC_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2239; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1240 | SHIP_MODE_EN_BIT | smblib_set_prop_ship_mode (raw/donor/qcom/smb5-lib.c:2751; mask=constant evaluated) | smb5_batt_set_prop, smblib_set_prop_ship_mode |
| 0x1282 | IBATT_CHANNEL_EN_BIT | smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:620; mask=constant evaluated); smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:636; mask=constant evaluated) | smb5_get_adc_data, smb5_usb_get_prop |
| 0x1282 | CONN_THM_CHANNEL_EN_BIT | smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:620; mask=constant evaluated); smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:636; mask=constant evaluated); smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1947; mask=constant evaluated) | smb5_configure_mitigation, smb5_get_adc_data, smb5_init_hw, smb5_probe, smb5_usb_get_prop |
| 0x1282 | DIE_TEMP_CHANNEL_EN_BIT | smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:620; mask=constant evaluated); smb5_get_adc_data (raw/donor/qcom/qpnp-smb5.c:636; mask=constant evaluated); smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1947; mask=constant evaluated) | smb5_configure_mitigation, smb5_get_adc_data, smb5_init_hw, smb5_probe, smb5_usb_get_prop |
| 0x1286 | INTERNAL_PULL_UP_CONN_THM_MASK | smb5_configure_internal_pull (raw/donor/qcom/qpnp-smb5.c:384; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_internal_pull, smb5_init_hw, smb5_probe |
| 0x1307 | APSD_STATUS_7_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | HVDCP_CHECK_TIMEOUT_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | SLOW_PLUGIN_TIMEOUT_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | ENUMERATION_DONE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | VADP_CHANGE_DONE_AFTER_AUTH_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | QC_AUTH_DONE_STATUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | QC_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1307 | APSD_DTC_STATUS_DONE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | APSD_RESULT_STATUS_7_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | APSD_RESULT_STATUS_MASK | None in bounded source; external ownership not excluded |  |
| 0x1308 | QC_3P0_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | QC_2P0_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | FLOAT_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | DCP_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | CDP_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | OCP_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1308 | SDP_CHARGER_BIT | None in bounded source; external ownership not excluded |  |
| 0x1309 | QC_12V_BIT | None in bounded source; external ownership not excluded |  |
| 0x1309 | QC_9V_BIT | None in bounded source; external ownership not excluded |  |
| 0x1309 | QC_5V_BIT | None in bounded source; external ownership not excluded |  |
| 0x1309 | QC_2P0_STATUS_MASK | None in bounded source; external ownership not excluded |  |
| 0x1340 | USBIN_SUSPEND_BIT | smblib_set_usb_suspend (raw/donor/qcom/smb5-lib.c:548; mask=constant evaluated) | smb5_usb_main_set_prop, smblib_set_icl_current, smblib_set_usb_suspend |
| 0x1341 | APSD_RERUN_BIT | smblib_rerun_apsd (raw/donor/qcom/smb5-lib.c:771; mask=constant evaluated) | smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_usb_set_prop, smblib_rerun_apsd, smblib_rerun_apsd_if_required, smblib_set_prop_pd_active, typec_attach_detach_irq_handler, typec_src_insertion, usb_source_change_irq_handler |
| 0x1343 | FORCE_12V_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dp_dm, smblib_force_vbus_voltage |
| 0x1343 | FORCE_9V_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dp_dm, smblib_force_vbus_voltage |
| 0x1343 | FORCE_5V_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dp_dm, smblib_force_vbus_voltage |
| 0x1343 | IDLE_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dp_dm, smblib_force_vbus_voltage |
| 0x1343 | SINGLE_DECREMENT_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_dm_pulse (raw/donor/qcom/smb5-lib.c:1969; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dm_pulse, smblib_dp_dm, smblib_force_vbus_voltage |
| 0x1343 | SINGLE_INCREMENT_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3316; mask=constant evaluated); smblib_dp_pulse (raw/donor/qcom/smb5-lib.c:1955; mask=constant evaluated); smblib_force_vbus_voltage (raw/donor/qcom/smb5-lib.c:1982; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_shutdown, smb5_usb_main_set_prop, smblib_dp_dm, smblib_dp_pulse, smblib_force_vbus_voltage |
| 0x1360 | USBIN_ADAPTER_ALLOW_CFG_REG | smblib_set_adapter_allowance (raw/donor/qcom/smb5-lib.c:599; mask=constant evaluated) | smb5_determine_initial_status, smb5_probe, smb5_usb_set_prop, smblib_micro_usb_plugin, smblib_set_adapter_allowance, smblib_set_prop_pd_voltage_max, smblib_set_prop_pd_voltage_min, smblib_set_usb_pd_allowed_voltage, smblib_usb_plugin_locked, smblib_uusb_removal, typec_attach_detach_irq_handler, typec_src_removal, usb_plugin_irq_handler |
| 0x1362 | HVDCP_AUTH_ALG_EN_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2068; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2086; mask=constant evaluated); smblib_configure_hvdcp_apsd (raw/donor/qcom/smb5-lib.c:716; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_usb_set_prop, smblib_configure_hvdcp_apsd, smblib_set_prop_pd_active, typec_attach_detach_irq_handler, typec_src_insertion, typec_src_removal |
| 0x1362 | HVDCP_AUTONOMOUS_MODE_EN_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2068; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2086; mask=constant evaluated); smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3314; mask=constant evaluated); smblib_configure_hvdcp_apsd (raw/donor/qcom/smb5-lib.c:716; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_shutdown, smb5_usb_set_prop, smblib_configure_hvdcp_apsd, smblib_set_prop_pd_active, typec_attach_detach_irq_handler, typec_src_insertion, typec_src_removal |
| 0x1362 | BC1P2_SRC_DETECT_BIT | smb5_remove (raw/donor/qcom/qpnp-smb5.c:3291; mask=constant evaluated); smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3319; mask=constant evaluated); smblib_configure_hvdcp_apsd (raw/donor/qcom/smb5-lib.c:716; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_remove, smb5_shutdown, smb5_usb_set_prop, smblib_configure_hvdcp_apsd, smblib_set_prop_pd_active, typec_attach_detach_irq_handler, typec_src_insertion, typec_src_removal |
| 0x1362 | HVDCP_EN_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2086; mask=constant evaluated); smblib_configure_hvdcp_apsd (raw/donor/qcom/smb5-lib.c:716; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_usb_set_prop, smblib_configure_hvdcp_apsd, smblib_set_prop_pd_active, typec_attach_detach_irq_handler, typec_src_insertion, typec_src_removal |
| 0x1363 | FLOAT_OPTIONS_MASK | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2273; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2277; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2281; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2285; mask=constant evaluated); smblib_uusb_removal (raw/donor/qcom/smb5-lib.c:919; mask=constant evaluated); set_sdp_current (raw/donor/qcom/smb5-lib.c:1029; mask=constant evaluated); typec_src_removal (raw/donor/qcom/smb5-lib.c:3795; mask=constant evaluated) | set_sdp_current, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_usb_main_set_prop, smb5_usb_set_prop, smblib_handle_usb_current, smblib_micro_usb_plugin, smblib_set_icl_current, smblib_set_prop_sdp_current_max, smblib_usb_plugin_locked, smblib_uusb_removal, typec_attach_detach_irq_handler, typec_src_removal, usb_plugin_irq_handler |
| 0x1363 | FLOAT_DIS_CHGING_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2273; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2277; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2281; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2285; mask=constant evaluated); smblib_uusb_removal (raw/donor/qcom/smb5-lib.c:919; mask=constant evaluated); typec_src_removal (raw/donor/qcom/smb5-lib.c:3795; mask=constant evaluated) | smb5_determine_initial_status, smb5_init_hw, smb5_probe, smblib_micro_usb_plugin, smblib_usb_plugin_locked, smblib_uusb_removal, typec_attach_detach_irq_handler, typec_src_removal, usb_plugin_irq_handler |
| 0x1363 | SUSPEND_FLOAT_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2273; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2277; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2281; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2285; mask=constant evaluated); smblib_uusb_removal (raw/donor/qcom/smb5-lib.c:919; mask=constant evaluated); typec_src_removal (raw/donor/qcom/smb5-lib.c:3795; mask=constant evaluated) | smb5_determine_initial_status, smb5_init_hw, smb5_probe, smblib_micro_usb_plugin, smblib_usb_plugin_locked, smblib_uusb_removal, typec_attach_detach_irq_handler, typec_src_removal, usb_plugin_irq_handler |
| 0x1363 | FORCE_FLOAT_SDP_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2273; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2277; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2281; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2285; mask=constant evaluated); smblib_uusb_removal (raw/donor/qcom/smb5-lib.c:919; mask=constant evaluated); set_sdp_current (raw/donor/qcom/smb5-lib.c:1029; mask=constant evaluated); typec_src_removal (raw/donor/qcom/smb5-lib.c:3795; mask=constant evaluated) | set_sdp_current, smb5_determine_initial_status, smb5_init_hw, smb5_probe, smb5_usb_main_set_prop, smb5_usb_set_prop, smblib_handle_usb_current, smblib_micro_usb_plugin, smblib_set_icl_current, smblib_set_prop_sdp_current_max, smblib_usb_plugin_locked, smblib_uusb_removal, typec_attach_detach_irq_handler, typec_src_removal, usb_plugin_irq_handler |
| 0x1365 | ICL_OVERRIDE_AFTER_APSD_BIT | smblib_icl_override (raw/donor/qcom/smb5-lib.c:169; mask=constant evaluated) | smb5_init_hw, smb5_probe, smb5_usb_main_set_prop, smblib_icl_override, smblib_set_icl_current |
| 0x1366 | CFG_USB3P0_SEL_BIT | set_sdp_current (raw/donor/qcom/smb5-lib.c:1038; mask=constant evaluated) | set_sdp_current, smb5_usb_main_set_prop, smb5_usb_set_prop, smblib_handle_usb_current, smblib_set_icl_current, smblib_set_prop_sdp_current_max |
| 0x1366 | USB51_MODE_BIT | set_sdp_current (raw/donor/qcom/smb5-lib.c:1038; mask=constant evaluated) | set_sdp_current, smb5_usb_main_set_prop, smb5_usb_set_prop, smblib_handle_usb_current, smblib_set_icl_current, smblib_set_prop_sdp_current_max |
| 0x1366 | USBIN_MODE_CHG_BIT | smblib_set_icl_current (raw/donor/qcom/smb5-lib.c:1127; mask=constant evaluated) | smb5_usb_main_set_prop, smblib_set_icl_current |
| 0x1370 | USBIN_CURRENT_LIMIT_CFG_REG | smblib_set_icl_current (raw/donor/qcom/smb5-lib.c:1099; mask=constant evaluated) | smb5_usb_main_set_prop, smblib_set_icl_current |
| 0x1380 | USBIN_AICL_ADC_EN_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2205; mask=constant evaluated); smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2213; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1381 | USBIN_5V_AICL_THRESHOLD_REG | usbin_uv_irq_handler (raw/donor/qcom/smb5-lib.c:3041; mask=constant evaluated); smblib_usb_plugin_locked (raw/donor/qcom/smb5-lib.c:3323; mask=constant evaluated) | smb5_determine_initial_status, smb5_probe, smblib_usb_plugin_locked, usb_plugin_irq_handler, usbin_uv_irq_handler |
| 0x1384 | USBIN_CONT_AICL_THRESHOLD_REG | usbin_uv_irq_handler (raw/donor/qcom/smb5-lib.c:3049; mask=constant evaluated); smblib_usb_plugin_locked (raw/donor/qcom/smb5-lib.c:3326; mask=constant evaluated) | smb5_determine_initial_status, smb5_probe, smblib_usb_plugin_locked, usb_plugin_irq_handler, usbin_uv_irq_handler |
| 0x1440 | DCIN_SUSPEND_BIT | smblib_set_dc_suspend (raw/donor/qcom/smb5-lib.c:568; mask=constant evaluated) | smblib_dc_suspend_vote_callback, smblib_set_dc_suspend |
| 0x1506 | DETECTED_SRC_TYPE_MASK | None in bounded source; external ownership not excluded |  |
| 0x1506 | SNK_RP_STD_BIT | None in bounded source; external ownership not excluded |  |
| 0x1506 | SNK_RP_1P5_BIT | None in bounded source; external ownership not excluded |  |
| 0x1506 | SNK_RP_3P0_BIT | None in bounded source; external ownership not excluded |  |
| 0x1506 | SNK_RP_SHORT_BIT | None in bounded source; external ownership not excluded |  |
| 0x1508 | DETECTED_SNK_TYPE_MASK | None in bounded source; external ownership not excluded |  |
| 0x1508 | SRC_DEBUG_ACCESS_BIT | None in bounded source; external ownership not excluded |  |
| 0x1508 | SRC_RD_OPEN_BIT | None in bounded source; external ownership not excluded |  |
| 0x1508 | SRC_RD_RA_VCONN_BIT | None in bounded source; external ownership not excluded |  |
| 0x1508 | SRC_RA_OPEN_BIT | None in bounded source; external ownership not excluded |  |
| 0x1508 | AUDIO_ACCESS_RA_RA_BIT | None in bounded source; external ownership not excluded |  |
| 0x1509 | TYPEC_ATTACH_DETACH_STATE_BIT | None in bounded source; external ownership not excluded |  |
| 0x150b | TYPEC_WATER_DETECTION_STATUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x150b | SNK_SRC_MODE_BIT | None in bounded source; external ownership not excluded |  |
| 0x150b | TYPEC_VBUS_ERROR_STATUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x150b | CC_ORIENTATION_BIT | None in bounded source; external ownership not excluded |  |
| 0x150b | CC_ATTACHED_BIT | None in bounded source; external ownership not excluded |  |
| 0x150d | TYPEC_LEGACY_CABLE_STATUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x150d | TYPEC_NONCOMP_LEGACY_CABLE_STATUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_GROUND_NOVBUS_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_GROUND_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_FMB1_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_FLOAT1_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_FMB2_BIT | None in bounded source; external ownership not excluded |  |
| 0x150f | U_USB_FLOAT2_BIT | None in bounded source; external ownership not excluded |  |
| 0x1544 | TYPEC_POWER_ROLE_CMD_MASK | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3310; mask=constant evaluated); smblib_set_prop_typec_power_role (raw/donor/qcom/smb5-lib.c:2653; mask=constant evaluated); smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4174; mask=constant evaluated) | smb5_post_init, smb5_probe, smb5_shutdown, smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress, smblib_set_prop_typec_power_role |
| 0x1544 | EN_TRY_SNK_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1838; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x1544 | EN_SRC_ONLY_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3310; mask=constant evaluated); smblib_set_prop_typec_power_role (raw/donor/qcom/smb5-lib.c:2653; mask=constant evaluated); smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4174; mask=constant evaluated) | smb5_post_init, smb5_probe, smb5_shutdown, smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress, smblib_set_prop_typec_power_role |
| 0x1544 | EN_SNK_ONLY_BIT | smb5_shutdown (raw/donor/qcom/qpnp-smb5.c:3310; mask=constant evaluated); smblib_set_prop_typec_power_role (raw/donor/qcom/smb5-lib.c:2653; mask=constant evaluated); smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4174; mask=constant evaluated) | smb5_post_init, smb5_probe, smb5_shutdown, smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress, smblib_set_prop_typec_power_role |
| 0x1544 | TYPEC_DISABLE_CMD_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1804; mask=constant evaluated); smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1814; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x1546 | VCONN_EN_ORIENTATION_BIT | smblib_vconn_regulator_enable (raw/donor/qcom/smb5-lib.c:1392; mask=constant evaluated) | smblib_vconn_regulator_enable |
| 0x1546 | VCONN_EN_VALUE_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1849; mask=constant evaluated); smblib_vconn_regulator_enable (raw/donor/qcom/smb5-lib.c:1392; mask=constant evaluated); smblib_vconn_regulator_disable (raw/donor/qcom/smb5-lib.c:1410; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_vconn_regulator_disable, smblib_vconn_regulator_enable |
| 0x1546 | VCONN_EN_SRC_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1849; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x1548 | TYPEC_CCOUT_BUFFER_EN_BIT | smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4156; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress |
| 0x1548 | TYPEC_CCOUT_VALUE_BIT | smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4156; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress |
| 0x1548 | TYPEC_CCOUT_SRC_BIT | smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4156; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4166; mask=constant evaluated) | smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress |
| 0x1550 | BYPASS_VSAFE0V_DURING_ROLE_SWAP_BIT | smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4141; mask=constant evaluated) | smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress |
| 0x1550 | EXIT_SNK_BASED_ON_CC_BIT | smblib_set_prop_pd_in_hard_reset (raw/donor/qcom/smb5-lib.c:2769; mask=constant evaluated) | smb5_usb_set_prop, smblib_set_prop_pd_in_hard_reset |
| 0x155e | TYPEC_LEGACY_CABLE_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_NONCOMPLIANT_LEGACY_CABLE_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_TRYSOURCE_DETECT_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_TRYSINK_DETECT_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_CCOUT_DETACH_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_CCOUT_ATTACH_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_VBUS_DEASSERT_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x155e | TYPEC_VBUS_ASSERT_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1829; mask=constant evaluated) | smb5_configure_typec, smb5_init_hw, smb5_probe |
| 0x1560 | TYPEC_SRC_BATT_HPWR_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | MICRO_USB_STATE_CHANGE_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1875; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_micro_usb, smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | TYPEC_STATE_MACHINE_CHANGE_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | TYPEC_DEBUG_ACCESS_DETECT_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | TYPEC_WATER_DETECTION_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1887; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_micro_usb, smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | TYPEC_VBUS_ERROR_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1560 | TYPEC_DEBOUNCE_DONE_INT_EN_BIT | smb5_configure_typec (raw/donor/qcom/qpnp-smb5.c:1861; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1235; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1265; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_typec, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1562 | REDUCE_TCCDEBOUNCE_TO_2MS_BIT | smblib_set_prop_pr_swap_in_progress (raw/donor/qcom/smb5-lib.c:4135; mask=constant evaluated) | smb5_usb_set_prop, smblib_set_prop_pr_swap_in_progress |
| 0x1570 | EN_MICRO_USB_FACTORY_MODE_BIT | smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1897; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1226; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1285; mask=constant evaluated); smblib_moisture_protection_work (raw/donor/qcom/smb5-lib.c:4317; mask=constant evaluated) | smb5_configure_micro_usb, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1570 | EN_MICRO_USB_MODE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1572 | EN_MICRO_USB_WATER_PROTECTION_BIT | smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1907; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1245; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1277; mask=constant evaluated); smblib_moisture_protection_work (raw/donor/qcom/smb5-lib.c:4310; mask=constant evaluated) | smb5_configure_micro_usb, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1572 | MICRO_USB_DETECTION_ON_TIME_CFG_MASK | smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1907; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1245; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1277; mask=constant evaluated); smblib_moisture_protection_work (raw/donor/qcom/smb5-lib.c:4310; mask=constant evaluated) | smb5_configure_micro_usb, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1572 | MICRO_USB_DETECTION_PERIOD_CFG_MASK | smb5_configure_micro_usb (raw/donor/qcom/qpnp-smb5.c:1907; mask=constant evaluated); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1245; mask=UNKNOWN dynamic mask; conservatively include all fields); smblib_set_moisture_protection (raw/donor/qcom/smb5-lib.c:1277; mask=constant evaluated); smblib_moisture_protection_work (raw/donor/qcom/smb5-lib.c:4310; mask=constant evaluated) | smb5_configure_micro_usb, smb5_init_hw, smb5_probe, smblib_moisture_protection_work, smblib_set_moisture_protection |
| 0x1573 | MICRO_USB_MODE_ONLY_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | THERM_REG_ACTIVE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | TLIM_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | TEMP_RANGE_MASK | None in bounded source; external ownership not excluded |  |
| 0x1606 | ALERT_LEVEL_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | TEMP_ABOVE_RANGE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | TEMP_WITHIN_RANGE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | TEMP_BELOW_RANGE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1606 | THERMREG_DISABLED_BIT | None in bounded source; external ownership not excluded |  |
| 0x1607 | DIE_TEMP_SHDN_BIT | None in bounded source; external ownership not excluded |  |
| 0x1607 | DIE_TEMP_RST_BIT | None in bounded source; external ownership not excluded |  |
| 0x1607 | DIE_TEMP_UB_BIT | None in bounded source; external ownership not excluded |  |
| 0x1607 | DIE_TEMP_LB_BIT | None in bounded source; external ownership not excluded |  |
| 0x1643 | BARK_BITE_WDOG_PET_BIT | wdog_bark_irq_handler (raw/donor/qcom/smb5-lib.c:4060; mask=constant evaluated) | smb5_determine_initial_status, smb5_probe, wdog_bark_irq_handler |
| 0x1644 | RESTART_AICL_BIT | smblib_run_aicl (raw/donor/qcom/smb5-lib.c:1943; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_usb_main_set_prop, smblib_run_aicl, smblib_set_icl_current, usbin_uv_irq_handler |
| 0x1644 | RERUN_AICL_BIT | smblib_run_aicl (raw/donor/qcom/smb5-lib.c:1943; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_usb_main_set_prop, smblib_run_aicl, smblib_set_icl_current, usbin_uv_irq_handler |
| 0x1648 | SMB_EN_OVERRIDE_VALUE_BIT | None in bounded source; external ownership not excluded |  |
| 0x1648 | SMB_EN_OVERRIDE_BIT | smblib_stat_sw_override_cfg (raw/donor/qcom/smb5-lib.c:183; mask=constant evaluated) | pl_update_work, smb5_probe, smblib_init, smblib_stat_sw_override_cfg |
| 0x1648 | EN_STAT_CMD_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2147; mask=constant evaluated) | smb5_init_hw, smb5_probe |
| 0x1648 | EN_CP_FPF_CMD_BIT | None in bounded source; external ownership not excluded |  |
| 0x1648 | EN_CP_CMD_BIT | None in bounded source; external ownership not excluded |  |
| 0x1651 | WATCHDOG_TRIGGER_AFP_EN_BIT | smblib_configure_wdog (raw/donor/qcom/smb5-lib.c:2094; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_configure_wdog |
| 0x1651 | BARK_WDOG_INT_EN_BIT | smblib_configure_wdog (raw/donor/qcom/smb5-lib.c:2094; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_configure_wdog |
| 0x1651 | WDOG_TIMER_EN_ON_PLUGIN_BIT | smblib_configure_wdog (raw/donor/qcom/smb5-lib.c:2094; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_batt_set_prop, smb5_init_hw, smb5_probe, smblib_configure_wdog |
| 0x1653 | BITE_WDOG_DISABLE_CHARGING_CFG_BIT | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2253; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_init_hw, smb5_probe |
| 0x1653 | BARK_WDOG_TIMEOUT_MASK | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2253; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_init_hw, smb5_probe |
| 0x1653 | BITE_WDOG_TIMEOUT_MASK | smb5_init_hw (raw/donor/qcom/qpnp-smb5.c:2253; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_SW_ICL_ADJUST_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | DIE_ADC_SEL_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_SMB_ADC_SRC_EN_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_CONNECTOR_ADC_SRC_EN_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | SKIN_ADC_CFG_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_SKIN_ADC_SRC_EN_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_DIE_ADC_SRC_EN_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1670 | THERMREG_DIE_CMP_SRC_EN_BIT | smb5_configure_mitigation (raw/donor/qcom/qpnp-smb5.c:1937; mask=UNKNOWN dynamic mask; conservatively include all fields) | smb5_configure_mitigation, smb5_init_hw, smb5_probe |
| 0x1690 | SMB_EN_SEL_BIT | None in bounded source; external ownership not excluded |  |
| 0x1690 | CP_EN_POLARITY_CFG_BIT | None in bounded source; external ownership not excluded |  |
| 0x1690 | STAT_POLARITY_CFG_BIT | None in bounded source; external ownership not excluded |  |
| 0x1690 | STAT_FUNCTION_CFG_BIT | None in bounded source; external ownership not excluded |  |
| 0x1690 | STAT_IRQ_PULSING_EN_BIT | None in bounded source; external ownership not excluded |  |
