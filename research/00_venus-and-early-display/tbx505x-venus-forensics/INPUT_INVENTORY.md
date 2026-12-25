# TB-X505x Venus forensics input inventory

Date: 2026-09-20 (Europe/Istanbul)

Scope: read-only archaeology on `tbx505x-dev`. No tablet access. No kernel, DTB, module, or userspace builds were run.

## Target host

- SSH alias: `tbx505x-dev`
- Host reported by SSH: `debian-13-6`
- Remote home: `/home/parallels`
- `rg` was not installed on the host; searches used Git grep, grep, find, sed, strings, and sha256sum.
- `dtc`: `/usr/bin/dtc`

## Requested output

- New directory: `/home/parallels/tbx505x-venus-forensics/`
- It was absent before this investigation and was created without overwriting an existing report directory.

## Kernel/source inputs

| Input | Revision/status | Use |
|---|---|---|
| `/home/parallels/msm89x7-display-cold` | branch `tbx505x-display-cold`, HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`; pre-existing dirty display changes | current kernel/DT/driver support |
| `/home/parallels/msm89x7-linux` | branch `tbx505x-display`, same HEAD; pre-existing dirty changes and artifacts | cross-check only; not modified |
| `/home/parallels/msm89x7-battery` | branch `tbx505x-battery`, same HEAD; pre-existing dirty battery changes | cross-check only; not modified |
| `/home/parallels/tbx505x-reference/qualcomm-power` | detached `HEAD`, `7d1a1e752c83473ab9c8e8dff3bce6e10d6ac879` | downstream Qualcomm VIDC/reference source |

Relevant current source files inspected:

- `drivers/media/platform/qcom/venus/core.c`, `firmware.c`, `vdec.c`, `venc.c`, `hfi_parser.c`
- `Documentation/devicetree/bindings/media/qcom,msm8916-venus.yaml`
- `arch/arm64/boot/dts/qcom/sdm429.dtsi`, `sdm439.dtsi`, `msm8937.dtsi`, and `sdm429-lenovo-tbx505x.dts`
- `drivers/clk/qcom/gcc-msm8917.c` and `include/dt-bindings/clock/qcom,gcc-msm8909.h`
- `drivers/iommu/arm/arm-smmu/arm-smmu-qcom.c`

## Stock firmware inputs

- 2020 package: `/home/parallels/TB-X505L_S001028_200718_ROW`
  - contains `boot.img`, `kernel`, `dtbo.img`, `vendor.img` (448,803,120 bytes), `system_*`, `NON-HLOS.bin`, `dsp.img`, and `adspso.bin`.
- 2022 package: `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image`
  - contains `boot.img`, `dtbo.img`, `vendor.img` (496,730,464 bytes), `system.img`, `NON-HLOS.bin`, `adspso.bin`, and related partitions.
- Existing extraction: `/tmp/tbx505x-forensics/`
  - 2020 boot DTBs/DTS, 2020 DTBO entries/DTS, 2022 boot DTBs/DTS, 2022 DTBO entries/DTS, and an uncompressed 2020 kernel.

## Selected target DTs

- 2020 target-like SDM429 DT: `/tmp/tbx505x-forensics/2020-boot/dts/04-off-0xa7286a-size-289749.dts`
- 2022 target-like SDM429 DT: `/tmp/tbx505x-forensics/2022-boot/dts/01-off-0x9f6da7-size-294209.dts`

Both identify `Qualcomm Technologies, Inc. SDM429 MTP` / `qcom,sdm429` and contain the same Venus resource design, with only phandle numbering and package-era values differing.

## Explicitly not done

- No `make`, `ninja`, compiler, linker, module build, DTB build, or sustained CPU job.
- No access to the tablet.
- No extraction, decompression, mounting, or binary scan of the large `vendor.img`, `system.img`, or `NON-HLOS.bin` containers.
- No changes to any kernel/source tree.
