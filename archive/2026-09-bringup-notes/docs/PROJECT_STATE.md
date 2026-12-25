# Project state

Evidence labels are defined in [EVIDENCE_INDEX](EVIDENCE_INDEX.md). `VERIFIED_WORKING` requires actual hardware observation; source presence, compilation and static ABI checks are separate.

| Subsystem | Status | Evidence and limit |
|---|---|---|
| Boot / rootfs / storage | VERIFIED_WORKING (HANDOFF_FACT) | Fresh PMOS boot and SSH were reported before pause; no live tablet access during audit. VM PMOS rootfs chroot exists. |
| Wi-Fi | UNKNOWN | WCNSS DT nodes/source exist; no current hardware test log established operation. |
| Bluetooth | UNKNOWN | No conclusive current test evidence located. |
| Touchscreen/input | SOURCE_ONLY | Goodix GT9110, hall and volume-key DT nodes exist; hardware operation not independently established. |
| simpledrm | VERIFIED_WORKING (HANDOFF_FACT) | Fresh baseline reported `card0` and usable UI; prior native takeover reportedly removed simpledrm. |
| Native MSM DRM | PROBED_BUT_FAILED | Prior probe account reached `msmdrmfb` and render node, then panel path failed; raw probe logs absent from audited VM paths. |
| DPU/IOMMU | PARTIALLY_WORKING | Prior probe analysis reports DPU bind and no IOMMU fault; no successful frame scanout proven. |
| DSI / 12 nm PHY | PROBED_BUT_FAILED | Rates reached 1.7136 GHz VCO, 53.55 MHz byte, 71.4 MHz pixel (historical analysis); command DMA timed out. |
| INX ILI9881C panel | PROBED_BUT_FAILED | Driver and initialization table exist; completed image/working panel not proven. |
| GPU/Adreno | UNTESTED | Display DTS enables GPU experimentally; no acceleration test evidence. |
| Battery | SOURCE_ONLY | Passive PMI632 QG/SMB5 observer source and DT in dirty battery worktree; no hardware validation. |
| Venus/video | SOURCE_ONLY / PARTIAL PROBE (HANDOFF_FACT) | 8 MiB memory DT change exists. Fresh baseline reportedly saw `venus_core` and IOMMU group 0; decode untested. |
| Audio | UNKNOWN | No conclusive observed test captured. |
| Sensors | UNKNOWN | No conclusive observed test captured. |
| Recovery | PARTIALLY_WORKING | lk2nd log and stock boot/dtbo images exist; large original userdata image absent from VM. |
| Build reproducibility | PARTIALLY_WORKING | Historical Clang 22 module build record and matching hashes exist; current source/output not rebuilt in this audit. |

The tablet was not touched. A status that cites `HANDOFF_FACT` needs a new live log before promotion to `VERIFIED_LOCAL`. See [PMOS](PMOS.md), [DISPLAY](DISPLAY.md), [BATTERY](BATTERY.md), and [VENUS](VENUS.md).
