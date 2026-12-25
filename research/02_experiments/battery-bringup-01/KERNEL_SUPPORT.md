# Kernel support audit

Authority for what is running: `/proc/config.gz` captured into current/live.config, driver registrations and /proc/kallsyms names in raw/02-live-driver-audit.txt. KNOWN_GOOD_CONFIG from prior display work is a module-build config and differs from the live kernel config (including SMB1360/compiler); do not substitute it for the running config.

Inspected source copied read-only from the stopped WSL VHDX using 7-Zip: `/home/user/tbx505x/src/msm89x7-linux`, Makefile version7.1.3, branch hw/display-probe-02. It is RELATED_SOURCE, not proven byte-exact shipped kernel source. Copies are contained in source-audit/. All power/supply files were inspected; no SMB5/QG compatible match was found. One SMB1360 symlink could not be materialized under Windows; ordinary smb1360.c is present and the error is retained in source-extraction-log.txt. That unrelated I2C-driver symlink does not affect the SMB5/QG match conclusions.

| Actual symbol | Running config |
| --- | --- |
| POWER_SUPPLY | CONFIG_POWER_SUPPLY=y |
| SPMI | CONFIG_SPMI=y |
| SPMI_MSM_PMIC_ARB | CONFIG_SPMI_MSM_PMIC_ARB=y |
| MFD_SPMI_PMIC | CONFIG_MFD_SPMI_PMIC=y |
| REGULATOR_QCOM_SPMI | CONFIG_REGULATOR_QCOM_SPMI=y |
| QCOM_SPMI_VADC | CONFIG_QCOM_SPMI_VADC=y |
| QCOM_SPMI_ADC5 | CONFIG_QCOM_SPMI_ADC5=y |
| QCOM_SPMI_IADC | CONFIG_QCOM_SPMI_IADC=y |
| QCOM_SPMI_RRADC | CONFIG_QCOM_SPMI_RRADC=y |
| QCOM_SPMI_TEMP_ALARM | CONFIG_QCOM_SPMI_TEMP_ALARM=y |
| QCOM_SPMI_ADC_TM5 | # CONFIG_QCOM_SPMI_ADC_TM5 is not set |
| BATTERY_PMI8994_FG | CONFIG_BATTERY_PMI8994_FG=y |
| CHARGER_QCOM_SMBCHG | CONFIG_CHARGER_QCOM_SMBCHG=y |
| CHARGER_QCOM_SMB2 | CONFIG_CHARGER_QCOM_SMB2=y |
| SMB1360 | CONFIG_SMB1360=y |
| QPNP_SMB5 | not a symbol in captured config (no invented enable option) |
| QPNP_QG | not a symbol in captured config (no invented enable option) |
| OF_BATTERYDATA | not a symbol in captured config (no invented enable option) |

| Required component | Actual inspected source / match | Classification |
| --- | --- | --- |
| SPMI controller / PMIC MFD | SPMI_MSM_PMIC_ARB=y; MFD_SPMI_PMIC=y; devices0–3 bound | DRIVER_PRESENT_ENABLED |
| PMIC regulators | REGULATOR_QCOM_SPMI=y; live RPM regulators work | DRIVER_PRESENT_ENABLED |
| PM8953 VADC / PMI632 ADC5 | QCOM_SPMI_VADC=y / QCOM_SPMI_ADC5=y; IIO devices bound | DRIVER_PRESENT_ENABLED |
| PMIC temperature alarm | QCOM_SPMI_TEMP_ALARM=y; PMIC thermal zones | DRIVER_PRESENT_ENABLED |
| ADC thermal monitor5 | QCOM_SPMI_ADC_TM5 not set; live node disabled | DRIVER_PRESENT_DISABLED |
| Stock PMI632 SMB5 | no qcom,qpnp-smb5 source/match in related tree | DRIVER_MISSING (inspected source); exact shipped source UNKNOWN |
| Existing enabled SMB2 | qcom_smbx.c: PMI8998/PM660 only | DRIVER_INCOMPATIBLE for PMI632 SMB5 |
| Existing enabled SMBCHG | qcom-smbchg.c: PMI8950/8994/8996 only | DRIVER_INCOMPATIBLE for PMI632 SMB5 |
| Stock PMI632 QG | no qcom,qpnp-qg source/match in related tree | DRIVER_MISSING (inspected source); exact shipped source UNKNOWN |
| Existing PMI8994 FG | pmi8994_fg.c: PMI8994/8996 only; live symbols present | DRIVER_INCOMPATIBLE for PMI632 QG |
| Stock battery-data processing | downstream stock OF_BATTERYDATA=y; current stock-compatible parser not recovered | UNKNOWN target-compatible profile/SOC stack |

Source evidence: qcom_smbx.c match table at1040; qcom-smbchg.c at1756; pmi8994_fg.c at1112; power/supply/Kconfig at1169 and Makefile map CHARGER_QCOM_SMB2 to qcom_smbx.o. Enabling an already enabled older-family driver is not a supported fix. No build/config/driver/DT mutation was made.
