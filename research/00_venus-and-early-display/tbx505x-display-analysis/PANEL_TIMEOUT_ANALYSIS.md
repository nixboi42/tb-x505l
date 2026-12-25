# TB-X505X Panel Timeout Analysis

## Scope and conclusion

This is a read-only analysis of the native-display probe in
`/tmp/tbx505x-display-test/native-probe-clang22-01`. The probe reached the
MSM DPU, DSI host, 12nm PHY/PLL, and panel prepare path, but the panel's first
DSI command did not receive command-DMA completion.

**Final classification: `CLOCK_TREE_FAILURE`.** The first directly observed
failure is the GCC pixel-clock RCG update timeout. The panel `-110` and DPU
vblank failures are downstream consequences.

No source or tablet state was modified and no build was run during this review.

## Exact failure sequence

The first relevant warning is:

```text
pclk0_clk_src: rcg didn't update its configuration.
WARNING: drivers/clk/qcom/clk-rcg2.c:136 at update_config+0xdc/0xf0
```

The warning occurs in the clock-rate setup stack:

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
```

The first DSI transfer failure comes next:

```text
dsi_cmds2buf_tx: cmd dma tx failed, type=0x15, data0=0x1, len=4, ret=-110
panel-inx-ili9881c-800p ... Failed to initialize panel: -110
```

The first operation in the panel source is the first four-byte DCS write in
`inx_ili9881c_800p_on()` (`0xff, 0x98, 0x81, 0x03`). The runtime `data0=0x1`
field is not sufficient to reinterpret that source command byte; the reliable
conclusion is that the first four-byte DCS transport operation timed out.

The DSI DMA path waits for completion for 200 ms and returns `-ETIMEDOUT`.
Therefore this is a host/clock transport timeout, not evidence that the panel
accepted and rejected a semantically invalid initialization command.

The later backlight command (`type=0x39`, `data0=0x51`, `len=8`) also returns
`-110`, followed by the backlight-enable error. Repeated `enc35 frame done
timeout`, `vblank timeout`, and `wait for commit done returned -110` messages
come after those failures.

## Clock ownership and expected rates

The source and runtime evidence agree on the intended 12nm topology:

| Path | Expected/observed value | Interpretation |
| --- | ---: | --- |
| DSI VCO | 1,713,600,000 Hz | PLL/VCO path reached runtime state |
| DSI pixel PLL output | 71,400,000 Hz | VCO/24; exact pixel target |
| GCC `pclk0_clk_src` | 71,400,000 Hz | Requested/visible rate, not proof of RCG commit |
| DSI byte PLL output | 53,550,000 Hz | VCO/32; intended byte rate |
| GCC `byte0_clk_src` | 53,550,000 Hz | Requested/visible rate, not proof of RCG commit |
| GCC escape clock | 19,200,000 Hz | XO-derived escape clock |
| DSI bit clock | 428,400,000 bit/s | Byte clock multiplied by 8 |

The panel timing is 800x1280 at 60 Hz with horizontal 46/12/46 and vertical
20/2/14 porch/sync values. Four-lane RGB888 burst-video configuration is
consistent with the observed clock targets.

In `gcc-msm8917.c`, `pclk0_clk_src` uses `clk_pixel_ops`, command register
offset `0x4d000`, and the DSI0 PLL as one of its selectable parents. In
`clk-rcg2.c`, `clk_pixel_set_rate()` can select the exact `{1,1}` fraction for
71.4 MHz when the parent is 71.4 MHz. This argues against a rate-table or
fraction-selection failure.

The failing operation is the subsequent `update_config()` completion poll:
the RCG update bit does not clear within 500 one-microsecond polls and
`-EBUSY` is returned. Debugfs rate values can reflect cached or recalculated
clock state; they cannot override the explicit failure from that hardware
update handshake.

## 12nm provider assessment

The 12nm PHY provider registers a VCO clock and fixed-factor byte/pixel child
clocks. The child ratios are 1/32 and 1/24, matching the observed 53.55 MHz
byte and 71.4 MHz pixel values. The provider is registered during PHY probe
before the DSI runtime transfer, and the PLL lock path did not report a lock
failure. No runtime `clk_set_parent()` error was logged.

Accordingly, a pure 12nm PLL arithmetic or PLL-lock failure is not supported by
the evidence. A GCC/12nm parent-topology or ownership mismatch remains a
credible medium-confidence underlying cause because the assigned parents feed
into the GCC RCG path that fails to commit, but the directly observed root is
still the `pclk0` RCG update failure.

## DSI host error propagation

The active DSI hardware configuration is the 6G v1.4.2 path. Its
`msm_dsi_host_xfer_prepare()` calls the link-clock set and enable operations,
then enables command mode and DMA completion handling. The source does not
propagate the return values from those link-clock operations.

That behavior explains the chronology: a failed pixel RCG update can be
followed by a command-DMA wait rather than an immediate, more diagnostic
failure. The smallest defensive source change would be to check and return
link-clock set/enable errors before starting command DMA. That change would
make the fault legible; it does not by itself prove the final correction to
the GCC/12nm topology.

## Classification of competing causes

### `CLOCK_TREE_FAILURE` — primary, high confidence

Direct warning, direct source correlation, and earlier timestamp than the first
DSI timeout. The RCG command/update handshake did not complete.

### `DSI_HOST_FAILURE` — secondary/amplifying, medium-high confidence

The host command DMA timed out and the host ignored clock-operation return
values. This is the immediate transport symptom and an error-propagation bug,
but it follows the clock warning.

### `PHY_SEQUENCE_FAILURE` — not primary, low-to-medium confidence

The PLL/VCO reached expected runtime rates and no PHY PLL-lock failure was
logged. The remaining topology concern is upstream of the observed pclk
update, not a demonstrated PHY sequencing abort.

### `PANEL_COMMAND_FAILURE` — not supported as the root cause

The first panel write never completed at the DSI command-DMA level. The log
does not show a panel response rejecting a valid command.

### `DPU_TIMING_FAILURE` — secondary

Frame-done/vblank timeouts occur after panel initialization and backlight
command timeouts. The DPU initialized and bound successfully.

### `OTHER` — not selected

No Oops, CFI failure, IOMMU fault, external abort, or panic was found.

## Recommended next step boundary

No additional physical probe is needed before source-level review. The evidence
is sufficient to review a minimal patch in this order:

1. Preserve/propagate the link-clock error in `msm_dsi_host_xfer_prepare()`.
2. Review the GCC `pclk0_clk_src` update path, its assigned parent, and the
   12nm provider/GCC ownership/topology for the MSM8976 6G v1.4.2 path.
3. Only after that review, perform a new controlled physical validation probe.

Further runtime actions now are classified as follows:

- `SAFE_NOW`: read-only journal, clock-summary, DRM-state, module, connector,
  and pstore inspection.
- `NOT_USEFUL`: another modprobe or another panel command attempt.
- `DO_NOT_RUN`: unload/reprobe, reboot, suspend/resume, mode changes, register
  pokes, and sysfs/debugfs writes.

This is also a good second-opinion/Sol handoff point for Qualcomm CCF and DSI
clock-topology review.
