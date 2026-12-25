# Stock firmware inventory

Original firmware tree opened read-only. `build.prop` and fingerprint explicitly identify TB-X505L, Android 10, `X505L_S001149_221018_ROW`, product `lxf_p400_b02`. No supplied stock candidate root explicitly identifies TB-X505X. Full file sizes: `stock/file-inventory.json`.

Recovered validated flattened trees: {'boot.img': 20, 'recovery.img': 42, 'recovery-two-step.img': 42, 'dtbo.img': 22}. All DTBs, lossless hex property JSON, and numeric-phandle DTS renderings are inside `stock/`. Recovery images also embed the base and overlay candidates; extraction offsets and SHA256 are in `dt-candidates.json`. DTBO overlays are retained separately and have not been applied to a base or deployed.

Family candidate: boot candidate-001, SDM429 `<0x162 0>`, matching the running SoC ID. DTBO candidate-019 has board tuple `<8 2>`, matching the live board tuple, but these generic Qualcomm tuples do not prove an exact Lenovo SKU. Candidate-019 also adds SMB1355 parallel charger nodes on I2C; their physical presence is UNKNOWN and no such node is being copied. Its fixup target list does not target the base SMB5, QG, or battery-data nodes. The primary SMB5/QG/profile subtrees are identical between SDA429 candidate-000 and SDM429 candidate-001, supporting family reuse, not exact target validation.

`stock/stock.config` recovered from the stock kernel's IKCONFIG gzip payload: CONFIG_QPNP_SMB5=y, CONFIG_QPNP_QG=y, CONFIG_OF_BATTERYDATA=y. Decompressed kernel strings corroborate `qcom,qpnp-smb5`, `qcom,qpnp-qg`, `qpnp_qg_probe`, `pmi632_charger`, and SMB5 probe messages. Original image hashes: `stock/source-sha256.json`.

Vendor and system images were inspected with 7-Zip's read-only Android sparse/Ext support. `stock/vendor-power-files.txt`, `stock/vendor-config-inventory.txt`, and `stock/system-power-files.txt` preserve inventories. Vendor contains health service and `etc/thermal-engine.conf`, which monitors quiet-therm-adc and invokes battery mitigation levels. Listed modules are audio/WLAN; no separate SMB5/QG .ko was found, consistent with stock built-ins. System contains Android charger UI/resources, not a replacement hardware driver. No standalone battery profile file was identified in the inspected config inventories; full LUT data is embedded in DT. Firmware files (RPM, SBL, modem, DSP) exist, but their runtime battery behavior was not reverse engineered.

Existing project X505X artifacts: exact reviewed Linux boot DTB recovered from PRE_INSTALL.tar.gz, plus older target Linux baseline DTB recovered from WSL. The older file's name contains stock-active, but it is a Linux DT with lenovo,tbx505x; it is not exact Android stock battery evidence. No exact TB-X505X Android power DT/profile was recovered in the scoped project artifact search.

Candidate index:

| Artifact | Model | SoC ID | Board ID | PMIC ID |
| --- | --- | --- | --- | --- |
| stock\boot\candidate-000 | "Qualcomm Technologies, Inc. SDA429 CDP" | <0x16c 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-001 | "Qualcomm Technologies, Inc. SDM429 MTP" | <0x162 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-002 | "Qualcomm Technologies, Inc. SDA439" | <0x16b 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-003 | "Qualcomm Technologies, Inc. MSM8917 + PMI8937 SOC" | <0x133 0x0> | — | <0x10019 0x20037 0x0 0x0> |
| stock\boot\candidate-004 | "Qualcomm Technologies, Inc. MSM8917 + PMI8937 SOC" | <0x12f 0x0 0x134 0x0 0x135 0x0> | — | <0x10019 0x20037 0x0 0x0> |
| stock\boot\candidate-005 | "Qualcomm Technologies, Inc. MSM8953 + PMI632 SOC" | <0x126 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-006 | "Qualcomm Technologies, Inc. MSM8940 + PMI8937 SOC" | <0x139 0x0> | — | <0x10019 0x20037 0x0 0x0> |
| stock\boot\candidate-007 | "Qualcomm Technologies, Inc. MSM 8996 MTP" | — | — | — |
| stock\boot\candidate-008 | "Qualcomm Technologies, Inc. APQ 8016 SBC" | — | — | — |
| stock\boot\candidate-009 | "Qualcomm Technologies, Inc. MSM8940 + PMI8940 SOC" | <0x139 0x0> | — | <0x10019 0x20040 0x0 0x0> |
| stock\boot\candidate-010 | "Qualcomm Technologies, Inc. QCM2150" | <0x1b4 0x0> | — | — |
| stock\boot\candidate-011 | "Qualcomm Technologies, Inc. DB820c" | — | — | — |
| stock\boot\candidate-012 | "Qualcomm Technologies, Inc. MSM8917 + PMI8950 SOC " | <0x133 0x0> | — | <0x10019 0x10011 0x0 0x0> |
| stock\boot\candidate-013 | "Qualcomm Technologies, Inc. MSM8917 + PMI8950 SOC " | <0x12f 0x0 0x134 0x0 0x135 0x0> | — | <0x10019 0x10011 0x0 0x0> |
| stock\boot\candidate-014 | "Qualcomm Technologies, Inc. SDM439 MTP" | <0x161 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-015 | "Qualcomm Technologies, Inc. MSM8953 + PMI632 SOC" | <0x126 0x0> | — | <0x10016 0x25 0x0 0x0> |
| stock\boot\candidate-016 | "Qualcomm Technologies, Inc. MSM8940 + PMI8950 SOC " | <0x139 0x0> | — | <0x10019 0x20011 0x0 0x0> |
| stock\boot\candidate-017 | "Qualcomm Technologies, Inc. MSM 8916 MTP" | — | — | — |
| stock\boot\candidate-018 | "Qualcomm Technologies, Inc. QM215" | <0x182 0x0> | — | — |
| stock\boot\candidate-019 | "Qualcomm Technologies, Inc. MSM8917 + PMI8940 SOC" | <0x12f 0x0 0x134 0x0 0x135 0x0> | — | <0x10019 0x20040 0x0 0x0> |
| stock\dtbo\candidate-000 | "CDP" | — | <0x1 0x3> | — |
| stock\dtbo\candidate-001 | "MTP" | <0x161 0x0> | <0x8 0x3> | — |
| stock\dtbo\candidate-002 | "Qualcomm Technologies, Inc. MSM8917-MTP" | — | <0x8 0x0> | — |
| stock\dtbo\candidate-003 | "Qualcomm Technologies, Inc. APQ8017-CDP \t\t\t\t\twith WCD codec/Rome card" | <0x133 0x0> | <0x1 0x2> | — |
| stock\dtbo\candidate-004 | "Qualcomm Technologies, Inc. MSM8917-CDP ML Touch" | — | <0x1 0x4> | — |
| stock\dtbo\candidate-005 | "QRD + SMB1360" | — | <0xb 0x5> | — |
| stock\dtbo\candidate-006 | "Qualcomm Technologies, Inc. MSM8940-PMI8950 CDP" | <0x139 0x0> | <0x1 0x0> | — |
| stock\dtbo\candidate-007 | "QRD" | — | <0xb 0x3> | — |
| stock\dtbo\candidate-008 | "CDP" | — | <0x1 0x2> | — |
| stock\dtbo\candidate-009 | "Qualcomm Technologies, Inc. MSM8917 External Audio Codec CDP" | — | <0x1 0x1> | — |
| stock\dtbo\candidate-010 | "Qualcomm Technologies, Inc. MSM8917-RCM" | — | <0x15 0x0> | — |
| stock\dtbo\candidate-011 | "QRD" | — | <0x1000b 0x4> | — |
| stock\dtbo\candidate-012 | "QRD" | — | <0xb 0x2> | — |
| stock\dtbo\candidate-013 | "Qualcomm Technologies, Inc. MSM8917-QRD SKU5" | — | <0x1000b 0x0> | — |
| stock\dtbo\candidate-014 | "Qualcomm Technologies, Inc. MSM8917-CDP" | — | <0x1 0x0 0x1 0x4 0x1 0x1> | — |
| stock\dtbo\candidate-015 | "MTP" | — | <0x8 0x1> | — |
| stock\dtbo\candidate-016 | "Qualcomm Technologies, Inc. MSM8940-MTP" | <0x139 0x10000> | <0x8 0x0> | — |
| stock\dtbo\candidate-017 | "RCM" | — | <0x15 0x1> | — |
| stock\dtbo\candidate-018 | "Qualcomm Technologies, Inc. APQ8017-MTP" | <0x133 0x0> | <0x8 0x0> | — |
| stock\dtbo\candidate-019 | "MTP" | — | <0x8 0x2> | — |
| stock\dtbo\candidate-020 | "Qualcomm Technologies, Inc. APQ8017-CDP" | <0x133 0x0> | <0x1 0x0> | — |
| stock\dtbo\candidate-021 | "QRD" | — | <0x1000b 0x4> | — |
