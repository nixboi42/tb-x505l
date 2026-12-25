# Battery bring-up 01: CHARGER_DT_MISSING

First investigation pass complete. No patch, rebuild, reboot, module loading, deployment, charger-current/voltage/thermal/profile change, or display/GPU modification. Capture time: 2026-10-05 23:36–23:40 Europe/Istanbul; boot `<UUID>` is still the third verified display baseline boot.

| Finding | Result |
| --- | --- |
| PMICs | PM8953 USIDs0/1; PMI632 USIDs2/3, confirmed by target live DT/bound SPMI topology; silicon revision unavailable |
| SPMI | spmi-0, controller0x0200f000, qcom,spmi-pmic-arb v2; four USID devices |
| power_supply | Empty; no battery/USB/mains supplies or uevents; SOC/status/current/battery temperature unavailable |
| Charger in family stock | PMI632 SMB5, qcom,qpnp-smb5; CONFIG_QPNP_SMB5=y, qpnp-smb5.c driver family |
| Gauge in family stock | PMI632 QG, qcom,qpnp-qg at0x4800 + SDAM0xb100; CONFIG_QPNP_QG=y, qpnp-qg.c driver family |
| Profiles | Full ATL/Sunwoda4850 LUTs recovered, 56/21kohm ID; X505L_ONLY availability, target applicability unvalidated |
| Variant confidence | Matching PMIC/SoC/board-family evidence; SAME_FAMILY_LIKELY topology, VARIANT_SPECIFIC GPIO/safety settings; no exact X505X Android profile evidence |
| Current DT | Charger, QG and battery-data absent; ADCs work; VBUS/Type-C and ADC-TM nodes disabled |
| Kernel | POWER_SUPPLY/SPMI/MFD/ADCs enabled; enabled SMB2/SMBCHG/PMI8994-FG match other PMICs; no SMB5/QG match in inspected RELATED_SOURCE |
| First blocker | CHARGER_DT_MISSING, high confidence; a DT-only solution is not established |
| One next action | VARIANT_IDENTIFICATION_REQUIRED: recover exact X505X stock power/battery evidence |
| Patch | None prepared or applied |
| Charging safety | Not verified by available read-only telemetry; no safety mechanisms altered |

Normal bound ADC interfaces report USB~5.03V and battery-sense~4.27V, which do not prove charge state/SOC. Raw evidence is preserved under raw/, current/, stock/, source-audit/, and recovered/. Lossless extracted properties include exact hex, phandles, IRQs and vendor configuration. 126 stock FDTs were validated and extracted without touching original firmware. Separate overlays are not misrepresented as an applied target tree. See STOCK_POWER_INVENTORY.md for candidate selection and limitations.

Reviewed boot DTB SHA256: 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d. Decompressed MSM/UBWC/INX hashes match the permanent manifest; final installed compressed hashes and kernel/initramfs/extlinux hashes match initial capture. The /boot/dtbs/qcom alternative differs from the active reviewed /boot DTB, as recorded; no selection was changed. Live FDT hash differs because of bootloader/runtime fixups.

All thirteen requested reports are present. FILE_SHA256SUMS covers evidence payload; EVIDENCE_SHA256.txt identifies the completed ZIP bundle. WSL startup failed with RPC errors; read-only 7-Zip VHDX/Ext access recovered related source and old target Linux DT evidence without changing WSL disk contents.
