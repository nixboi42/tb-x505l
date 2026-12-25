# Read-only live correlation

Same boot `<UUID>` throughout both captures. SPMI USIDs0–3, live compatibles PM8953/PMI632, bound PMIC ADCs and temperature alarms correlate with family stock topology. Revision UNKNOWN; no raw register reads/writes were used. IRQ counters include VADC/ADC5 and PMIC temperature alarms; none is a bound SMB5/QG charger or gauge interrupt. Regulator summary and every relevant platform device/driver link are preserved in raw/00-live-baseline.txt.

Power_supply remains empty; no deferred device entries. Existing ADC data: USB input ~5.03V, battery sense~4.27V, PMI632 die ~34.5C, charger-temperature-channel value29782. The latter is not validated battery temperature. Bat-ID channel673313 is not converted to pack resistance or vendor. USB input current sense142928 is not a validated battery-current measurement. No SOC or charge status can be derived confidently from these readings alone. No USB plug/unplug, reboot, module load, ADC channel reconfiguration or charge-control experiment was performed.

No charging-safety claim can be made from the available information. Retained PMIC/bootloader state may affect charging, but it was not audited at register level. Existing Linux USB dummy extcon state USB=1 is not physical power-supply online evidence.

Normal ADC sysfs reads may ask the already bound ADC driver to perform a conversion. They are read-only from the operator's perspective and do not change charging settings, safety policy, calibration, or DT. Display, GPU, touchscreen, and audio paths were neither modified nor retested. Final boot/DTB/kernel/initramfs/extlinux/module hashes exactly match the initial capture.
