# Verdict

## Executive conclusion

TB-X505L/X has a Qualcomm Venus hardware video accelerator. The stock generation is HFI 3xx and is closely aligned with the MSM8937/SDM429-family Venus block. It is not video Iris; the Iris strings in the stock DT belong to the WCNSS Wi-Fi radio.

## Selected driver

Target the current upstream-ish `drivers/media/platform/qcom/venus` driver using the existing `qcom,msm8937-venus` resource profile as the starting point. Do not bind the stock `qcom,msm-vidc` compatible directly and do not use the newer `qcom,iris` driver.

## What is already available

- Exact stock video node: MMIO `0x1d00000/0xff000`, IRQ 44, HFI 3xx.
- Current GCC/clock support: Venus core, core0, AHB, AXI, and GDSC IDs exist through the SDM439/MSM8937-family clock descriptor.
- Current upstream Venus resource profile: HFI 3xx, MSM8937 frequency/bandwidth tables, four clocks, two power domains, V4L2 decoder/encoder implementation.
- Stock kernel evidence: downstream `msm_vidc`/Venus/HFI driver strings.

## Missing pieces

1. Board DT has no enabled Venus node.
2. `venus_mem` sizing/policy differs: current common DT is disabled/4 MiB; stock uses an enabled/reusable 8 MiB pool.
3. Stock firmware is not extracted. Large vendor/system images contain the likely payload, but they were intentionally not scanned.
4. Stock IOMMU is QSMMU v500 at `0x1e00000`, two-cell stream IDs, static context banks; current inherited DT uses an older one-cell MSM8937 IOMMU description at `0x1e20000`.
5. Current SMMU code has generic `qcom,smmu-500` support but no direct `qcom,qsmmu-v500` match.
6. Secure playback requires the stock three secure context groups and TrustZone/static-CB behavior; it is not covered by the first non-secure milestone.

## Likely codecs

H.264 decode/encode is the highest-confidence first target. HEVC decode, VP8, VP9, MPEG-2, MPEG-4, H.263, and VC-1 are represented by the HFI/V4L2 software vocabulary and stock scheduler data, but exact enablement remains firmware-dependent. Verify with HFI capability enumeration.

## Minimal implementation direction

- Add an upstream-style `qcom,msm8937-venus` DT node with the stock MMIO/IRQ and current clock/power IDs.
- Correct the reusable Venus memory region.
- Resolve QSMMU v500 compatibility and reproduce the stock non-secure stream-ID group before any secure work.
- Provide the actual stock Venus firmware through a private/local firmware path, without redistribution or modification.
- Boot and test non-secure H.264 decode first.

## Overall assessment

Hardware decode/encode is realistically supportable. The accelerator and a close upstream driver profile already exist; the project is not blocked by needing a new codec driver. The main engineering risk is the downstream QSMMU v500/static-context and firmware-loading integration. A non-secure H.264 decode bring-up is a credible next milestone; secure playback and a complete codec matrix should not be promised until the firmware and IOMMU path are validated.

## Investigation integrity

- No builds or compilers were run.
- No tablet was accessed.
- No large firmware image was extracted or scanned.
- Kernel/source trees were inspected read-only and left with their pre-existing dirty status.
- All requested reports are in `/home/parallels/tbx505x-venus-forensics/`.
