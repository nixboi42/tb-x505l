# TB-X505X Native Display Probe Timeline

Analysis scope: read-only review of the completed probe recorded under
`/tmp/tbx505x-display-test/native-probe-clang22-01` on the tablet, together
with the corresponding source in `~/msm89x7-display-cold` on the VM.

No reprobe, unload, reboot, mode change, register access, sysfs/debugfs write,
source modification, or build was performed for this analysis.

## Evidence inventory

The probe evidence contained the pre-state, post-state, focused post-journal,
full post-journal, and live-journal captures. The relevant post-journal
contains the complete display bring-up sequence and repeated failures.

The runtime state was:

- Kernel release: `7.1.3-msm89x7`.
- Panel mode: `800x1280` at 60 Hz, four lanes, RGB888, burst video mode,
  non-continuous clock, low-power mode for DCS commands.
- DSI PLL/VCO path reached runtime state: `dsi0vco_clk=1713600000`,
  `dsi0pll=71400000`, `dsi0pllbyte=53550000`.
- GCC clock visibility: `pclk0_clk_src=71400000`,
  `byte0_clk_src=53550000`, `gcc_mdss_esc0_clk=19200000`.
- DRM software state showed `msmdrmfb`, an enabled/active CRTC, and connected
  `DSI-1`; this does not prove that a panel frame or command completed.
- No IOMMU fault, external abort, CFI failure, Oops, panic, or pstore failure
  was observed.

## Chronological sequence

### 1. Controller and DPU initialization succeeds

At approximately `19:07:36`, the display controller is added to IOMMU group 2,
the DPU binds to DSI and GPU, the DPU hardware revision is reported as
`0x100e0000`, MSM initializes, firmware loads, and `fb0: msmdrmfb` appears.
These messages establish that the basic MSM/DPU/DSI probe path completed.

The `ubwc_config` signature/taint message is unrelated to the first display
failure; it does not precede a controller attach failure and there is no
corresponding crash.

### 2. First abnormal display event: pixel-clock RCG update timeout

Still at approximately `19:07:36`, before the first DSI DMA timeout, the kernel
emits:

```text
pclk0_clk_src: rcg didn't update its configuration.
WARNING: drivers/clk/qcom/clk-rcg2.c:136 at update_config+0xdc/0xf0
```

The first relevant stack is:

```text
update_config
clk_rcg2_configure
clk_pixel_set_rate
clk_change_rate
clk_core_set_rate_nolock
clk_set_rate
_opp_config_clk_single
_set_opp
dev_pm_opp_set_rate
dsi_link_clk_set_rate_6g
msm_dsi_host_xfer_prepare
msm_dsi_manager_cmd_xfer
dsi_host_transfer
mipi_dsi_dcs_write_buffer
inx_ili9881c_800p_prepare
```

This is the first event that changes the normal clock-control result. In
`clk-rcg2.c`, `update_config()` writes the RCG update request and polls for the
command bit to clear for 500 microseconds. It warns and returns `-EBUSY` when
the bit remains set. Therefore the first chronological/root candidate is a
clock-tree failure, not a panel-command semantic failure.

### 3. First DSI command completion failure

At approximately `19:07:37`, after the RCG warning, the first command DMA
transfer reports:

```text
dsi_cmds2buf_tx: cmd dma tx failed, type=0x15, data0=0x1, len=4, ret=-110
panel-inx-ili9881c-800p ... Failed to initialize panel: -110
```

The panel source calls its first four-byte DCS write from
`inx_ili9881c_800p_on()`, reached by `inx_ili9881c_800p_prepare()` after reset.
The log's `data0=0x1` is a transport/log field and should not be treated as a
literal claim that the source command byte is `0x01`; the source operation is
the first four-byte DCS write in that function (`0xff, 0x98, 0x81, 0x03`).

In `dsi_cmd_dma_tx()`, the host waits for command-DMA completion for 200 ms;
the observed `-110` is `-ETIMEDOUT`. This means the command did not complete at
the DSI transport level. It does not establish that the panel rejected valid
commands.

### 4. Backlight command also times out

The later backlight write (`type=0x39`, `data0=0x51`, `len=8`) also returns
`-110`, followed by:

```text
panel-inx-ili9881c-800p ... failed to enable backlight: -110
```

This is downstream confirmation that the host remained unable to complete DSI
command transfers; it is not the first failure.

### 5. DPU frame/vblank timeouts follow

The subsequent repeated messages are:

```text
enc35 frame done timeout
vblank timeout: 40020840
wait for commit done returned -110
```

The DPU had already initialized and bound, and these timeouts occur after the
pixel-clock warning and failed DSI commands. They are therefore secondary
`DPU_TIMING_FAILURE` symptoms caused by the earlier clock/DSI bring-up failure,
not the primary classification.

## Clock and topology interpretation

The active DSI controller is the MSM8976/6G v1.4.2 configuration selected for
the `0x1a94000` DSI base. Its active host operations use
`dsi_link_clk_set_rate_6g()` and `dsi_link_clk_enable_6g()`.

The GCC pixel clock is `pclk0_clk_src` in `drivers/clk/qcom/gcc-msm8917.c`,
with command register offset `0x4d000`, `clk_pixel_ops`, and a parent map that
selects XO, DSI0 PLL, or DSI1 PLL. The DT assigns GCC BYTE0/PCLK0 to the DSI
PHY's byte/pixel PLL outputs.

The requested 71.4 MHz pixel rate is exactly representable by the pixel RCG's
`{1,1}` entry when the parent is 71.4 MHz. The warning is therefore not best
explained by fractional-rate arithmetic. It is the RCG command/update not
completing.

The 53.55 MHz byte clock is consistent with VCO/32, and the 71.4 MHz pixel
clock is consistent with VCO/24. Escape remains the XO-derived 19.2 MHz path.
The observed rates show the intended topology and requested values, but cached
or recalculated clock rates are not proof that the hardware RCG update actually
committed; the explicit `update_config()` warning is stronger evidence.

## Final verdict

1. First chronological error/warning: `pclk0_clk_src: rcg didn't update its
   configuration`, from `clk_rcg2.c:update_config()`.
2. First flow-changing error: the same RCG update timeout returns `-EBUSY`.
3. PCLK diagnosis: GCC `pclk0_clk_src` failed to complete its command/update
   sequence while setting the 71.4 MHz pixel rate.
4. 12nm provider: PLL lock and provider-derived rates are evidenced as
   working; no provider registration or parent-selection error was logged.
   The provider/GCC integration remains a medium-confidence topology
   hypothesis, but not the first directly observed failure.
5. Byte clock: 53.55 MHz, consistent with DSI 12nm VCO/32.
6. Pixel clock: 71.4 MHz, consistent with DSI 12nm VCO/24 and exactly
   representable by the pixel RCG table.
7. Escape clock: 19.2 MHz XO-derived clock; no escape-clock failure was
   observed.
8. DSI host: it proceeds to command DMA after the clock update failure. The
   active `msm_dsi_host_xfer_prepare()` path ignores the return values from
   link-clock set/enable operations, masking the earlier failure.
9. Exact panel operation: the first four-byte DCS write in
   `inx_ili9881c_800p_on()`, reached during panel prepare, times out at DSI
   command-DMA completion with `-110`.
10. DPU classification: secondary frame-done/vblank timeouts after the failed
    clock/DSI/panel sequence, not the primary fault.
11. Root/second root: primary `CLOCK_TREE_FAILURE`; secondary/amplifying issue
    is DSI host error propagation, with a possible underlying GCC/12nm parent
    topology mismatch.
12. Smallest likely source fix shape: first make
    `msm_dsi_host_xfer_prepare()` propagate/check link-clock set/enable errors,
    then correct the `pclk0` RCG/topology/ownership problem exposed by the
    returned error. This is a fix hypothesis only; no source was changed.
13. Another physical probe before coding: no. The first failure is identified
    by source-correlated runtime evidence. A controlled physical probe will be
    needed only after a source change for validation.
14. Second opinion/Sol: yes. This is an appropriate handoff point for a second
    opinion focused on Qualcomm CCF/DSI clock topology and RCG update semantics.
15. Required classification: **`CLOCK_TREE_FAILURE`**.

## Runtime-observation policy

- `SAFE_NOW`: read-only inspection of the existing journal, `/proc/modules`,
  DRM state, clock summary, connector state, and pstore listing.
- `NOT_USEFUL`: another `modprobe`, another command transfer, or ad-hoc register
  poking; these would not improve the already-correlated chronology.
- `DO_NOT_RUN`: unload/reprobe, reboot, suspend/resume, mode changes, and any
  sysfs/debugfs/register write.
