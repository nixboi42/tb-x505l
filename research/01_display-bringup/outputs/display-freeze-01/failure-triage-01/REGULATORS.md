# Passive regulator state

| Supply/consumer | Captured state | Interpretation |
|---|---|---|
| vddio_ts /Goodix VDDIO |enabled, use1/open1; GPIO16 high;0mV summary|DT has no voltage specification.0mV is an unspecified fixed-regulator value, NOT a measured zero-voltage rail|
| Goodix AVDD28 |dummy regulator consumer use1; dummy aggregate use2/open3|No AVDD28-supply DT entry. Physical voltage/enabled condition UNKNOWN|
| s3 /DSI vdda |s3 enabled856000uV, use1; DSI consumer use0|Other descendants can retain parent; does not prove active DSI|
| l6 /DSI vddio |disabled, cached1800000uV, use0|Matches suspended/off display snapshot; voltage setting is not measured output|
| l3 /PHY vcca |disabled, cached1140000uV, use0|Matches suspended/off PHY; not a contemporaneous enable failure|
| Panel/backlight supply |No panel regulator consumer; backlight-enableGPIO4 high|Panel physical power source UNKNOWN|
| vph_pwr ancestor |fixed3.7V model, use6/open13|Modeled board source, not a measured battery/rail voltage|

Probe-12 active traces show VCCA enabled successfully at1140000uV and PLL locked, including534.850002/537.056692 after Goodix onset530.829992. Both boots log missing AVDD28/dummy at initialization. Pre-clean Probe-12 display was also idle/off with bl_power4 and clock counts0. A complete matched-time Probe-12 regulator summary/Goodix supply snapshot was not preserved, so voltage-by-voltage touch comparison is UNKNOWN. No undervoltage, regulator-disable failure or RPM rail fault is logged at current onset. No regulator was changed or measured electrically.
