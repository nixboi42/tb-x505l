# Safe live battery-ID evidence

Read-only SSH through the already authorized connection collected existing sysfs inputs at 2026-10-06T00:09:04+03:00. Host key was pinned. No SPMI writes, forced ADC mode, charger/regulator configuration, reboot or deployment occurred. A normal IIO input read invokes its existing conversion path; no hardware configuration was manually forced.

IIO device0 name `200f000.spmi:pmic@2:adc@3100`. Live DT child channel@4b has reg0x4b, pre-scaling1:1, ratiometric, labelbat_id. Related7.1.3 source defines ADC5_BAT_ID_100K_PU=0x4b, labels it as IIO_TEMP but selects SCALE_HW_CALIB_DEFAULT, whose function returns microvolts with1875mV reference. Thus the unusual `in_temp_bat_id_input` file is interpreted as voltage here, not battery temperature. Sources are preserved under `source/current/`; they are RELATED_SOURCE rather than a proven byte-exact build of the shipped driver.

Stock exact DT chan@4b likewise selects ratiometric voltage scaling0 and 1:1 prescale; stock reference cell0x753=1875mV. Related downstream QG reads VADC_BAT_ID_PU2=0x4b, with100000ohm pull-up and1875mV reference.

Continuous divider model: R=100000*V/(1875000-V), with V inuv. Related stock integer model truncatesuv to mV, computes denominator=(1875000/mV)-1000, then rounds100000000/denominator, followed by ohm/1000 truncation for selection.

| Raw input | Model mV | Stock integer model ohm | Continuous model ohm | Integer kohm | In-range profile |
| --- | --- | --- | --- | --- | --- |
| 673183 | 673 | 55991 | 56013.8 | 55 | ATL |
| 672469 | 672 | 55866 | 55921.1 | 55 | ATL |
| 673053 | 673 | 55991 | 55996.9 | 55 | ATL |

Result: battery-ID estimate approximately56kOhm; **ATL profile match supported under the recovered source model**. Exact physical manufacturer remains **UNKNOWN** because pack marking/EEPROM/stock battery-type output was not recovered, and exact shipped ADC/stock selection source equivalence was not proven. This evidence supports testing the selector; it does not authorize hard-coding a supplier or deleting Sunwoda.

Boot-ID remains `<UUID>`; active DTB/kernel/initramfs/extlinux SHA256 equal task01. `/sys/class/power_supply` remains empty. Raw sample log `raw/live-battery-id.txt`; calculations `raw/battery-id-interpretation.json`. No battery temperature/current/SOC measurement was inferred from unrelated ADC channels.
