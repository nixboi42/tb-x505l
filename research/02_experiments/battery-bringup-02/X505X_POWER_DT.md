# Recovered X505X power device tree

84 validated FDTs: 20 boot, 22 DTBO, 42 recovery. Exact `.dtb`, lossless decoded `.json`, and readable `.dts` files are in `dt/x505x/`. The DTS is produced by the preserved FDT parser, with numeric cell values and absolute node paths; it is not a source DTS with recovered labels. `candidates.json` records original image offsets, root IDs and blob hashes.

Representative SDM429 base: boot candidate-001, msm-id `<0x162 0x0>`, PMIC ID `<0x10016 0x25 0x0 0x0>`, SHA `e32dd3d56fd373193696979cc7d8dbe3ae11137e5fcdd4d99dd503e9f293be62`. Matching board overlay candidate-019 carries board-ID `<8 2>`. These IDs agree with earlier live baseline evidence; actual stock bootloader selection was not replayed. Equality is proved across the full candidate set, so reuse does not depend on silently picking one favorable candidate.

| Component | Exact stock topology |
| --- | --- |
| Controller | `/soc/qcom,spmi@200f000`, qcom,spmi-pmic-arb, 0x0200f000 |
| Primary PMIC | PM8953, USIDs 0/1 |
| Companion PMIC | PMI632, USIDs 2/3; charger/gauge under USID2 |
| Charger | `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5`, compatible qcom,qpnp-smb5 |
| Charger blocks | chgr 0x1000, dcdc 0x1100, batif 0x1200, USB 0x1300, typec 0x1500, misc 0x1600, flash 0xa600; each span 0x100 |
| Gauge | `/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg`, compatible qcom,qpnp-qg |
| Gauge / SDAM | 0x4800/0x100 and 0xb100/0x100 |
| ADC | `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100`, qcom,qpnp-vadc-hc + qcom,qpnp-adc-hc-pm5; 0x3100/0x100 |
| ADC ID / battery thermistor | channel 0x4b / 0x4a; 100k pull-up per related driver definition |
| ADC thermal monitor | vadc@3500, 0x3500/0x100 |
| Profiles | `/qcom,battery-data`; phandle0xcd referenced by both SMB5 and QG; ATL + Sunwoda |

USB input, pogo/OTG board GPIOs, supply references, VBUS regulator and all named IRQ tuples are listed without alteration in `X505L_VS_X505X_POWER.md` and `raw/power-property-comparison.json`. SPMI IRQ tuples preserve USID/peripheral/interrupt/trigger cells. GPIO cells are stock phandle0xa (TLMM), pin and flags; never copy numeric phandles into a new DT. USB-state86, pogo-state90, OTG-enable94, pogo-enable130, OVP25; USB-ID124 belongs to USB OTG integration.

Stock overlay candidate019 contains generic SMB1355 I2C parallel-charger descriptions. Their physical population on this tablet is UNKNOWN. They do not prove that an additional parallel charger should be enabled. No overlay fixup changes the main SMB5/QG/battery-data configuration in the chosen board overlay.

Current DT has PMIC/ADC support but lacks charger/QG/battery-data. Its ADC uses mainline qcom,spmi-adc5; stock consumer phandle/API conventions cannot be pasted into it unchanged. Silicon revision is UNKNOWN; no SPMI register reads/writes were performed to establish it.
