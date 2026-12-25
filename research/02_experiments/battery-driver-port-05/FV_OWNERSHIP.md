# Float voltage: not closed

Primary 0x1070 descriptor 3.6..4.8V/10mV, one numeric dispatch. Board ceiling 4.4V is byte 80. Generic INT_MAX saturates to 4.8V/code 120; zero or negative direct parameter values saturate to 3.6V, which does not disable charging. Only validated board/profile data can be authoritative.

DT FV4.4V is installed as HW_LIMIT; profile/battery property values become BATT_PROFILE votes; software JEITA adds/removes FV limits; pl_fv_vote_callback forwards to main. No-vote/negative FV returns success without reprogramming, preserving older hardware. Direct main VOLTAGE_MAX and debug-force callbacks bypass the normal minimum. Battery profile switch/recovery, unplug JEITA removal and re-election can increase effective FV; none performs consolidated inhibit/readback/re-enable. No explicit SMB5 master PM resume transaction exists.

Recharge changesCHG_DISABLE/recharge config and termination/soft-JEITA can toggle enable; they do not inherently re-clamp FV. The soft-JEITA direct on write can expose previously programmed voltage independently of the disable election. Accepted thermal latch alone does not close FV enable policy.

Parallel forwarding adds 50 mV to the FV property. New precision: SMB1355 VOLTAGE_MAX maps to `param.ov` named battery over voltage (2.45..5V/10mV), not a regulated float voltage parameter. Thus 4.4V ->4.45 V is an OV-threshold request. It cannot prove either secondary FV>4.4V or secondary FV<=4.4V. Treat the separate OV guard and physical primary/secondary voltage coupling as unresolved; do not cap this property blindly to 4.4V without knowing its protection contract.

| Source | Policy function | Vote client / enable / value |
| --- | --- | --- |
| raw/donor/qcom/qpnp-smb5.c:1563 | smb5_batt_set_prop | BATT_PROFILE_VOTER / true / val->intval |
| raw/donor/qcom/qpnp-smb5.c:2187 | smb5_init_hw | HW_LIMIT_VOTER / chip->dt.batt_profile_fv_uv > 0 / chip->dt.batt_profile_fv_uv |
| raw/donor/qcom/qpnp-smb5.c:2192 | smb5_init_hw | BATT_PROFILE_VOTER / chg->batt_profile_fv_uv > 0 / chg->batt_profile_fv_uv |
| raw/donor/qcom/step-chg-jeita.c:520 | handle_jeita | JEITA_VOTER / false / 0 |
| raw/donor/qcom/step-chg-jeita.c:599 | handle_jeita | JEITA_VOTER / fv_uv ? true : false / fv_uv |



Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
