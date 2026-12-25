# Proposed upstream-style DT shape (not applied)

This is a review sketch only. It was not written into any kernel tree and was not compiled.

```dts
&venus_mem {
        size = <0x0 0x800000>;
        alignment = <0x0 0x400000>;
        alloc-ranges = <0x0 0x80000000 0x0 0x10000000>;
        reusable;
        status = "okay";
};

&soc {
        venus: video-codec@1d00000 {
                compatible = "qcom,msm8937-venus";
                reg = <0x01d00000 0xff000>;
                interrupts = <GIC_SPI 44 IRQ_TYPE_LEVEL_HIGH>;
                clocks = <&gcc GCC_VENUS0_VCODEC0_CLK>,
                         <&gcc GCC_VENUS0_AHB_CLK>,
                         <&gcc GCC_VENUS0_AXI_CLK>,
                         <&gcc GCC_VENUS0_CORE0_VCODEC0_CLK>;
                clock-names = "core", "iface", "bus", "vcodec0_core";
                power-domains = <&gcc VENUS_GDSC>,
                                <&gcc VENUS_CORE0_GDSC>;
                power-domain-names = "venus", "vcodec0";
                memory-region = <&venus_mem>;

                /* Do not use this placeholder until QSMMU v500 is resolved. */
                /* iommus = <&apps_smmu ...>; */
        };
};
```

## Required review decisions before applying

1. Decide whether the current Arm SMMU-500 implementation can bind the stock `qcom,qsmmu-v500` block through a compatible fallback, or whether a small Qualcomm-specific match is required.
2. Reproduce the stock non-secure stream-ID group exactly before adding secure groups.
3. Confirm whether `venus_mem` can be changed to the stock 8 MiB reusable pool without conflicting with display, ADSP, modem, or splash reservations.
4. Decide whether current `venus.mdt` loading can consume the stock `venus` firmware or whether a firmware-name alias/package is needed.
5. Keep the downstream `qcom,msm-vidc` node and bus/DCVS properties out of the upstream binding unless the driver is deliberately extended to parse them.

This sketch is not a proposed final patch; it is the minimum shape for a later implementation review.
