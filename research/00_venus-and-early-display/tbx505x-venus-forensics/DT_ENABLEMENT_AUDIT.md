# Venus DT enablement audit

## Worktree

- Worktree: `/home/parallels/msm89x7-venus-dt`
- Branch: `tbx505x-venus-dt`
- Base: `57ea9b913b941efb86215f9997e13c8ad7172986`
- No commit was created.

## Files changed

Exactly one file is changed:

`arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts`

The only board override is:

```dts
&venus_mem {
	size = <0x0 0x800000>;
	status = "okay";
};
```

No kernel, Venus driver, IOMMU, clock, reset, GDSC, display, GPU, panel, or
battery file was changed.

## Reserved-memory geometry

Inherited `venus_mem` before the patch:

- no fixed `reg`; the base is dynamically allocated;
- size `0x400000` (4 MiB);
- alignment `0x100000` (1 MiB);
- allocation window `[0x86800000, 0x8e800000)`;
- `no-map` present;
- `status = "disabled"`.

After the patch:

- size `0x800000` (8 MiB);
- same 1 MiB alignment and allocation window;
- same inherited `no-map` property;
- `status = "okay"`;
- no base address was invented or moved.

The lower edge of the retained allocation window is `0x86800000`; if the
reserved-memory allocator chooses that edge, an 8 MiB allocation ends at the
exclusive address `0x87000000`. The actual base remains allocator-selected.

Static adjacent-region review:

- `reserved@86400000` occupies `[0x86400000, 0x86800000)`, immediately before
  the Venus allocation window.
- `mpss@86800000` is disabled and has size zero in this hierarchy.
- Board framebuffer memory begins at `0x90001000`, after the Venus allocation
  window, and `rmtfs@92100000` is farther above it.
- `ramoops@bffc0000` is also disjoint.
- Active `adsp_mem` and `wcnss_mem` use the same dynamic allocation window;
  they are separate reserved-memory clients, so runtime allocation must choose
  disjoint blocks. No fixed-address overlap is introduced by this patch.

No overlap was found in the source-level geometry. A future boot log should
still record the final reserved-memory placement because this is a dynamic
allocator window, not a fixed `reg` reservation.

## Venus node and IOMMU

The inherited Venus node is already effectively enabled because it has no
`status = "disabled"`:

- compatible: `qcom,msm8937-venus`;
- MMIO: `0x01d00000`, size `0x000ff000`;
- IRQ: GIC SPI 44;
- clocks: `GCC_VENUS0_VCODEC0_CLK`, `GCC_VENUS0_AHB_CLK`,
  `GCC_VENUS0_AXI_CLK`, `GCC_VENUS0_CORE0_VCODEC0_CLK`;
- clock names: `core`, `iface`, `bus`, `vcodec0_core`;
- power domains: `VENUS_GDSC`, `VENUS_CORE0_GDSC`;
- memory region: `&venus_mem`;
- OPP table: inherited MSM8937 Venus table;
- IOMMU: unchanged `iommus = <&apps_iommu 0x16>`.

No Venus-node status override was needed. No stock QSMMU-v500 node, SID/mask
tuple, secure context, or qcom_iommu change was added.

## Firmware contract

The MSM8937 resource profile selects `venus.mdt`. With no DT
`firmware-name` property, `venus_boot()` falls back to that profile name.
`qcom_mdt_load()` uses the Qualcomm MDT loader, whose split helper constructs
`venus.bNN` from the program-header index. The staged 2022 set contains
`venus.mdt` and `venus.b00` through `venus.b04`; no `qcom/` subdirectory is
expected.

## Binding/static assessment

`qcom,venus-common.yaml` covers the inherited properties used here, including
the required `reg`, clocks, clock names, interrupt, memory region, power
domains, and IOMMU. This kernel has no exact `qcom,msm8937-venus.yaml`; the
closest `qcom,msm8916-venus.yaml` has a narrower MSM8916-only compatible and is
not a complete schema validator for this MSM8937-family node. The patch adds
no new Venus-node properties and does not worsen that pre-existing schema
coverage limitation.

The board delta is statically binding-compatible: it only overrides the
existing reserved-memory label with a valid size and status.

## Static checks

- `git diff --check`: passed.
- No `dtc`, `make`, compiler, linker, or other build was run.
- No `firmware-name` was added.
- No duplicate Venus node or `venus_mem` node was added.
- No secure-video or protected-playback support was added.

## Conclusion

The minimal non-secure DT enablement is ready for a future exact-release
build. Runtime probe remains unverified until hardware testing; the remaining
risks are firmware/PAS-9 boot, dynamic reserved-memory placement, CB22 fault
handling, power/clock bring-up, HFI initialization, and V4L2 registration.
