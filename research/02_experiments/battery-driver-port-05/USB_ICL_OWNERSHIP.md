# USB ICL: not closed

Protected numeric field 0x1370 has one parameter-dispatch site. Final programmer also writes mode 0x1366, override 0x1365, suspend 0x1340 and reruns AICL 0x1644. Numeric code<=40 would enforce 2 A only if the proved active mode actually follows that register; current donor provides neither a board-specific final clamp nor the required mode proof.

| Source | Can raise effective ICL / exceed 2 A? | Bypass clamp or direct hardware? | Old value/restoration |
| --- | --- | --- | --- |
| DT usb-icl 2 A | Sets policy; a removed smaller vote can raise the election | Not immutable board guard; parse does not replace hw_max | Removal/unplug can expose HW_LIMIT |
| hw_max default 3 A | YES,3 A when it wins | Vote ->property ->encoder; direct main setter bypasses minimum | Persists after DT parse; not written before parse |
| SDP/USB enumeration | 100/150/500/900mA; cannot itself exceed 2 A | Mode bits, not numeric setter; USB PHY property changes policy | Prior numeric byte retained in SDP |
| CDP / DCP / float | CDP1.5 A; selected DCP2A; float 100 mA/USB detection | SW_ICL_MAX/DCP/USB_PSY votes; no immutable final bound | Removal/re-election changes winning vote |
| Type-C / QC / PD | Shared source has 3 A high-current / external PD requests | Modes and direct properties; stock PMI632 micro USB/disabled HVDCP limits applicability | Cannot use stock disabling alone to prove every entry point |
| AICL / weak / boost-back / OV | Settled/threshold/restart affect policy; removal can raise | Raw threshold, options, commands and smaller votes | Plug restores saved AICL thresholds; read error may retain state |
| thermal / JEITA / moisture / OTG / user disable | Restrictions reduce; removal can increase | Vote; accepted thermal latch required in future guard | Zero USB vote suspends; resume removes restrictions |
| main CURRENT_MAX or debug force | YES3 A; encoder max 3 A | Main property bypasses USB minimum; force bypasses election | INT_MAX changes mode without rewriting number |
| pogo / THUB | POGO1.5 A; THUB2A intended | Shares logical USB_ICL/mode, GPIO routing external owner | Insertion/removal/APSD recompute; concurrent physical budget UNKNOWN |
| parallel split | YES aggregate unclosed; percent unvalidated | Main and peer direct property writes | No-vote split falls back to HW_CURRENT_MAX; partially applied pair retained |
| vote removal / INT_MAX | NULL ->INT_MAX; can preserve byte 3 A and unsuspend | Skips parameter clamp entirely | No readback or rollback; final setter error discarded |


Exact chain and stale default disposition are preserved from Phase 04 rather than redoing its analysis. A guarded port must replace the stale default with a conservative value, make board ceilings immutable, reject/explicitly resolve sentinels before any mode change, bound aggregate allocation, and serialize all numeric/mode/unsuspend commands through readback. None is integrated.

Full vote-source inventory (enable=false/value 0 represents abstention, not 0 A unless enabled):

| Source | Policy function | Vote client / enable / value |
| --- | --- | --- |
| raw/donor/qcom/qpnp-smb5.c:894 | smb5_usb_set_prop | CTM_VOTER / val->intval >= 0 / val->intval |
| raw/donor/qcom/qpnp-smb5.c:1161 | smb5_usb_main_set_prop | SW_ICL_MAX_VOTER / true / SDP_100_MA |
| raw/donor/qcom/qpnp-smb5.c:1624 | smb5_batt_set_prop | USER_VOTER / !(bool)val->intval / 0 |
| raw/donor/qcom/qpnp-smb5.c:2181 | smb5_init_hw | DEFAULT_VOTER / chip->dt.no_battery / 0 |
| raw/donor/qcom/qpnp-smb5.c:2197 | smb5_init_hw | HW_LIMIT_VOTER / chg->hw_max_icl_ua > 0 / chg->hw_max_icl_ua |
| raw/donor/qcom/smb5-lib.c:885 | smblib_uusb_removal | BOOST_BACK_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:886 | smblib_uusb_removal | WEAK_CHARGER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:896 | smblib_uusb_removal | SW_ICL_MAX_VOTER / true / is_flash_active(chg) ? SDP_CURRENT_UA : SDP_100_MA |
| raw/donor/qcom/smb5-lib.c:898 | smblib_uusb_removal | SW_QC3_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:926 | smblib_uusb_removal | USB_PSY_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:931 | smblib_uusb_removal | DCP_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:949 | smblib_suspend_on_debug_battery | DEBUG_BOARD_VOTER / val.intval / 0 |
| raw/donor/qcom/smb5-lib.c:1259 | smblib_set_moisture_protection | MOISTURE_VOTER / true / 0 |
| raw/donor/qcom/smb5-lib.c:1262 | smblib_set_moisture_protection | MOISTURE_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:1826 | smblib_set_prop_input_suspend | USER_VOTER / (bool)val->intval / 0 |
| raw/donor/qcom/smb5-lib.c:2035 | smblib_dp_dm | SW_QC3_VOTER / true / target_icl_ua - 100000 |
| raw/donor/qcom/smb5-lib.c:2498 | smblib_set_prop_pd_current_max | PD_VOTER / true / val->intval |
| raw/donor/qcom/smb5-lib.c:2537 | smblib_handle_usb_current | SW_ICL_MAX_VOTER / true / rp_ua |
| raw/donor/qcom/smb5-lib.c:2542 | smblib_handle_usb_current | SW_ICL_MAX_VOTER / true / DCP_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:2554 | smblib_handle_usb_current | USB_PSY_VOTER / true / usb_current |
| raw/donor/qcom/smb5-lib.c:2558 | smblib_handle_usb_current | SW_ICL_MAX_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:2572 | smblib_handle_usb_current | USB_PSY_VOTER / true / usb_current |
| raw/donor/qcom/smb5-lib.c:2579 | smblib_handle_usb_current | SW_ICL_MAX_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:2599 | smblib_set_prop_sdp_current_max | PD_SUSPEND_SUPPORTED_VOTER / true / val->intval |
| raw/donor/qcom/smb5-lib.c:2602 | smblib_set_prop_sdp_current_max | PD_SUSPEND_SUPPORTED_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:2719 | smblib_set_prop_pd_active | PD_VOTER / true / USBIN_500MA |
| raw/donor/qcom/smb5-lib.c:2720 | smblib_set_prop_pd_active | SW_ICL_MAX_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:2722 | smblib_set_prop_pd_active | SW_ICL_MAX_VOTER / true / SDP_100_MA |
| raw/donor/qcom/smb5-lib.c:2723 | smblib_set_prop_pd_active | PD_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3029 | usbin_uv_irq_handler | AICL_THRESHOLD_VOTER / true / 0 |
| raw/donor/qcom/smb5-lib.c:3065 | usbin_uv_irq_handler | AICL_THRESHOLD_VOTER / true / USBIN_100MA |
| raw/donor/qcom/smb5-lib.c:3070 | usbin_uv_irq_handler | AICL_THRESHOLD_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3176 | smblib_usb_plugin_hard_reset_locked | BOOST_BACK_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3178 | smblib_usb_plugin_hard_reset_locked | WEAK_CHARGER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3231 | smblib_arb_monitor_work | USER_VOTER / true / 0 |
| raw/donor/qcom/smb5-lib.c:3246 | smblib_arb_monitor_work | USER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3310 | smblib_usb_plugin_locked | BOOST_BACK_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3312 | smblib_usb_plugin_locked | WEAK_CHARGER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3340 | smblib_usb_plugin_locked | AICL_THRESHOLD_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3481 | smblib_handle_hvdcp_check_timeout | SW_ICL_MAX_VOTER / true / HVDCP_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3485 | smblib_handle_hvdcp_check_timeout | DCP_VOTER / chg->dcp_icl_ua != -EINVAL / chg->dcp_icl_ua |
| raw/donor/qcom/smb5-lib.c:3524 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / rp_ua |
| raw/donor/qcom/smb5-lib.c:3538 | update_sw_icl_max | USB_PSY_VOTER / true / is_flash_active(chg) ? 					SDP_CURRENT_UA : SDP_100_MA |
| raw/donor/qcom/smb5-lib.c:3542 | update_sw_icl_max | SW_ICL_MAX_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3545 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / CDP_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3549 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / DCP_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3557 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / SDP_100_MA |
| raw/donor/qcom/smb5-lib.c:3563 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / POGO_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3569 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / THUB_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3577 | update_sw_icl_max | SW_ICL_MAX_VOTER / true / SDP_CURRENT_UA |
| raw/donor/qcom/smb5-lib.c:3684 | typec_sink_insertion | OTG_VOTER / true / 0 |
| raw/donor/qcom/smb5-lib.c:3727 | typec_sink_removal | OTG_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3754 | typec_src_removal | BOOST_BACK_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3755 | typec_src_removal | WEAK_CHARGER_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3763 | typec_src_removal | SW_ICL_MAX_VOTER / true / is_flash_active(chg) ? SDP_CURRENT_UA : SDP_100_MA |
| raw/donor/qcom/smb5-lib.c:3765 | typec_src_removal | PD_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3766 | typec_src_removal | USB_PSY_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3767 | typec_src_removal | DCP_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3768 | typec_src_removal | PL_USBIN_USBIN_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3769 | typec_src_removal | SW_QC3_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3770 | typec_src_removal | OTG_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3771 | typec_src_removal | CTM_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:3988 | smblib_bb_removal_work | BOOST_BACK_VOTER / false / 0 |
| raw/donor/qcom/smb5-lib.c:4027 | switcher_power_ok_irq_handler | WEAK_CHARGER_VOTER / true / *chg->weak_chg_icl_ua |
| raw/donor/qcom/smb5-lib.c:4037 | switcher_power_ok_irq_handler | BOOST_BACK_VOTER / true / 0 |
| raw/donor/qcom/step-chg-jeita.c:522 | handle_jeita | JEITA_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:581 | handle_jeita | JEITA_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:593 | handle_jeita | JEITA_VOTER / true / 0 |
| raw/donor/qcom/step-chg-jeita.c:595 | handle_jeita | JEITA_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:684 | status_change_work | JEITA_VOTER / false / 0 |



Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
