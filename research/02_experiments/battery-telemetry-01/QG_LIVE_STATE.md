# QG / SMB5 live register state (read-only, PMI632 USID 2)

Register meanings from donor stock source (battery-bringup-02/source/x505x, qg-reg.h sha256 1fbe116e..., smb5-reg.h, qpnp-smb5.c).
Reads only; nothing in this capture used QG_DATA_CTL1 master hold or QG_DATA_CTL2 burst hold (both are writes in stock).

| Reg | Value | Decoded |
| --- | --- | --- |
| 0x0104/05 REVID type/subtype | 0x51 / 0x25 | REVID, PMI632 subtype per prior PMIC_ID |
| 0x4804/05 | 0x0D / 0x03 | QG peripheral |
| 0x4808 QG_STATUS1 | 0xC3 | QG_OK=1, BATTERY_PRESENT=1 |
| 0x4809 STATUS2 | 0x01 | GOOD_OCV=0 |
| 0x4841–43 DATA_CTL1/2, MODE_CTL1 | 00 00 00 | no hold, no parallel sense |
| 0x4870/71 S7 PON OCV V | 0x5284 | 4.111 V |
| 0xB1BC/BD SDAM PON OCV | 0x52C5 | 4.124 V |
| 0xB146–0xB175 SDAM QG state | all 0 | VALID=0, no saved SOC/temp/ESR/cycle data |
| 0x48BF SOC_MONOTONIC | 0xFF | unset |
| 0x48C0 LAST_ADC_V | e.g. 0x5756 | 4.352 V (×194.637 µV) |
| 0x48C2 LAST_ADC_I | e.g. 0xF43A | −460 mA (s16 ×152.588 µA) |
| 0x1006 CHGR_STATUS1 | 0x03 → 0x04 | FULLON → TAPER |
| 0x1007 CHGR_STATUS2 | 0x28 | BAT_OV (bit1) = 0; bits 5,3 undocumented |
| 0x100D STATUS7 | 0x00 | no JEITA soft/hard limits |
| 0x1042 CHARGING_ENABLE_CMD | 0x01 | enabled (by firmware/default) |
| 0x1061 FCC | 0x14 | 1.00 A |
| 0x1070 FV | 0x4B | 4.35 V |
| 0x1307/08 APSD status/result | 0x01 / 0x02 | APSD done, OCP adapter |
| 0x1310 USBIN INT_RT | 0x10 | USBIN plugged |

Series (raw/32-decoded-series.csv, 15 s × 20): TAPER throughout, QG VBAT 4.370 V flat, IBAT −635 → −550 mA tapering,
ADC5 vbat_sns agrees with QG VBAT. Classification: VBAT/IBAT/presence = READABLE_IF_FIRMWARE_LEFT_QG_ACTIVE, without Linux init.
Back-to-back LAST_ADC reads identical; no coherency hold used. A driver should read the 2-byte pair twice and accept only matching values.
