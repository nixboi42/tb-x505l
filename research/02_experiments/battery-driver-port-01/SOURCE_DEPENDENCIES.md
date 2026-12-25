# Source revisions and dependency closure

Primary classification: **SHARED_FRAMEWORK_PORT_REQUIRED**. SMB5_PORT_MAJOR and QG_PORT_MAJOR are the separate size assessments. This is a completed static design against preserved source, with explicit unknown production/runtime dependencies. No compile-only implementation was created.

Source implementation: [Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X](https://github.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X), branch `4.9.122-TB-X505`, commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25`; Makefile 4.9.122. The exact revisions of every recovered file are pinned by that commit and the dependency-retrieval-receipt.json SHA256 records. **This is RELATED_SOURCE, not proven exact S001149/4.9.205 production source.** No exact production-source revision is claimed. Existing battery01/02 stock DT/profile evidence remains authoritative and was not re-identified.

Current local source: WSL `/home/user/tbx505x/src/msm89x7-linux`, Makefile 7.1.3, `ref: refs/heads/hw/display-probe-02`, recorded HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`. API files were copied read-only from the stopped VHDX to source/current/. That is a frozen working-file snapshot, not proof the checkout is clean or byte-identical to the shipped kernel. Source hashes identify the audited contents. Running configuration comes from prior actual `/proc/config.gz`. No current source or worktree was modified. One previously known smb1360-driver.c symlink could not be created under Windows; its ordinary smb1360.c provider is present and it is unrelated to this port. Extraction diagnostics are retained.

204 source/header/provider files were recovered at the pinned donor commit without retrieval errors. The stock build closure is **14 distinct C files, 18,674 lines**, before ADC/USB/revid provider adaptation. Line count describes code volume, not an estimate of patch size. Importing only qpnp-smb5.c and qpnp-qg.c would leave major dependencies unresolved.

| Stack | Build source | Lines | Current dependency classification |
| --- | --- | --- | --- |
| SMB5 | [battery.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/battery.c) | 1708 | MISSING_MAJOR |
| SMB5 | [pmic-voter.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/pmic-voter.c) | 695 | MISSING_SMALL |
| SMB5 | [qpnp-smb5.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qpnp-smb5.c) | 3341 | MISSING_MAJOR |
| SMB5 | [schgm-flash.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/schgm-flash.c) | 244 | MISSING_SMALL |
| SMB5 | [smb5-lib.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/smb5-lib.c) | 4710 | MISSING_MAJOR |
| SMB5 | [step-chg-jeita.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/step-chg-jeita.c) | 822 | MISSING_MAJOR |
| SMB5 | [storm-watch.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/storm-watch.c) | 76 | MISSING_SMALL |
| QG | [fg-alg.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/fg-alg.c) | 1252 | MISSING_MAJOR |
| QG | [pmic-voter.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/pmic-voter.c) | 695 | MISSING_SMALL |
| QG | [qg-battery-profile.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qg-battery-profile.c) | 520 | MISSING_MAJOR |
| QG | [qg-profile-lib.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qg-profile-lib.c) | 311 | MISSING_SMALL |
| QG | [qg-sdam.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qg-sdam.c) | 292 | MISSING_MAJOR |
| QG | [qg-soc.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qg-soc.c) | 354 | MISSING_MAJOR |
| QG | [qg-util.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qg-util.c) | 418 | MISSING_MAJOR |
| QG | [qpnp-qg.c](C:/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-01/source/stock/drivers/power/supply/qcom/qpnp-qg.c) | 3931 | MISSING_MAJOR |

The stock Kbuild lists pmic-voter.o in both stacks, and step-chg-jeita/battery objects also serve SMB2/SMB138x. Port shared objects once with explicit module linkage and namespaces. Stock pmic-voter.c has no observed EXPORT_SYMBOL declarations. Its global registries and the_battery/the_chip singletons are not maintainable multi-device ownership models; preserve election/math semantics while giving instances explicit ownership/lifetime.

## Provider boundaries

| Dependency | Donor provider / use | Current 7.1.3 status | Design |
| --- | --- | --- | --- |
| PMIC regmap/SPMI | dev_get_regmap + smblib/qg read/write wrappers | PRESENT_COMPATIBLE for reviewed API; parent topology required | Reuse MFD parent regmap; no duplicate bus driver |
| Revision ID | get_revid_data, qpnp-revid.c/header | PRESENT_API_DIFFERENT | qcom_pmic_get(dev), map subtype/rev fields with documented rev4→major correspondence; reject unknown PMI632 revision/errata support |
| ADC | qpnp_get_vadc/qpnp_vadc_read, qpnp-adc-voltage/common | PRESENT_API_DIFFERENT | IIO consumers plus targeted ADC5 raw/30k channel support; retain supplier lookup and raw fault criteria |
| Votables | pmic-voter.c/header, MIN/MAX/SET_ANY callbacks | MISSING_SMALL framework; major integration | Namespaced shared provider, same election results; do not duplicate callbacks or return dummy success |
| Charger power manager | battery.c creates FCC/FV/USB_ICL; parallel handlers | MISSING_MAJOR | Retain required master callbacks initially; prove optional parallel paths unreachable on verified topology |
| Battery-data selector | drivers/of/of_batterydata.c, include/linux/of_batterydata.h | MISSING_SMALL selector; private battery-data ABI | Port only used selector/parser logic into scoped common library; explicit profile phandle and no-match handling |
| QG tables / algorithms | qg-profile-lib, qg-battery-profile, qg-soc, fg-alg | MISSING_MAJOR | Retain stock interpolation, scaling, counters and profile data; preserve units |
| QG persistence | qg-sdam raw parent-regmap accesses | PRESENT_API_DIFFERENT | NVMEM_SPMI_SDAM available; map exact offset/byte order and exclusive ownership |
| QG userspace data consumer | /dev/qg, /dev/qg_battery UAPI | STOCK_PRIVATE / UNKNOWN available algorithm consumer | Required audit for continuously correct SOC/charge counter; no guessed replacement |
| USB board globals | read_otg_id_adc/check_y_cable_status/ycable_need_support/off_mode in phy-msm-usb.c | STOCK_PRIVATE | Device-scoped role/ID/pogo interface; do not drag in Android USB PHY or use P407 to hide dependencies |
| Board thermal UI hooks | THERMAL_CONFIG_FB, lct_* globals/FB notifier in SMB5 | STOCK_PRIVATE, current FB API different | Isolate board policy. Thermal enforcement remains mandatory; do not modify display/GPU or equate dropping notifier with equivalent thermal policy |
| Extcon/IRQ/regulator/workqueue/PM | kernel subsystems | PRESENT_COMPATIBLE base; targeted API/lifetime changes | Reuse infrastructure; audit teardown and delayed work before modularization |

Full dependency edges and all headers/call/export/config names: raw/dependency-graph.json, raw/source-header-inventory.json, raw/symbol-inventory.json, raw/stock-private-externs.json and raw/config-symbol-inventory.json, with readable SYMBOL_AND_HEADER_INVENTORY.md. Generic transitive kernel headers are subsystem dependencies, not copied port files. A compiler/linker closure remains a later build gate; this lexical graph records uncertainty explicitly.
