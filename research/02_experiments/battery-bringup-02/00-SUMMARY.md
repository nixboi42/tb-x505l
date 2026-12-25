# Exact X505X power evidence recovered

**X505L_POWER_CONFIG_IDENTICAL_AND_REUSABLE** for X505X S001149 ROW versus X505L S001149 ROW. Exact-product firmware was recovered and its identity checked from internal product/fingerprint/build properties and kernel4.9.205-perf+. All84 corresponding boot/DTBO/recovery DT blobs match X505L byte for byte. Stock kernel configs and vendor thermal-engine.conf also match. Kernel/image binaries and product identity differ, so runtime code/default equivalence is not asserted.

Topology: PM8953 USIDs0/1, PMI632 USIDs2/3; PMI632 `qcom,qpnp-smb5` charger (blocks1000/1100/1200/1300/1500/1600, flasha600), `qcom,qpnp-qg` gauge4800 and SDAMb100. Compatible/resources/IRQs, profile and safety cells are **SHARED_X505L_X505X_CONFIRMED**. Current DT lacks charger/QG/profile nodes.

Profiles: ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 (56kohm) and LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 (21kohm), nominal4850mAh names, tolerance15%. Related source integer selection accepts48–64 and18–24measured integerkohm respectively; exact production selector source is UNKNOWN. Existing live input gives approximately56kohm and supports ATL selection under that model; physical pack manufacturer remains UNKNOWN.

Stock limits: float4400000uv, FCC2000000ua, USBICL2000000ua, OTG1000000ua; profile fastchg2000ma, CC/CV4390000uv, charger termination raw0xffffff56 (related source signed-170ma), QGiterm270ma; recharge4350mV/99SOC. Thermal mitigation2000000/1500000/1000000/800000/500000/200000ua. Both suppliers have the same JEITA range/current/voltage policy but different thermistor beta3435/3380, raw threshold codes and FCC/OCV/impedance curves. Corresponding supplier profiles do not differ between X505X/X505L. Timer override and design-voltage cells are absent; runtime/default values UNKNOWN.

Current7.1.3: no demonstrated usable SMB5/QG drivers; enabled SMB2/SMBCHG/PMI8994-FG match other PMICs. Inspected current source is RELATED_SOURCE, exact shipped source UNKNOWN. Next work is **DRIVER_AND_DT_REQUIRED**, not DT_ONLY.

**One recommended next action:** prepare a scoped PMI632 SMB5/QG driver-port design for7.1.3 before DT enablement. `NEXT_ACTION.md` contains documentation-only separate future0001topology and0002validated multi-profile designs. No DT patch, port, deployment, reboot, charger setting or display/GPU change was made. Read-only live collection verified unchanged boot-ID and DTB/kernel/initramfs/extlinux hashes.

## Evidence map

- `X505X_FIRMWARE_CANDIDATES.md`: verified product/build, URLs, image hashes and provenance limits.
- `X505X_POWER_DT.md`: exact nodes/resources and candidate selection.
- `X505L_VS_X505X_POWER.md`: all recovered power/profile/ADC/thermal property comparisons, raw hex or full-array hashes.
- `BATTERY_ID.md` and `PROFILE_SELECTION.md`: live samples, source model, range/fallback limits and supplier differences.
- `KERNEL_SOURCE_VARIANT_EVIDENCE.md`: pinned community source, include chain and production-source uncertainty.
- `APPLICABILITY.md` and `DRIVER_FEASIBILITY.md`: per-component labels and port requirements.
- `dt/x505x/`:84 raw blobs with DTS/JSON and embedded stock config; `firmware/x505x/`:recovered images/build metadata/vendor policy; `raw/`:receipts, searches, byte comparisons and live read; `source/`:pinned related source.

All extracted images remain on disk. Bundle/manifest verification is recorded separately; the original full firmware ZIP was not downloaded, so its SHA256 is unavailable.
