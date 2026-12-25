# Current Linux power state

Captured 2026-10-05 23:36:20–23:36:22 and 23:40:16–23:40:18 Europe/Istanbul, boot `<UUID>`. Linux `7.1.3-msm89x7`, AArch64.

`/sys/class/power_supply` is an empty directory. There are no supply devices, uevents, types, scopes, or standard battery/USB/mains properties to read. No capacity, charge status, battery presence, battery current, or battery temperature is exposed through power_supply. Charger operation and safety under Linux remain unverified.

SPMI is active with USIDs 0–3. PM8953 VADC and PMI632 ADC5 are bound and exposed as IIO devices 1 and 0. PMIC thermal zones work; these are not battery temperature. No charger/QG platform device is instantiated, and `devices_deferred` is empty. There is no logged charger/QG probe failure to explain the empty class.

`extcon0` is `extcon-usb-dummy` with `USB=1`; a dummy state is not proof of charger detection. Normal ADC sysfs reports `usb_in_v_div_16=5031472`, `vbat_sns=4265460`, `vph_pwr=4268187`; interpretation is approximately 5.03 V USB and 4.27 V battery/power sense under the driver's existing scaling. No conversion of `usb_in_i_uv=142928` to battery current is justified. `bat_id=673313` is retained as a driver-returned value, not interpreted as degrees or resistance. Battery-ID selection is unvalidated.

Raw baseline, all lsmod/hash/sysfs/log evidence: `raw/00-live-baseline.txt`; full dmesg: `raw/01-dmesg.txt`; driver registrations and ADC readings: `raw/02-live-driver-audit.txt`. Boot ID and boot/display hashes are unchanged at the final live capture.
