# Safety register and field map

215 source-defined field/register rows are listed, including all register groups in the captured SMB5 header (a conservative superset), dynamic JEITA spans, status/IRQ evidence and flash/OTG coupling. The source does not supply silicon reset defaults: **every reset/default is UNKNOWN**. The table records raw field ranges for bitfields; these are not electrical minimum/maximum ratings. Full-byte numeric encoding comes from the PMI632 descriptor, not from PM855B descriptors. Byte I/O alone does not prove all 8 bits are physically significant.

Primary board ceilings: USB code<=40 (2A), FCC code<=40 (2A), FV code<=80 (4.4V). Donor maxima are 60/60/120 (3 A/3 A/4.8V). FV code 0 represents 3.6V; zero physical FV is not an encodable shutdown command. Status limits use the same 50 mA descriptors but are read-only observations. Frequency uses a custom encoder, so its 600..1200kHz descriptor/400step is not a complete linear silicon map; continuous AICL uses `smblib_set/get_aicl_cont_threshold`, a piecewise mapping at 5.6V (see preserved source). No such custom encoder is assigned to USB/FCC/FV.

Charge disable is inverse of 0x1042 bit 0; it is not a separate numeric current setting. Input suspend is 0x1340 bit 0. CHGR_CFG2 inhibit bit controls voltage-threshold inhibit configuration; do not substitute it for a guaranteed emergency off command. Charger status 1 codes 0..7 are inhibit, trickle, precharge, full on, taper, terminate, pause, disable. Power-path suspend status 0x110b bit 6 can support an acknowledgement design, but physical stop latency and peer coverage remain UNKNOWN.

AICL commands 0x1644 bit 0 rerun / bit 1 restart; mode selection 0x1366 bit 0; override 0x1365 bit 4; SDP bits 0x1366[2:1] select 100/150/500/900mA in the source. APSD-result bits select SDP/OCP/CDP/DCP/FLOAT/QC; adapter-allow enum values 0,2,3,4,5,6,7,8,12 are in the header. HVDCP autonomous mode and BC1.2 detection can change the active policy independently of a numeric register. Watchdog init clears bite-disable-charging; pet is a restart command, not a limit verification. JEITA compensation is subtracted from FCC; enabling/disabling its engines changes effective current/voltage separately. MISC_SMB_EN bits transfer STAT/secondary control, requiring a separate board coupling contract.

| Address | Field / register | Mask | Shift | Encoding | Min | Max | Step | Special values | Reset/default | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0x1006 | BATTERY_CHARGER_STATUS_MASK | 0x07 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 7 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:36 |
| 0x1007 | CHARGER_ERROR_STATUS_BAT_OV_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:49 |
| 0x100b | ENABLE_TRICKLE_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:52 |
| 0x100b | ENABLE_PRE_CHARGING_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:53 |
| 0x100b | ENABLE_FULLON_MODE_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:54 |
| 0x100d | BAT_TEMP_STATUS_SOFT_LIMIT_MASK | 0x30 | 4 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:57 |
| 0x100d | BAT_TEMP_STATUS_HOT_SOFT_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:58 |
| 0x100d | BAT_TEMP_STATUS_COLD_SOFT_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:59 |
| 0x100d | BAT_TEMP_STATUS_TOO_HOT_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:60 |
| 0x100d | BAT_TEMP_STATUS_TOO_COLD_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:61 |
| 0x100d | BAT_TEMP_STATUS_TOO_HOT_AFP_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:62 |
| 0x100d | BAT_TEMP_STATUS_TOO_COLD_AFP_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:63 |
| 0x1042 | CHARGING_ENABLE_CMD_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:66 |
| 0x1051 | RECHG_MASK | 0x06 | 1 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:69 |
| 0x1051 | VBAT_BASED_RECHG_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:70 |
| 0x1051 | SOC_BASED_RECHG_BIT | 0x06 | 1 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:71 |
| 0x1051 | CHARGER_INHIBIT_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:72 |
| 0x1061 | CHGR_FAST_CHARGE_CURRENT_CFG_REG | 0xff (byte interface) | 0 | fcc: floor (value-min)/step | 0 | 3000000 | 50000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:74 |
| 0x1067 | CHGR_ADC_ITERM_UP_THD_MSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:76 |
| 0x1068 | CHGR_ADC_ITERM_UP_THD_LSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:77 |
| 0x1069 | CHGR_ADC_ITERM_LO_THD_MSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:78 |
| 0x106a | CHGR_ADC_ITERM_LO_THD_LSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:79 |
| 0x106b | NO_OF_SAMPLE_FOR_RCHG | 0x0c | 2 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:83 |
| 0x1070 | CHGR_FLOAT_VOLTAGE_CFG_REG | 0xff (byte interface) | 0 | fv: floor (value-min)/step | 3600000 | 4800000 | 10000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:85 |
| 0x1072 | CHARGE_INHIBIT_THRESHOLD_MASK | 0x03 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:88 |
| 0x107d | CHARGE_RCHG_SOC_THRESHOLD_CFG_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:94 |
| 0x107e | CHGR_ADC_RECHARGE_THRESHOLD_MSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:96 |
| 0x107f | CHGR_ADC_RECHARGE_THRESHOLD_LSB_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:98 |
| 0x1090 | JEITA_EN_HOT_SL_FCV_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:101 |
| 0x1090 | JEITA_EN_COLD_SL_FCV_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:102 |
| 0x1090 | JEITA_EN_HOT_SL_CCC_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:103 |
| 0x1090 | JEITA_EN_COLD_SL_CCC_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:104 |
| 0x1092 | JEITA_CCCOMP_CFG_HOT_REG | 0xff (byte interface) | 0 | jeita_cc_comp_hot: floor (value-min)/step | 0 | 1575000 | 25000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:106 |
| 0x1093 | JEITA_CCCOMP_CFG_COLD_REG | 0xff (byte interface) | 0 | jeita_cc_comp_cold: floor (value-min)/step | 0 | 1575000 | 25000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:107 |
| 0x10c0 | CHGR_ITERM_USE_ANALOG_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:112 |
| 0x1106 | ICL_MAX_STATUS_REG | 0xff (byte interface) | 0 | icl_max_stat: floor (value-min)/step | 0 | 3000000 | 50000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:117 |
| 0x1107 | ICL_STATUS_REG | 0xff (byte interface) | 0 | icl_stat: floor (value-min)/step | 0 | 3000000 | 50000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:118 |
| 0x1108 | AICL_ICL_STATUS_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:119 |
| 0x110a | SOFT_ILIMIT_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:122 |
| 0x110a | AICL_DONE_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:123 |
| 0x110b | USBIN_SUSPEND_STS_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:126 |
| 0x110b | USE_USBIN_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:127 |
| 0x110b | USE_DCIN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:128 |
| 0x110b | POWER_PATH_MASK | 0x06 | 1 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:129 |
| 0x110b | VALID_INPUT_POWER_SOURCE_STS_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:130 |
| 0x1140 | OTG_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:133 |
| 0x1150 | DCDC_FSW_SEL_REG | 0xff (byte interface) | 0 | requested kHz: 600->15, 800->11, 1050->8, 1200->7; others rejected | 600 | 1200 | 400 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:135 |
| 0x1152 | DCDC_OTG_CURRENT_LIMIT_CFG_REG | 0xff (byte interface) | 0 | otg_cl: floor (value-min)/step | 500000 | 1000000 | 250000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:137 |
| 0x1153 | OTG_EN_SRC_CFG_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:140 |
| 0x1240 | SHIP_MODE_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:160 |
| 0x1282 | IBATT_CHANNEL_EN_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:163 |
| 0x1282 | CONN_THM_CHANNEL_EN_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:164 |
| 0x1282 | DIE_TEMP_CHANNEL_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:165 |
| 0x1286 | INTERNAL_PULL_UP_CONN_THM_MASK | 0x30 | 4 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:168 |
| 0x1307 | APSD_STATUS_7_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:179 |
| 0x1307 | HVDCP_CHECK_TIMEOUT_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:180 |
| 0x1307 | SLOW_PLUGIN_TIMEOUT_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:181 |
| 0x1307 | ENUMERATION_DONE_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:182 |
| 0x1307 | VADP_CHANGE_DONE_AFTER_AUTH_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:183 |
| 0x1307 | QC_AUTH_DONE_STATUS_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:184 |
| 0x1307 | QC_CHARGER_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:185 |
| 0x1307 | APSD_DTC_STATUS_DONE_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:186 |
| 0x1308 | APSD_RESULT_STATUS_7_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:189 |
| 0x1308 | APSD_RESULT_STATUS_MASK | 0x7f | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 127 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:190 |
| 0x1308 | QC_3P0_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:191 |
| 0x1308 | QC_2P0_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:192 |
| 0x1308 | FLOAT_CHARGER_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:193 |
| 0x1308 | DCP_CHARGER_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:194 |
| 0x1308 | CDP_CHARGER_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:195 |
| 0x1308 | OCP_CHARGER_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:196 |
| 0x1308 | SDP_CHARGER_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:197 |
| 0x1309 | QC_12V_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:200 |
| 0x1309 | QC_9V_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:201 |
| 0x1309 | QC_5V_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:202 |
| 0x1309 | QC_2P0_STATUS_MASK | 0x07 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 7 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:203 |
| 0x1340 | USBIN_SUSPEND_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:216 |
| 0x1341 | APSD_RERUN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:219 |
| 0x1343 | FORCE_12V_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:222 |
| 0x1343 | FORCE_9V_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:223 |
| 0x1343 | FORCE_5V_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:224 |
| 0x1343 | IDLE_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:225 |
| 0x1343 | SINGLE_DECREMENT_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:226 |
| 0x1343 | SINGLE_INCREMENT_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:227 |
| 0x1360 | USBIN_ADAPTER_ALLOW_CFG_REG | UNKNOWN; byte I/O | UNKNOWN | physical encoding UNKNOWN; raw byte 0..255 | UNKNOWN | UNKNOWN | UNKNOWN | see semantic notes; no reset inference | UNKNOWN | smb5-reg.h:229 |
| 0x1362 | HVDCP_AUTH_ALG_EN_CFG_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:243 |
| 0x1362 | HVDCP_AUTONOMOUS_MODE_EN_CFG_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:244 |
| 0x1362 | BC1P2_SRC_DETECT_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:245 |
| 0x1362 | HVDCP_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:246 |
| 0x1363 | FLOAT_OPTIONS_MASK | 0x07 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 7 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:249 |
| 0x1363 | FLOAT_DIS_CHGING_CFG_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:250 |
| 0x1363 | SUSPEND_FLOAT_CFG_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:251 |
| 0x1363 | FORCE_FLOAT_SDP_CFG_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:252 |
| 0x1365 | ICL_OVERRIDE_AFTER_APSD_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:255 |
| 0x1366 | CFG_USB3P0_SEL_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:258 |
| 0x1366 | USB51_MODE_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:259 |
| 0x1366 | USBIN_MODE_CHG_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:260 |
| 0x1370 | USBIN_CURRENT_LIMIT_CFG_REG | 0xff (byte interface) | 0 | usb_icl: floor (value-min)/step | 0 | 3000000 | 50000 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:262 |
| 0x1380 | USBIN_AICL_ADC_EN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:265 |
| 0x1381 | USBIN_5V_AICL_THRESHOLD_REG | 0xff (byte interface) | 0 | aicl_5v_threshold: floor (value-min)/step | 4000 | 4700 | 100 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:267 |
| 0x1384 | USBIN_CONT_AICL_THRESHOLD_REG | 0xff (byte interface) | 0 | mV<5600: (mV-4000)/100; >=5600: 16+(mV-5600)/200; floor and saturate | 4000 | 8800 | 100 | ordinary code 0 is min; descriptor max is not board cap | UNKNOWN | qpnp-smb5.c:59-139; smb5-reg.h:268 |
| 0x1440 | DCIN_SUSPEND_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:277 |
| 0x1506 | DETECTED_SRC_TYPE_MASK | 0x0f | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 15 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:283 |
| 0x1506 | SNK_RP_STD_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:284 |
| 0x1506 | SNK_RP_1P5_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:285 |
| 0x1506 | SNK_RP_3P0_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:286 |
| 0x1506 | SNK_RP_SHORT_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:287 |
| 0x1508 | DETECTED_SNK_TYPE_MASK | 0x1f | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 31 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:290 |
| 0x1508 | SRC_DEBUG_ACCESS_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:291 |
| 0x1508 | SRC_RD_OPEN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:292 |
| 0x1508 | SRC_RD_RA_VCONN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:293 |
| 0x1508 | SRC_RA_OPEN_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:294 |
| 0x1508 | AUDIO_ACCESS_RA_RA_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:295 |
| 0x1509 | TYPEC_ATTACH_DETACH_STATE_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:298 |
| 0x150b | TYPEC_WATER_DETECTION_STATUS_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:301 |
| 0x150b | SNK_SRC_MODE_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:302 |
| 0x150b | TYPEC_VBUS_ERROR_STATUS_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:303 |
| 0x150b | CC_ORIENTATION_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:304 |
| 0x150b | CC_ATTACHED_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:305 |
| 0x150d | TYPEC_LEGACY_CABLE_STATUS_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:308 |
| 0x150d | TYPEC_NONCOMP_LEGACY_CABLE_STATUS_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:309 |
| 0x150f | U_USB_GROUND_NOVBUS_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:312 |
| 0x150f | U_USB_GROUND_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:313 |
| 0x150f | U_USB_FMB1_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:314 |
| 0x150f | U_USB_FLOAT1_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:315 |
| 0x150f | U_USB_FMB2_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:316 |
| 0x150f | U_USB_FLOAT2_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:317 |
| 0x1544 | TYPEC_POWER_ROLE_CMD_MASK | 0x06 | 1 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:320 |
| 0x1544 | EN_TRY_SNK_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:321 |
| 0x1544 | EN_SRC_ONLY_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:322 |
| 0x1544 | EN_SNK_ONLY_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:323 |
| 0x1544 | TYPEC_DISABLE_CMD_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:324 |
| 0x1546 | VCONN_EN_ORIENTATION_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:327 |
| 0x1546 | VCONN_EN_VALUE_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:328 |
| 0x1546 | VCONN_EN_SRC_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:329 |
| 0x1548 | TYPEC_CCOUT_BUFFER_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:332 |
| 0x1548 | TYPEC_CCOUT_VALUE_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:333 |
| 0x1548 | TYPEC_CCOUT_SRC_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:334 |
| 0x1550 | BYPASS_VSAFE0V_DURING_ROLE_SWAP_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:337 |
| 0x1550 | EXIT_SNK_BASED_ON_CC_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:338 |
| 0x155e | TYPEC_LEGACY_CABLE_INT_EN_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:341 |
| 0x155e | TYPEC_NONCOMPLIANT_LEGACY_CABLE_INT_EN_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:342 |
| 0x155e | TYPEC_TRYSOURCE_DETECT_INT_EN_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:343 |
| 0x155e | TYPEC_TRYSINK_DETECT_INT_EN_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:344 |
| 0x155e | TYPEC_CCOUT_DETACH_INT_EN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:345 |
| 0x155e | TYPEC_CCOUT_ATTACH_INT_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:346 |
| 0x155e | TYPEC_VBUS_DEASSERT_INT_EN_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:347 |
| 0x155e | TYPEC_VBUS_ASSERT_INT_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:348 |
| 0x1560 | TYPEC_SRC_BATT_HPWR_INT_EN_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:351 |
| 0x1560 | MICRO_USB_STATE_CHANGE_INT_EN_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:352 |
| 0x1560 | TYPEC_STATE_MACHINE_CHANGE_INT_EN_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:353 |
| 0x1560 | TYPEC_DEBUG_ACCESS_DETECT_INT_EN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:354 |
| 0x1560 | TYPEC_WATER_DETECTION_INT_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:355 |
| 0x1560 | TYPEC_VBUS_ERROR_INT_EN_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:356 |
| 0x1560 | TYPEC_DEBOUNCE_DONE_INT_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:357 |
| 0x1562 | REDUCE_TCCDEBOUNCE_TO_2MS_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:360 |
| 0x1570 | EN_MICRO_USB_FACTORY_MODE_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:363 |
| 0x1570 | EN_MICRO_USB_MODE_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:364 |
| 0x1572 | EN_MICRO_USB_WATER_PROTECTION_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:367 |
| 0x1572 | MICRO_USB_DETECTION_ON_TIME_CFG_MASK | 0x0c | 2 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:368 |
| 0x1572 | MICRO_USB_DETECTION_PERIOD_CFG_MASK | 0x03 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:369 |
| 0x1573 | MICRO_USB_MODE_ONLY_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:372 |
| 0x1606 | THERM_REG_ACTIVE_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:377 |
| 0x1606 | TLIM_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:378 |
| 0x1606 | TEMP_RANGE_MASK | 0x1e | 1 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 15 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:379 |
| 0x1606 | ALERT_LEVEL_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:380 |
| 0x1606 | TEMP_ABOVE_RANGE_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:381 |
| 0x1606 | TEMP_WITHIN_RANGE_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:382 |
| 0x1606 | TEMP_BELOW_RANGE_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:383 |
| 0x1606 | THERMREG_DISABLED_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:384 |
| 0x1607 | DIE_TEMP_SHDN_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:387 |
| 0x1607 | DIE_TEMP_RST_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:388 |
| 0x1607 | DIE_TEMP_UB_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:389 |
| 0x1607 | DIE_TEMP_LB_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:390 |
| 0x1643 | BARK_BITE_WDOG_PET_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:393 |
| 0x1644 | RESTART_AICL_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:396 |
| 0x1644 | RERUN_AICL_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:397 |
| 0x1648 | SMB_EN_OVERRIDE_VALUE_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:400 |
| 0x1648 | SMB_EN_OVERRIDE_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:401 |
| 0x1648 | EN_STAT_CMD_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:402 |
| 0x1648 | EN_CP_FPF_CMD_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:403 |
| 0x1648 | EN_CP_CMD_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:404 |
| 0x1651 | WATCHDOG_TRIGGER_AFP_EN_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:407 |
| 0x1651 | BARK_WDOG_INT_EN_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:408 |
| 0x1651 | WDOG_TIMER_EN_ON_PLUGIN_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:409 |
| 0x1653 | BITE_WDOG_DISABLE_CHARGING_CFG_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:412 |
| 0x1653 | BARK_WDOG_TIMEOUT_MASK | 0x0c | 2 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:413 |
| 0x1653 | BITE_WDOG_TIMEOUT_MASK | 0x03 | 0 | (byte & mask)>>shift; physical enumeration only where source defines it | 0 | 3 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:414 |
| 0x1670 | THERMREG_SW_ICL_ADJUST_BIT | 0x80 | 7 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:417 |
| 0x1670 | DIE_ADC_SEL_BIT | 0x40 | 6 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:418 |
| 0x1670 | THERMREG_SMB_ADC_SRC_EN_BIT | 0x20 | 5 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:419 |
| 0x1670 | THERMREG_CONNECTOR_ADC_SRC_EN_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:420 |
| 0x1670 | SKIN_ADC_CFG_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:421 |
| 0x1670 | THERMREG_SKIN_ADC_SRC_EN_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:422 |
| 0x1670 | THERMREG_DIE_ADC_SRC_EN_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:423 |
| 0x1670 | THERMREG_DIE_CMP_SRC_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:424 |
| 0x1690 | SMB_EN_SEL_BIT | 0x10 | 4 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:427 |
| 0x1690 | CP_EN_POLARITY_CFG_BIT | 0x08 | 3 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:428 |
| 0x1690 | STAT_POLARITY_CFG_BIT | 0x04 | 2 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:429 |
| 0x1690 | STAT_FUNCTION_CFG_BIT | 0x02 | 1 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:430 |
| 0x1690 | STAT_IRQ_PULSING_EN_BIT | 0x01 | 0 | bit clear/set (polarity by named donor use) | 0 | 1 | 1 | raw code range; see notes for special meaning | UNKNOWN | smb5-reg.h:431 |
| 0x1067..0x1068 | ITERM up per threshold | 0xffff | 0 | raw=trunc(mA*10000/1525), sign-extend 16, big-endian | -5000 mA accepted by donor | 5000 mA accepted by donor | 1525/10000 mA per signed raw code | DT zero skips programming; +/-4998..5000 mA aliases signed 16 range | UNKNOWN | qpnp-smb5.c:1351,1960-2006 |
| 0x1069..0x106a | ITERM lower threshold | 0xffff | 0 | same signed 16 conversion as up per threshold | -5000 mA accepted by donor | 5000 mA accepted by donor | 1525/10000 mA per signed raw code | DT zero skips programming; arithmetic accepted range exceeds signed-code extrema | UNKNOWN | qpnp-smb5.c:2008-2019 |
| 0x107e..0x107f | VBAT recharge threshold | 0xffff | 0 | floor(mV*1000000/194637), low 16, big-endian | 0 | source validates non negative only; electrical max UNKNOWN | 194637/1000000 mV per raw code | missing -EINVAL skips write; excessive values truncate/alias | UNKNOWN | smb5-lib.h:79; qpnp-smb5.c:2349-2357 |
| 0x107d | SOC recharge threshold | 0xff | 0 | floor(SOC-percent*255/100) | 0 | 100 percent | 100/255 percent per code | missing -EINVAL skips write; code 0/255 means 0/100 percent | UNKNOWN | qpnp-smb5.c:507-515,2382-2384 |
| 0x1094..0x1097 | JEITA soft hot/cold thresholds | 0xffff each | 0 | big-endian 16-bit ADC threshold; physical temperature mapping UNKNOWN | 0 | 65535 | 1 | type 0; thresholds masked to 16 bits | UNKNOWN | smb5-reg.h:117; smb5-lib.c:4387-4417 |
| 0x1098..0x109b | JEITA hard hot/cold thresholds | 0xffff each | 0 | big-endian 16-bit ADC threshold; physical temperature mapping UNKNOWN | 0 | 65535 | 1 | type 1; thresholds masked to 16 bits | UNKNOWN | same sources |
| 0x1186 | OTG_OUTPUT_VOLTAGE | 0xff | 0 | donor writes 0x2b; comment 5.25V; full transfer function UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | fixed donor 0x2b, not a proved safe role-routing state | UNKNOWN | smb5-reg.h:146; qpnp-smb5.c:2231 |
| 0x1210 | BATIF interrupt status | 0xff | named bit positions | battery missing/therm-ID missing/OV/buckOC/temperature/conversion status | 0 | 255 | 1 | status, not inhibit command | UNKNOWN | smb5-reg.h:BATIF Interrupt Bits |
| 0x1310 | USBIN interrupt status | 0xff | named bit positions | ICL/source/plugin/OV/UV/collapse status | 0 | 255 | 1 | status, not a programmed limit | UNKNOWN | smb5-reg.h:USBIN Interrupt Bits |
| 0x1410 | DCIN interrupt status | 0x10 | 4 | DC plug status | 0 | 1 | 1 | PMI632 DC path not used; retain in shared-source audit | UNKNOWN | smb5-reg.h:DCIN Interrupt Bits |
| 0x1380 | PMI632 AICL literal undocumented fields | 0xff | 0 | init writes 0x54; names for bits 6/4/2 absent in captured header | UNKNOWN | UNKNOWN | UNKNOWN | do not infer autonomous/AICL constraints from 0x54 | UNKNOWN | qpnp-smb5.c:2213 |
| 0xa641 | flash force boost | 0x01 | 0 | FORCE_FLASH_BOOST_5V_BIT | 0 | 1 | 1 | flash-active modifies input policy via votes | UNKNOWN | schgm-flash.h:32-33; schgm-flash.c:212 |
| 0xa644 | flash latch reset | 0x01 | 0 | FLASH_S2_LATCH_RESET_BIT | 0 | 1 | 1 | reset command acknowledgement UNKNOWN | UNKNOWN | schgm-flash.h:35-36 |
| 0xa663 | torch priority | 0x01 | 0 | buck/boost priority | 0 | 1 | 1 | is_flash_active changes current policy | UNKNOWN | schgm-flash.h:41-42 |
| 0xa667/0xa668 | flash SOC derate/disable thresholds | 0xff | 0 | donor SOC policy bytes; no ceiling proof | UNKNOWN | UNKNOWN | UNKNOWN | charging input/boost coupling | UNKNOWN | schgm-flash.h:44-47 |


Unknowns: hardware reset/retention, autonomous selection priority under INT_MAX, inhibit safety/latency, mode acknowledgement, literal AICL 0x54 meanings, actual peer/pogo electrical routing, and absolute ratings. This is a donor definition map, not an authoritative silicon register manual.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
