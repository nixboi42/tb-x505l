# PMI632 SMB5/QG static port design

Primary result: **SHARED_FRAMEWORK_PORT_REQUIRED**. Separate size assessments: **SMB5_PORT_MAJOR**, **QG_PORT_MAJOR**. A largely intact Qualcomm implementation with narrow current-subsystem adapters is preferred over a new charger algorithm.

Donor implementation: `Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X`, branch `4.9.122-TB-X505`, commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25`, version 4.9.122. It is related source, not established exact S001149/4.9.205 production source. Local target snapshot: Makefile 7.1.3, hw/display-probe-02 HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`, also not proven byte-exact shipped source. Prior battery01/02 exact stock/profile/variant conclusions were reused without repeating identification.

Audited closure: 14 distinct driver/library C files (18,674 lines), 204 preserved donor source/header/provider files, separate SMB5/QG graphs and all recorded private/direct headers, symbol/export/config dependencies. Major dependencies are master battery/votable policy, the private power-supply ABI, supplier-aware ADC, QG table/SOC/persistence/UAPI, USB/pogo and OEM thermal bridges. Current SPMI/MFD/regmap/IRQ/regulator/workqueue/PM/IIO/extcon/thermal/NVMEM infrastructure exists; it does not replace those missing mechanisms.

Key compatibility findings:

- 59 of 86 used power_supply property names are absent from current header; BMS type and of_node config field differ. Keep private semantics in scoped typed interfaces, not a replacement kernel enum.
- Current alarm callbacks return void rather than alarmtimer_restart; wakeup_source_register takes dev + name; class_create drops module parameter; platform remove returnsvoid; strlcpy/legacy framebuffer hooks differ.
- Current ADC5 is processed-only and lacks the donor battery thermistor30k channel. Supplier-specific original LUT/raw NTC checks are required; bat-ID remains explicit0x4b/100k/1875mV, and ~56kohm does not independently identify manufacturer.
- QG registers bms, while SMB5 owns battery. Stock QG receives SOC/charge-counter data through userspace; a working consumer was not recovered. A compiled kernel alone cannot claim complete battery reporting.
- SMB5 probe explicitly enables charging in hw init; QG init/persistence/current getter and notifications also write. There is no established read-only production probe. **NO_CHARGER_ENABLE**.

Every selected SMB5/QG/SDAM/profile property (192 instances) is mapped with raw encoding, source line/function or indirect-core consumer. Both ATL 4850 / Sunwoda 4850 profiles, 56 / 21 kΩ IDs and15% tolerance remain separate. Integer selection, invalid-profile handling, 30k thermistor tables, JEITA raw codes/ranges, signed termination and SDAM byte layout must survive adaptation. Thermal levels must retain stock indexing:0: no thermal vote; 1–5: array indices 1–5; 6: charge disable.

Safest first future hardware deployment: framework-only with SMB5/QG consumers absent/disabled and no control driver bound; a separate audited observer may follow. Full production probes are later write-capable stages with validated inhibit/order/protection behavior. Proposed seven-part series separates common support, ADC, SMB5, QG, bindings, disabled topology and both profiles.

**No initial port/worktree/build was created. No module compile result/hash is claimed. No hardware or permanent source/display/GPU change occurred.** All changes are local evidence/design files. One next action: implement and compile Phase A common support in a new isolated worktree, without deployment.

Reports: SOURCE_DEPENDENCIES.md, DEPENDENCY_GRAPH.md, SYMBOL_AND_HEADER_INVENTORY.md, SMB5_ARCHITECTURE.md, QG_ARCHITECTURE.md, API_COMPATIBILITY.md, KCONFIG_KBUILD.md, DT_PROPERTY_MAP.md, PROFILE_INTEGRATION.md, PORT_MINIMIZATION.md, PHASED_PORT_PLAN.md, SAFETY_GATE.md, PATCH_SERIES.md, IMPLEMENTATION_STATUS.md and NEXT_ACTION.md. Full machine-readable inventories/provenance are under raw/, source/, evidence/; verification and manifest are generated separately.
