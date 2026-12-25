# Fuel gauge / BMS

Stock family device uses PMI632 QGAUGE/QG, compatible `qcom,qpnp-qg`, with CONFIG_QPNP_QG=y and the `qpnp_qg_probe` string in the stock kernel. This is PMIC-integrated QG hardware with software/profile SOC processing; it is not the enabled PMI8994 SRAM fuel-gauge driver or an external I2C gauge. Exact SOC algorithm dependencies and any userspace QG policy remain outside the first-blocker stop.

| Node | reg | IRQs | IRQ names | status |
| --- | --- | --- | --- | --- |
| /soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg | absent | none | none | absent (enabled) |
| /soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg/qcom,qgauge@4800 | <0x4800 0x100> | <0x2 0x48 0x0 0x3 0x2 0x48 0x1 0x3 0x2 0x48 0x2 0x1 0x2 0x48 0x3 0x1 0x2 0x48 0x4 0x1> | "qg-batt-missing", "qg-vbat-low", "qg-vbat-empty", "qg-fifo-done", "qg-good-ocv" | "okay" |
| /soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg/qcom,qg-sdam@b100 | <0xb100 0x100> | none | none | "okay" |

Parent references `qcom,qg-vadc`=stock phandle 0xc2 (PMI632 ADC), revid 0xc8, and battery-data 0xcd. Profile selection includes explicit ATL/Sunwoda battery-type strings and resistance ID profiles 56/21 kohm with range 15%. Voltage/current FIFO and OCV interrupts originate at QG 0x4800, rather than the unrelated mainline PMI8994 register layout. Stock ADC has battery-ID/thermistor and charger/USB-related channels; exact channel properties and profile relationships are preserved in STOCK_PMIC_TREE.md. No battery-ID conversion or thermistor interpretation was invented for the running tablet.

Reference source family: [qpnp-qg.c match table](https://android.googlesource.com/kernel/msm/+/60e67638d95e7fd48f602b15729ea13c13c478d5/drivers/power/supply/qcom/qpnp-qg.c). [Original Qualcomm QG driver addition](https://android.googlesource.com/kernel/msm/+/e6b2f4a17ed594192172d63c215b388b1c3cc9c9) describes companion SOC, profile and SDAM code. These are corroborating primary-source references, not exact Lenovo source provenance.

Current live DT has no QG/BMS/fuel-gauge node or battery profile. CONFIG_BATTERY_PMI8994_FG=y is present in the running kernel, but inspected source matches only qcom,pmi8994-fg and qcom,pmi8996-fg. DRIVER_INCOMPATIBLE for PMI632 QG; QG source/match is DRIVER_MISSING in the inspected related source. Stock QG gauge use on the actual X505X remains SAME_FAMILY_LIKELY until exact stock evidence is recovered.
