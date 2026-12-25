# Current telemetry sources (no root, no new driver)

/sys/class/power_supply is empty. IIO device0 = PMI632 ADC5 (`200f000.spmi:pmic@2:adc@3100`, qcom-spmi-adc5):

| Channel | Label | Unit | Sample (USB in) | Meaning |
| --- | --- | --- | --- | --- |
| in_voltage_vbat_sns_input | vbat_sns | µV | 4287456 | battery sense voltage |
| in_voltage_vph_pwr_input | vph_pwr | µV | 4303611 | system rail |
| in_voltage_usb_in_v_div_16_input | usb_in_v_div_16 | µV (already ×16) | 4739792 | USB VBUS |
| in_voltage_usb_in_i_uv_input | usb_in_i_uv | µV | 298378 | USB input current sense; stock qpnp_adc_scale_usbin_curr: µA = µV × 25/10 → ~746 mA |
| in_temp_bat_id_input | bat_id | driver value | 674416 | battery ID, not converted |
| in_temp_chg_temp_input | chg_temp | m°C | 29036 | charger temp |
| in_temp_die_temp_input | die_temp | m°C | 33435 | PMI632 die |

IIO device1 = PM8953 VADC (die temp, refs). thermal_zone0 pmi632-thermal, thermal_zone11 pm8953-thermal (PMIC, not battery).
No battery thermistor channel is defined. extcon0 is extcon-usb-dummy (USB=1, not real detection). Raw: raw/10-live-inventory.txt,
raw/20-adc-timeseries-usb-in.csv.
