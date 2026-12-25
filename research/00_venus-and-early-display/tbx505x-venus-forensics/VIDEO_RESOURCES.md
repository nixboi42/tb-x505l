# Video clocks, reset, power, and memory resources

## Stock resources

Main VIDC MMIO/IRQ:

- `0x01d00000`, size `0x000ff000`.
- GIC SPI 44.

Firmware/PIL MMIO:

- `0x01de0000`, size `0x4000`.
- PAS ID 9.
- firmware name `venus`.

Stock clocks:

- Video core clock and Venus core-0 clock.
- Interface/AHB and bus/AXI clocks.
- PIL adds SCM core/interface/bus clocks and an SCM core clock source at 80 MHz.

Stock power:

- `venus-supply` and `venus-core0-supply` regulators.
- `qcom,sw-power-collapse` and `qcom,slave-side-cp`.
- PIL proxy VDD and two-case bus vote.

Stock memory:

- Reusable `venus_region@0` shared DMA pool, size 8 MiB, 4 MiB alignment, allocated from `0x80000000..0x90000000`.
- Disabled reusable `secure_region@0`, size `0x7000000`, also 4 MiB aligned.
- Main Venus node and PIL node both reference the Venus reserved region.

## Current upstream resource match

The inherited SDM429 clock provider is the SDM439 descriptor in `gcc-msm8917.c`; that descriptor is selected by `qcom,gcc-sdm439` and exposes the MSM8937-family Venus clocks/GDSCs. The clock binding header supplies:

- `GCC_VENUS0_AHB_CLK`
- `GCC_VENUS0_AXI_CLK`
- `GCC_VENUS0_CORE0_VCODEC0_CLK`
- `GCC_VENUS0_VCODEC0_CLK`
- `VENUS_GDSC`
- `VENUS_CORE0_GDSC`

The current `msm8937_res` profile uses these as four clocks and two power domains. This is a strong reusable base.

## Resource gaps

- `sdm429.dtsi` currently has no Venus node enabled for the Lenovo board.
- Current common `venus_mem` is disabled and sized 4 MiB; stock uses an enabled/reusable 8 MiB pool with a different allocation policy.
- Stock uses a downstream PIL node and firmware name `venus`; current upstream Venus directly uses Qualcomm MDT loading and its profile name `venus.mdt`.
- Stock four-clock names/order and regulator properties differ from the current upstream binding.
- Stock has downstream bus/DCVS/QDSS tables that current upstream handles through static SoC tables or does not expose in the same binding.
- No independent reset block was present in the stock VIDC node; clock-controller power/reset/GDSC handling is the relevant current mechanism.

## Practical implication

The clock and power hardware is not the blocker. A carefully translated upstream Venus node can reuse the current GCC resource IDs. The IOMMU binding and firmware delivery are the higher-risk pieces.
